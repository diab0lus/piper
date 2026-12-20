"""Verify the public app and Markdown guides, or a standalone app's release label."""

import sys
from html.parser import HTMLParser
from pathlib import Path


class VersionLabels(HTMLParser):
    def __init__(self):
        super().__init__()
        self.labels = []
        self.in_label = False

    def handle_starttag(self, tag, attrs):
        if self.in_label:
            raise SystemExit("The version label must contain plain text.")
        classes = dict(attrs).get("class") or ""
        if tag == "span" and "brand-version" in classes.split():
            self.labels.append("")
            self.in_label = True

    def handle_data(self, data):
        if self.in_label:
            self.labels[-1] += data

    def handle_endtag(self, tag):
        if tag == "span":
            self.in_label = False


def verify_guides(root, tag):
    label = f"Piper {tag}"
    url = f"https://github.com/diab0lus/piper/blob/{tag}/piper.html"
    expected = f"Applies to [{label}]({url})"
    for guide in ("user-guide.md", "json-developer-reference.md"):
        path = root / "docs" / guide
        if not path.is_file():
            raise SystemExit(f"Missing guide: {path}")
        intro = path.read_text(encoding="utf-8").partition("\n## ")[0]
        lines = (line.strip().removesuffix(".") for line in intro.splitlines())
        if [line for line in lines if line.startswith("Applies to ")] != [expected]:
            raise SystemExit(f'{path}: expected one "Applies to" line linking {label} to {url}.')


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: verify-version.py RELEASE_TAG PUBLIC_DIRECTORY_OR_PIPER_HTML")
    tag = sys.argv[1]
    target = Path(sys.argv[2])
    if not tag.startswith("v") or len(tag) == 1:
        raise SystemExit(f"Expected a public release tag beginning with v, got {tag!r}.")
    version = VersionLabels()
    app = target / "piper.html" if target.is_dir() else target
    version.feed(app.read_text(encoding="utf-8"))
    version.close()
    if version.in_label or len(version.labels) != 1:
        raise SystemExit("Expected exactly one complete version label in piper.html.")
    if version.labels[0] != tag:
        raise SystemExit(f"Release tag {tag!r} does not match piper.html version {version.labels[0]!r}.")
    if target.is_dir():
        verify_guides(target, tag)
        print(f"Verified piper.html and both release guides for {tag}.")
    else:
        print(f"Verified piper.html for {tag}.")

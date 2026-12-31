# Piper Midihub Workbench

Build, play and troubleshoot presets for the Blokas Midihub in your browser. You can hear how a MIDI route works with Piper’s built-in synth, then connect your Midihub over USB to try it with your gear.

**[Open Piper in your browser](https://diab0lus.github.io/piper/piper.html)** · **[Download Piper for offline use](https://github.com/diab0lus/piper/releases/latest/download/piper.html)**

The download is a single HTML file. Open it in your browser to get started. No installation or hardware required.

Choose **Take the tour** to explore this keyboard split. Notes below middle C go to the bass. Middle C and higher notes go to the piano. The drum pads have their own output.

![Piper’s preset map with note range filters routing a keyboard to bass and piano outputs and a separate USB route for drum pads](docs/workbench.png)

## What you can do

- **Edit presets.** Add or move pipes by dragging or choosing a position. Set up MIDI mappings and copy presets between the eight slots. Undo and redo edits as you go.
- **Play and troubleshoot MIDI.** Send notes, controller messages and clock from **MIDI Studio**. Follow events through the map and inspect what enters and leaves a pipe.
- **Work with hardware.** Switch presets on Midihub independently of the preset you’re editing. Monitor MIDI, back up the device or send a preset to a slot you choose.
- **Exchange files.** Open and save Midihub presets (`.mhp`) and backups (`.mhd`). Import and export Midihub Editor 1.17 preset JSON or use Piper JSON for a complete setup.

## Build and test presets with ChatGPT or Claude

Choose **Connect to AI** to [pair ChatGPT or Claude](docs/user-guide.md#first-time-setup) with your open setup. You can build the keyboard split shown above, test it and fix routing problems in one conversation. By default, Piper waits for your approval before applying edits.

1. **Build.** “In the selected empty slot, route MIDI In A through Virtual A. Send notes below middle C (60) to the bass on MIDI Out B and the rest to the piano on MIDI Out C.”
2. **Test.** “Simulate playing and releasing notes 59 and 60. Show me which output gets each note and its release.”
3. **Troubleshoot.** “If a note reaches both outputs or misses its release, trace it to the pipe responsible. Show me the fix and repeat the test after I approve it.”

Your agent can also set up **MIDI Studio** or monitor a connected Midihub. Enable **Apply AI edits automatically** to let it switch slots in Piper and edit several presets.

[More prompts to try](docs/user-guide.md#more-ways-to-use-the-connection) · [All 17 MCP tools](docs/user-guide.md#mcp-tool-reference) · [Use JSON with any agent without pairing](docs/user-guide.md#use-a-json-file-with-any-agent)

## Documentation

- [Piper user guide](docs/user-guide.md) covers browser support, playback, hardware transfers and recovery.
- [Piper JSON developer reference](docs/json-developer-reference.md) explains the file format and includes starter templates.

## License

Piper is distributed under the [GNU General Public License v3](./LICENSE).

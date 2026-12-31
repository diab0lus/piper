# Piper user guide

[Open Piper](https://diab0lus.github.io/piper/) · [Piper JSON developer reference](json-developer-reference.md) · [README](../README.md)

Applies to [Piper v1.6.0](https://github.com/diab0lus/piper/blob/v1.6.0/piper.html).

You can edit presets, convert files and play MIDI in your browser without connecting a Midihub. Open [Piper online](https://diab0lus.github.io/piper/) or [download `piper.html`](https://github.com/diab0lus/piper/releases/latest/download/piper.html) and open it in your browser for offline use.

When an update is available, select the yellow version number under the logo. On [Piper’s website](https://diab0lus.github.io/piper/), this reloads the app and restores your setup. Playback stops. Everywhere else, the link opens the new `piper.html` download in a separate tab and leaves your work open.

By default, Piper checks GitHub Pages once a day while online, including when you open a downloaded copy. The check sends no preset or MIDI data. To turn it off, clear **Help → Check for updates daily**.

- [Choose a browser for your equipment](#choose-a-browser-for-your-equipment)
- [Open a preset or setup](#open-a-preset-or-setup)
- [Play and troubleshoot MIDI](#play-and-troubleshoot-midi)
- [Work with ChatGPT or Claude](#work-with-chatgpt-or-claude)
- [Use a JSON file with any agent](#use-a-json-file-with-any-agent)
- [Save and share your work](#save-and-share-your-work)
- [Back up your Midihub](#back-up-your-midihub)
- [Export to Midihub](#export-to-midihub)
- [Recover from an interrupted transfer](#recover-from-an-interrupted-transfer)

## Choose a browser for your equipment

| What you want to do | What you need |
| --- | --- |
| Edit files or listen through Piper’s built-in synth | A modern browser. Start playback yourself to enable audio. |
| Play from a controller or send MIDI to a synth | A browser with [Web MIDI support](https://caniuse.com/midi), permission to use it and an available MIDI port. |
| Switch presets, import or export presets and setups, or monitor MIDI on Midihub | A browser with [Web Serial support](https://caniuse.com/web-serial), permission to use it and a Midihub connected by USB. |

Desktop Chrome and Edge offer both hardware connections. In Firefox, open [Piper online](https://diab0lus.github.io/piper/) to use hardware MIDI. Firefox blocks MIDI access from a local file. Direct USB transfers require [desktop Firefox 151 or later](https://hacks.mozilla.org/2026/05/web-serial-support-in-firefox/).

**MIDI Studio** and **Connect to Midihub** use separate permissions. If you can play a controller but can’t transfer presets, check that your browser supports Web Serial and that Midihub Editor has released the USB port.

## Open a preset or setup

Every Piper setup has eight preset slots. Choose **New setup** to start with empty slots. To use an existing file, choose **Open file** or drag it onto Piper.

- **Full setup** (`.mhd` or Piper setup JSON) opens all eight slots, device settings and shared tunings.
- **Single preset** (`.mhp`, Midihub Editor 1.17 JSON or Piper preset JSON) lets you choose which slots to fill. Use **Select all** for all eight. Check **Create a new setup** to start fresh. In an existing setup, **Undo** restores all the slots you replaced together.

A new setup created from a preset uses the preset’s port names, default device settings and empty tuning slots. If your preset uses **Micro Scale**, open the full backup first or supply the required tunings under **Device settings → Tunings**. A single preset refers to tuning slots without carrying their definitions.

### Work on a small screen

Open **Menu** for files, connections, **Virtual routing** and **MIDI activity**. As space gets tighter, **Preset tools**, **Undo**, **Redo** and **View** move there too.

Tap **Pipes** to add a pipe or tap a pipe on the map to edit it. On phones, the editor fills the map area. **Close** returns to the map. Playback, volume and **Panic** stay in the bottom bar.

### Find and move a pipe

Choose **Fit all** to see every route. Select a pipe and choose **Zoom to selection** to center it at 100%. The **100%** button returns to the start of the map. On smaller screens, look under **View** or **Menu → View**. With the map focused, use the arrow keys to pan, Page Up or Page Down for larger steps and Home to fit all routes.

Select a pipe on the map and choose **Move pipe…** in **Pipes**. Leave **Destination pipeline** on the current row or choose another. Set **Position** and choose **Move pipe**. The pipe keeps its settings and mappings. **Undo** returns it to its previous position in one step.

### Import saved presets from Midihub

Disconnect Midihub in Midihub Editor to free its USB port. Open **Midihub transfers** using the arrow beside **Connect to Midihub**. You can make a one-time transfer here or choose **Connect to Midihub** to keep the connection open for monitoring.

- **Import preset from Midihub** lets you choose one saved hardware slot and one or more destination slots in Piper.
- **Import everything from Midihub** replaces the open setup in Piper with the eight saved presets, device settings and shared tunings. Save your current Piper work first.

Imports read what’s saved on Midihub. Save any live edits you want to keep in Midihub Editor before importing. When you’re done, choose **Midihub connected** to release an open connection for another app.

### Switch presets on the device

Choose **Midihub transfers → Switch preset on Midihub**. A checkmark shows the active hardware slot. Select another slot to play it immediately. The preset you’re editing in Piper and all saved slots stay unchanged.

If Midihub has unsaved edits, choose **Cancel** to keep them or **Discard edits and switch** to load the selected slot.

## Play and troubleshoot MIDI

In short windows, **MIDI Studio** can fill the map area. Choose **Close** or press **Esc** to return to the map without stopping playback. If the volume slider is hidden, use the speaker button to enter a level.

Open **MIDI Studio** and choose the input that feeds your pipeline. Choose a **Source type**, then **Add source**. Use **Notes** for a chord or arpeggio, **MIDI message** for a single event or **Expression pedal** to try a controller mapping. For a physical controller, choose **MIDI input**, allow MIDI access and select the controller.

Choose a built-in instrument under **Destination** to hear the result in Piper. To send processed messages to a synth, select its port under **Destination** for notes and controllers, or **MIDI out** for messages and pedals. Choose **Start input** to play one input’s sources or **Start all** to play across inputs.

**Master volume only affects Piper’s built-in synth.** Lower the volume on your external instrument before playing through it. Selecting a hardware output sends real MIDI messages to that port.

| If this happens | What to do |
| --- | --- |
| No sound | Check the input, channel and destination. Open **MIDI activity** to see where messages stop. Select a pipe and open **Pipe activity** to inspect it. |
| The hardware port is missing | Check the browser’s MIDI permission and choose **Find MIDI outputs…**. System Exclusive (SysEx) messages may require additional permission. |
| Playback stops unexpectedly | Check **Simulation details** for missing tunings, unsupported settings or a routing loop. |
| A note keeps sounding | Choose **Stop all**, then **MIDI Panic** if needed. Panic affects all 16 channels of selected hardware outputs. If the connection is lost, use the instrument’s own panic control. |

Piper’s built-in synth uses a two-semitone pitch-bend range and melodic sounds on every channel. Drum parts, pitch bends and timing can differ on your equipment. Try the preset on your instruments before a performance.

## Work with ChatGPT or Claude

ChatGPT and Claude can work directly in your open Piper setup. Describe what should come in, what should go out and which slots the agent may change. You can build and test a preset without a Midihub.

[Check what the service can read](#what-chatgpt-and-claude-can-read) · [Set up your connection](#first-time-setup) · [Review and apply edits](#review-and-apply-edits)

### Build and test an octave layer

Select an empty slot. Try these requests in order, approving each proposed edit in Piper before moving on.

1. **Build two voices.** “Route MIDI In A to MIDI Out B unchanged. Send a second voice one octave higher to MIDI Out C.”
2. **Add a mapping.** “Map CC 74 on MIDI In A, channel 1, to the second voice’s Transpose amount. Limit it to 0 through 12 semitones.”
3. **Test both extremes.** “Silently simulate CC 74 at 0 and then at 127. After each value, play and release note 60 on the same channel. Show me the notes and releases at both outputs.”

The test should show note 60 twice on MIDI Out B and notes 60 and 72 in that order on MIDI Out C. Each note should have a matching release. If the result differs, ask the agent to trace the messages through each pipe, propose a fix and repeat the test after you approve it.

### More ways to use the connection

Adapt the slot numbers, pipe names and ports to your setup.

| Task | Try asking |
| --- | --- |
| Understand a preset | “Follow a note from MIDI In A through every virtual port to its outputs. Which mappings can change the route while I play?” |
| Edit pipelines | “Duplicate pipeline 2 with its mappings. Change only the copy’s output to USB B.” |
| Manage slots | “Compare slots 1 and 2. If slots 3 and 4 are empty, show me a preview of copying slot 1 into both.” |
| Set up port names | “Set the default name for MIDI In A to ‘Keys’. Clear only the preset aliases that already say ‘Keys’ so they inherit the default.” |
| Check compatibility | “Which slots use shared tunings? What would stop me from downloading this setup for firmware 1.16?” |
| Navigate the map | “Highlight every Scale Remap and center the second match without changing my zoom.” |
| Test silently | “Simulate pressing the sustain pedal, playing and releasing a chord, then lifting the pedal. Trace any note that stays on.” |
| Hear the result | “Set up a slow C major arpeggio on MIDI A in MIDI Studio and play it through the built-in synth.” |
| Investigate live MIDI | “Look through recent MIDI activity for CC 74. Which input and channel did it arrive on, and what range of values did it send?” |
| Monitor a Midihub | “Check the active hardware slot. While I play, capture both sides of the Channel Filter in pipeline 2 for five seconds. Which notes did it block?” |

- **Silent tests** run inside Piper without playing audio or sending MIDI to your equipment.
- **MIDI Studio** can play through the built-in synth. Your browser may ask you to start playback in Piper first.
- **Hardware monitoring** requires you to choose **Connect to Midihub** first. The agent can listen to one routed port or pipe at a time for up to eight seconds. It monitors the active hardware preset, which can differ from the slot selected in Piper.

### MCP tool reference

<details>
<summary>Show all 17 tools for ChatGPT and Claude</summary>

Both services use the same Model Context Protocol (MCP) tools. You can ask in plain language or name a tool to specify how you want the agent to work.

| Tool | What it does |
| --- | --- |
| `get_setup` | Summarizes all eight slots, 1.16 compatibility, required tunings and Undo or Redo availability. Inspects any slot without switching. |
| `get_selected_preset` | Reads the selected slot’s pipelines, pipes, settings, mappings and port names, including unused ports. |
| `get_pipe_catalog` | Looks up pipe types, parameter ranges, defaults, scales, mapping targets and supported edits. |
| `navigate_map` | Highlights matches, selects and centers a pipe, pans or zooms without editing the preset. |
| `select_preset` | Switches the selected slot in Piper when automatic edits are enabled. |
| `propose_selected_preset_edits` | Shows a batch of changes for review, even when automatic edits are enabled. |
| `apply_selected_preset_edits` | Edits pipelines, pipes, parameters, mappings and port names in one undoable batch. Follows your review preference. |
| `edit_setup` | Copies a preset to one or more slots, clears slots, or uses Undo and Redo. |
| `get_device_settings` | Reads the open setup’s device settings, default port names and shared tunings. |
| `edit_device_settings` | Changes the hardware button, preset switching, device identity, default port names or tunings in the open setup. |
| `test_selected_preset` | Simulates timed messages or Studio sources silently. Traces routing, dropped messages, mappings and possible stuck notes. |
| `get_midi_studio` | Checks sources, clocks, volume, playback state, held inputs and sounding notes. |
| `edit_midi_studio` | Configures software sources, input clocks and master volume in this browser. |
| `control_midi_studio` | Starts or stops internal playback, controls clocks and transport, or sends a pedal value or MIDI message inside Piper. |
| `read_midi_activity` | Searches recent events, reads captured hardware activity or waits for the next matching message. |
| `get_midihub_status` | Checks the USB connection, firmware, active hardware slot and whether the device has unsaved edits. |
| `monitor_midihub` | Lists available hardware targets or captures MIDI at a routed port or on both sides of one pipe. |

</details>

### First-time setup

Open or create a setup in Piper, then choose **Connect to AI** and select **ChatGPT** or **Claude**. On small screens, look under **Menu**. Keep the Piper tab open and connected to the internet while you work in chat.

If the toolbar shows **connected**, you can start asking questions. If Piper shows a code, follow the steps for [ChatGPT](#chatgpt) or [Claude](#claude). If you already installed Piper in that service, see [Switch or reconnect](#switch-or-reconnect).

Leave the pairing dialog open. You’ll use the **Server address** to add Piper to your service, then the **Pairing code** to connect it to this tab. Both services use the same server address.

```text
https://piper-relay.diab0lus.workers.dev/s/piper/mcp
```

Use **Hide instructions** or **Show instructions** beside **Copy** to change the help shown below the code. Piper remembers your choice separately for each service.

#### ChatGPT

You’ll need ChatGPT on the web with permission to [add a custom MCP server](https://developers.openai.com/plugins/deploy/connect-chatgpt).

1. In Piper, choose **Open ChatGPT plugins**. In ChatGPT, choose **+ → Add custom MCP server**.
2. Name it **Piper**, enter the **Server address** and select **OAuth**. Review the warning, choose **Create as a plugin** and follow the installation prompts.
3. When **Connect ChatGPT to Piper** opens, copy the current **Pairing code** from Piper, paste it into the prompt and choose **Connect**.
4. Choose **Continue to ChatGPT**. In a new chat, type `@`, select **Piper** and ask “Which preset slot is selected?” Compare the reply with the slot shown in Piper.

#### Claude

1. In Piper, choose **Open Claude connectors**. In Claude, [add a custom connector](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) named **Piper** and enter the **Server address**.
2. Choose **OAuth** and **Claude’s OAuth client (CIMD)** if prompted. Connect **Piper**.
3. When **Connect Claude to Piper** opens, copy the current **Pairing code** from Piper, paste it into the prompt and choose **Connect**.
4. Choose **Continue to Claude**. In a new chat, enable **Piper** under **+ → Connectors** and ask “Which preset slot is selected?” Compare the reply with the slot shown in Piper.

### Review and apply edits

By default, Piper asks you to review edits and playback requests. The agent can inspect any slot, but it edits pipes and runs silent tests in the selected slot. In review mode, you switch slots yourself.

To let the agent switch slots, edit several presets in turn or start internal playback without review, select the active service in Piper and enable **Apply AI edits automatically**. Piper remembers this preference separately for ChatGPT and Claude. You can still ask for a preview. Piper always asks before upgrading the setup format.

**Undo** and **Redo** cover both your edits and your agent’s edits to presets and device settings. Copying a preset to several slots takes one Undo step. MIDI Studio settings are saved separately in your browser.

### Switch or reconnect

Only one service can use a Piper tab at a time. Choose the other service in the toolbar to switch. Piper remembers each pairing in the same browser profile at the same file or web address. It switches directly when it finds a saved pairing.

If Piper displays a new code for a service you’ve already set up, leave the dialog open and use the existing plugin or connector.

- In **ChatGPT**, open the Piper plugin, select **···** next to your account and choose **Reconnect**. Enter the code from Piper.
- In **Claude**, open the Piper connector, choose **Disconnect**, then **Connect**. Enter the code from Piper.

To replace a pairing yourself, select the active service in Piper and choose **Get pairing code**. Closing the dialog cancels an unused code.

### What ChatGPT and Claude can read

Pairing alone doesn’t upload your file. While connected, the selected service can request information from the open tab, including unsaved changes. Review mode allows the same reads and map navigation as automatic editing.

- All eight presets, including descriptions, pipelines, parameters, mappings and port names.
- Device settings, shared tunings, the map view, MIDI Studio settings and playback, routing test results and whether Undo or Redo is available.
- Recent MIDI activity, including message bytes and events from before pairing. Display filters don’t limit access. Choose **MIDI activity → Clear log** before connecting to exclude earlier events.
- With Midihub connected, device status and short captures from a routed port or pipe in the active hardware preset. The hardware slot can differ from the slot selected in Piper.

An agent can run silent routing tests or start internal playback, which can produce sound. It cannot open or close files, connect to Midihub, transfer presets to or from the device or play through external MIDI outputs.

### What passes through the relay

Piper’s Cloudflare relay forwards pairing requests, tool calls, edit instructions, replies and errors over encrypted connections. It processes tool messages in memory without saving their contents. It stores pairing and authorization records, temporarily keeps hashes of pairing codes and uses a hashed network address to limit pairing attempts.

For information about data the selected service receives, see [ChatGPT data controls](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt), [Claude data retention](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data) and your workspace policies.

**Disconnect before opening a private file.** Select the active service and choose **Disconnect**, or close the Piper tab. Closing the dialog leaves access active. Refreshing can resume the connection. Switching services ends the previous service’s access to that tab.

## Use a JSON file with any agent

**Piper JSON alone is enough to create or edit presets.** No pairing is required. The export includes all eight slots, device settings, shared tunings and preserved data. Check the whole setup before sharing it.

1. Open or create a setup and choose **File → Piper JSON · all slots**. The file includes editing instructions for 1.16 and 1.17, plus any blocked routes, inactive mappings and obstacles to using 1.16.
2. Give your agent a copy of the JSON. You can also [include `piper.html` for testing](#test-edits-with-an-optional-copy-of-piper). Specify the slots to edit, the MIDI input and the result you want. Ask for a separate, complete JSON file and a list of what it tested.
3. Save any pending work in Piper, then choose **File → Open file** to open the returned JSON. It replaces the whole setup. Inspect the changes and try the preset in **MIDI Studio**.
4. Choose **File → Download current preset (.mhp)** for the selected slot or **Download setup (.mhd)** for the full setup.

### Test edits with an optional copy of Piper

Give your agent access to the same `piper.html` that exported the JSON, if available. An agent with browser access can open the edited JSON, fix import errors, test the route in **MIDI Studio** and check **MIDI activity** for the expected notes and releases. It can also download and reopen a preset or backup to verify what was saved.

**You can do this entirely offline** with a model and tools that run on your computer. Keep both files local. The agent can open `piper.html` directly in a browser or use compatible JavaScript tools to run the converter and simulator inside it. A cloud agent still needs internet access.

If your agent can’t run Piper, ask for a test plan you can follow yourself. The [Piper JSON developer reference](json-developer-reference.md#test-edits-offline-with-an-agent) explains how an agent can check its work.

## Save and share your work

Piper shows the filename and flags **Unsaved edits**. Open **File** to check what changed and choose what to keep.

| Command | What you get |
| --- | --- |
| **Download setup (.mhd)** | All eight presets, device settings and shared tunings. |
| **Download current preset (.mhp)** | The selected preset and its port names. The receiving device supplies shared settings and tunings. |
| **Piper JSON · all slots** | The full setup as editable [Piper JSON](json-developer-reference.md), including instructions for an AI agent. |
| **Editor JSON · current slot** | The selected preset for Midihub Editor 1.17. Use `.mhp` for **Micro Scale** or to keep the saved mapping order if Piper warns that it would change. |

When you request an `.mhd` or Piper JSON download, Piper clears **Unsaved edits** for the whole setup. An `.mhp` download clears it only for the selected slot. Editor JSON leaves it unchanged. Check that your download reached disk before closing Piper.

**Save as…** lets you choose a name and folder for the full setup and confirms when the write succeeds. If that command is unavailable, right-click a download and choose **Save Link As…**.

Piper keeps a recovery copy, Undo and Redo history, and preferences in browser storage when available. Moving the HTML file, switching browser profiles or clearing storage can make that copy unavailable. Keep a separate backup. MIDI Studio settings stay in the browser and playback stops on reload.

If you see **Recovery unavailable**, choose **Download setup (.mhd)** before closing or reloading Piper. The last recovery copy may be missing recent edits. After a reload, check **File** for the time of the restored copy when available.

Before sharing a setup, check the other seven slots, descriptions, port names, device settings and preserved data. Share a single preset if that’s all the recipient needs.

### Use a preset with an older Midihub

Piper opens Midihub 1.16 and 1.17 files. New setups start in 1.16. All pipes are visible. If an edit requires 1.17, Piper asks before upgrading the whole setup. Cancel to keep the original, or use **Undo** to reverse an accepted upgrade and the edit together.

In a 1.17 setup, choose **File → Download for 1.16…** for a compatible copy. USB export checks the connected device automatically. Piper checks only the selected slot for a preset and all eight slots for a full setup. If conversion is blocked, Piper identifies the pipe, setting or mapping to change.

Piper leaves the device firmware unchanged. See [Blokas releases](https://community.blokas.io/c/midihub/midihub-releases/13) for firmware and Midihub Editor updates.

## Back up your Midihub

1. Save your open Piper work with **File → Download setup (.mhd)** so you can reopen it after the backup.
2. Save any unsaved hardware edits you want to keep in Midihub Editor, then disconnect it from the device.
3. Choose **Midihub transfers → Import everything from Midihub** and select your device if prompted.
4. Choose **File → Download setup (.mhd)**. Give this `.mhd` a distinct backup name and keep it separate from your edited setup.
5. Reopen the setup you want to send with **File → Open file**.

## Export to Midihub

Open **Midihub transfers** and choose the scope of the write.

| Command | What changes on Midihub |
| --- | --- |
| **Export preset to Midihub** | Choose a **Destination slot**. Piper replaces that slot with the selected preset and makes it active. Other preset slots and shared tunings stay intact. |
| **Export everything to Midihub** | Piper writes all eight slots, device settings and shared tunings. **Empty slots in Piper clear those slots on Midihub.** Midihub activates each slot in turn and finishes on the setup’s **Device settings → Preset switching → Last stored preset**. |

Review which occupied slots will be replaced or cleared, any shared settings or tuning changes, and the final active slot. If you started with a single preset and want to keep the device’s other settings, export just that preset.

Piper blocks exports when Midihub reports unsaved edits. Resolve those in Midihub Editor before retrying. Once you confirm, keep USB power connected and wait for Piper to verify the saved data. **Undo** in Piper cannot reverse a hardware write.

## Recover from an interrupted transfer

**Keep the setup you intended to send open in Piper.** Earlier slots may already have been written. The error message lists the slots Piper verified and any write it couldn’t confirm.

1. Reconnect Midihub if necessary. **Midihub connected** tells you the USB connection is open.
2. Choose the same export again under **Midihub transfers**. Piper reads the device automatically and prepares a fresh preview. Importing the full setup would replace the copy you’re trying to send.
3. Review the preview and confirm the export or cancel. If a slot is unreadable, Piper cannot back up its previous contents.

To repair one unreadable slot, open a known-good preset, choose **Export preset to Midihub**, select the affected slot and confirm **Restore slot N**. For the entire device, open a known-good `.mhd`, choose **Export everything to Midihub** and confirm **Restore full setup**. You can still use **Import preset from Midihub** to retrieve a different readable slot.

### Get help

[Report a problem](https://github.com/diab0lus/piper/issues) with the Piper version, browser, operating system, steps and exact message. For hardware problems, include the firmware version and what Piper reported after the transfer. Share files only if you’re comfortable making them public.

Piper is an independent project distributed under the [GNU GPL v3](../LICENSE). It is not an official Blokas editor.

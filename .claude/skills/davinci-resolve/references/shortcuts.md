# DaVinci Resolve default keyboard shortcuts

Source: the DaVinci Resolve 21 Reference Manual's "Keyboard Shortcuts in This Chapter"
tables, plus shortcuts the Resolve 20 training books use in their steps. Page numbers are
PDF pages (`rm` = Reference Manual, `bg` `eg` `cg` `fa` `vfx` `avfx` = the books; see
[training.md](training.md)). These are the **DaVinci Resolve** keyboard preset. If the user
chose a Premiere Pro, Final Cut Pro, Avid or Pro Tools preset at Quick Setup, many keys differ.

## Read this first

- **Mac to Windows/Linux:** Command becomes **Ctrl** and Option becomes **Alt**. Shift is the
  same. The Mac Control key is unused by default, so it's free for custom shortcuts (rm p56,
  p71). The tables below give the Mac form, so convert it for a Windows user and show both forms if their OS is unknown.
- **Focus matters.** One key can do different things in different panels. The panel with focus
  has a red line along its top edge. Turn that on in Preferences > User > UI Settings >
  "Show focus indicators" (rm p57, p127). If a shortcut "does nothing", click the right panel first.
- **Find or change any shortcut:** DaVinci Resolve > Keyboard Customization
  (**Option-Command-K**). Type in the Search box, click the Keystroke cell and press the new
  keys, then Save as a new preset; the built-in presets can't be overwritten. The Options (…)
  menu exports and imports presets (bg p433-439, rm p125-130).
- **Effects search anywhere:** **Shift-Space** opens the effects search on the Cut, Edit,
  Color and Fairlight pages, and the Select Tool search on Fusion (rm p3597).

## Pages and windows

| Action | macOS | Notes |
|---|---|---|
| Project Manager | Shift-1 | rm p21 |
| Media / Cut / Edit / Fusion / Color / Fairlight / Deliver page | Shift-2 / 3 / 4 / 5 / 6 / 7 / 8 | rm p21; also Workspace > Switch to Page |
| Project Settings | Shift-9 | rm p21 |
| Preferences | Command-, | bg, eg |
| Keyboard Customization | Option-Command-K | bg p433 |
| New project / Save / Save As | (File menu) / Command-S / Command-Shift-S | rm p89 |
| Timeline backup | Option-Command-S | rm p92 |
| Import media | Command-I | fa, rm |
| Import timeline (AAF, XML, EDL, DRT, OTIO) | Shift-Command-I | rm p391 |
| Export timeline | Shift-Command-O | rm |
| Export project (.drp) | Command-E | bg |
| New timeline / new bin | Command-N / Shift-Command-N | bg, eg |
| Undo / Redo | Command-Z / Shift-Command-Z | rm p72; Edit > History lists steps |
| Quit | Command-Q | |
| Video scopes window | Shift-Command-W | rm p852 |
| Full-screen viewer (Color) | Shift-F | rm, cg |
| Cinema viewer (Edit, Cut) | Command-F (books) or P (manual); Esc exits | eg p155, rm p839 |
| Enhanced viewer (Color) | Option-F | cg |

## Playback and navigation (Media, Cut, Edit, Fairlight)

| Action | macOS | Source |
|---|---|---|
| Play / stop | Space | rm p891 |
| Reverse / stop / forward | J / K / L | rm p892 |
| Faster | press J or L again | rm p892 |
| Fast reverse / fast forward | Shift-J / Shift-L | rm p892 |
| Slow play (1/2, 1/4, 1/8) | Shift-K | rm p892 |
| Slow motion back / forward | hold K+J / hold K+L | rm p892 |
| One frame back / forward | Left / Right Arrow (or hold K and tap J / L) | rm p891 |
| One second back / forward | Shift-Left / Shift-Right Arrow | rm p891 |
| Previous / next edit | Up / Down Arrow | rm p891 |
| First / last frame of current clip | ; / ' | rm p891 |
| Previous / next keyframe | Shift-; / Shift-' | rm p891 |
| Previous / next marker | Shift-Up / Shift-Down Arrow | rm p891 |
| Previous / next gap | Option-Command-; / Option-Command-' | rm p891 |
| Timeline start / end | Home / End | rm p891 |
| Go to In / Out point | Shift-I / Shift-O | rm p891 |
| Play again from start point | Option-L | rm p885 |
| Stop, return to start point | Option-K | rm p885 |
| Play around selection / current frame | / | rm p1096 |
| Loop on/off | Command-/ | rm p1096 |
| Play In to Out | Option-/ | eg, fa |
| Skim in a viewer | hold C and drag | rm p891 |
| Audio scrubbing on/off | Shift-S | bg, eg |
| Zoom timeline in / out | Command-= / Command-- | bg, eg |
| Zoom to fit | Shift-Z | bg, fa |
| Toggle Source / Timeline viewer | Q | rm p817 |
| Focus panel: bins, clips, source viewer, timeline, timeline viewer, effects, index, inspector | Command-1 / 2 / 3 / 4 / 5 / 6 / 7 / 9 | rm p817 |

## Marking

| Action | macOS | Source |
|---|---|---|
| Set In / Out | I / O | rm p885 |
| Video-only In / Out | Option-Shift-I / O | rm p885 |
| Audio-only In / Out | Command-Shift-I / O | rm p885 |
| Clear In / Clear Out / clear both | Option-I / Option-O / Option-X | rm p989 |
| Mark the clip under the playhead | X | rm p989 |
| Mark the selected clips | Shift-A | rm p989 |
| Add marker (playback continues) | M | rm p885 |
| Add marker and type a note | Command-M | rm p885 |
| Modify / delete marker | Shift-M / Option-M | rm p885 |
| Create subclip from In-Out | Option-B | rm p885 |
| Keywords 1-9 / clear keywords | Option-Shift-1…9 / Option-Shift-0 | bg, eg |

## Editing into the timeline (Edit page)

| Edit | macOS | Source |
|---|---|---|
| Insert | F9 | rm p912 |
| Overwrite | F10 | rm p912 |
| Replace | F11 | rm p912 |
| Place on Top | F12 | rm p913 |
| Ripple Overwrite | Shift-F10 | rm p913 |
| Fit to Fill | Shift-F11 | rm p913 |
| Append to End | Shift-F12 | rm p913 |
| Video destination to track 1-8 | Option-1…8 | rm p912 |
| Audio destination to track 1-8 | Option-Command-1…8 | rm p912 |
| Move video / audio destination up or down | Command-Shift-Up/Down / Command-Option-Up/Down | rm p989 |
| Auto-select video track 1-8 / all | Option-F1…F8 / Option-F9 | rm p989 |
| Auto-select audio track 1-8 / all | Option-Command-F1…F8 / Option-Command-F9 | rm p989 |
| Lock video track 1-8 / all | Option-Shift-1…8 / Option-Shift-9 | rm p912 |
| Lock audio track 1-8 / all | Option-Shift-F1…F8 / Option-Shift-F9 | rm p912 |
| Match frame | F | eg, rm |
| Snapping on/off | N | rm p912 |
| Linked selection on/off | Shift-Command-L | rm p912 |
| Link / unlink clips | Option-Command-L | eg |

On a Mac laptop, the F-keys may need the Fn key, or the "Use F1, F2… as standard function
keys" setting in macOS.

## Selecting, cutting and trimming

| Action | macOS | Source |
|---|---|---|
| Selection mode / Trim mode / Dynamic trim / Blade | A / T / W / B | rm p1095, p963 |
| Select nearest edit / clip under playhead | V / Shift-V | rm p912 |
| Cycle outgoing / incoming / both sides of an edit | U | rm p912 |
| Cycle video+audio / video only / audio only | Option-U | rm p912 |
| Select clips forward on this track / backward | Y / Command-Y | rm p912 |
| Select clips forward on all tracks / backward | Option-Y / Command-Option-Y | rm p912 |
| Split clips at playhead | Command-B (Razor) or Command-\ (Split Clip) | rm p912, p3947 |
| Delete, leave gap (lift) | Delete (Backspace) | rm p912 |
| Ripple delete, close gap | Forward Delete; the books use Shift-Delete (Shift-Backspace) | rm p912, eg |
| Cut / ripple cut / copy / paste / paste insert | Command-X / Command-Shift-X / Command-C / Command-V / Command-Shift-V | rm p963 |
| Paste attributes | Option-V | bg, eg |
| Duplicate clips | Option-drag | rm p978 |
| Swap clip left / right | Shift-Command-, / Shift-Command-. | bg, eg |
| Move clip up / down a track | Option-Up / Option-Down Arrow | eg, fa |
| Enable / disable clip | D | rm p963 |
| Change clip duration | Command-D | rm p963 |
| Nudge 1 frame / 5 frames | , and . / Shift-, and Shift-. | rm p1096 |
| Toggle slip / slide (Trim mode) | S | rm p1096 |
| Extend edit to playhead | E | rm p1096 |
| Trim start / end to playhead | Shift-[ / Shift-] | rm p1096 |
| Ripple trim start / end to playhead | Shift-Command-[ / Shift-Command-] | rm p1097 |
| Dynamic trim back / forward | Command-J / Command-L | rm p1095 |
| Shuffle (swap) while dragging | hold Command-Shift | rm p963 |

## Effects, speed and audio in the timeline

| Action | macOS | Source |
|---|---|---|
| Add standard transition (Cross Dissolve) | Command-T | rm p777 |
| Video-only / audio-only transition | Option-T / Shift-T | bg, rm |
| Retime controls | Command-R | rm p1261 |
| Freeze frame | Shift-R | rm p1254 |
| Add keyframe / static keyframe | Command-[ / Command-] | rm |
| Delete keyframe | Option-] | rm |
| Show keyframe editor | Shift-Command-C | eg |
| Volume ±1 dB / ±3 dB | Option-Command-= / - and Option-Shift-= / - | rm p1140 |
| Record voiceover | Timeline > Record Voiceover (no default key) | rm p1137 |
| Render cache mode cycle | Option-R | bg |
| Viewer overlays on/off | Shift-` | bg, eg |
| Effects search | Shift-Space | rm p3597 |

## Color page

| Action | macOS | Source |
|---|---|---|
| Serial node after / before / at end | Option-S / Shift-S / Option-K | rm p3457 |
| Parallel / layer / outside node | Option-P / Option-L / Option-O | rm p3457, p3509, p3481 |
| Splitter/combiner | Option-Y | rm p3507 |
| Serial node with circle / linear / polygon / curve window | Option-C / Option-Q / Option-G / Option-B | rm p3325 |
| Enable/disable selected node | Command-D | bg, cg |
| Bypass all grades (before/after) | Shift-D | bg |
| Toggle the clip's grade off and on | Option-D | bg p237, p265 |
| Previous / next node | Option-Shift-; / Option-Shift-' | rm p3453 |
| Reset all grades and nodes | Command-Home | cg |
| Auto color | Option-Shift-C | rm p3183 |
| Grade from one / two clips back | = / - | rm p3425 |
| Copy / paste grade | Command-C / Command-V (or middle-click a source thumbnail) | rm p3425 |
| Grab still | Option-Command-G | rm p3136 |
| Wipe on/off / invert wipe | Command-W / Option-W | cg, rm |
| Highlight (qualifier view) / high contrast | Shift-H / Option-Shift-H | bg, rm p3308 |
| Primaries / log wheels | Option-Z | cg |
| New / default version | Command-Y / Command-U | cg, rm |
| Memories A-H save / load | Option-1…8 / Command-1…8 | rm |
| Track forward / reverse (tracker) | Command-T / Option-T | rm |
| Printer-light keypad keys | Option-Command-` | rm p3212 |

## Fusion page

| Action | macOS | Source |
|---|---|---|
| Add a node by name | Shift-Space, type, Return | vfx, avfx |
| View node in viewer 1 / 2 | select node, press 1 / 2 | vfx, avfx |
| Frame the selection in a viewer | F | avfx |
| Show full color / red / green / blue / alpha / Z | C / R / G / B / A / Z (click the viewer first) | rm p1515, vfx |
| Swap the main inputs of a node | Command-T | rm |
| Node pass-through (off/on) | Command-P | rm |
| Group / open a group | Command-G / Command-E | rm |
| Select all nodes | Command-A | rm |
| Paste instance | Command-Shift-V | rm |
| Set keyframe (spline editor) / make linear | Command-K / Shift-L | rm |
| Delete keyframe (keyframes editor) | Command-Delete | vfx |
| Show original node types | hold Command-Shift-E | rm |
| Paint: brush size / pick color / clone source | Command-drag / Option-click / Option-click | rm p2695 |
| Viewer zoom 100% / 200% | Command-1 / Command-2 (pointer over the viewer) | rm |
| Transform to rotate gizmo (3D) | W | avfx |

## Fairlight page

| Action | macOS | Source |
|---|---|---|
| Pointer / range mode | A / R | fa, rm |
| Select track 1-8 | Command-Option-1…8 | fa |
| Move track selection up / down | Command-Option-Up / Down | fa |
| Exclusive solo | Shift-X | fa |
| Smart zoom to selection / track | Shift-E / Command-Option-E | fa, rm |
| Fit timeline | Shift-Z | fa |
| Duplicate selection | Shift-Command-D | fa |
| Trim to selection | Shift-Command-T | fa |
| Nudge 1 frame / multi-frame | , . / Shift-, Shift-. | fa |
| Move clip to next / previous track | Option-Down / Option-Up | fa |
| Clip gain keyframe | Option-click the gain line | fa |
| Delete gain keyframe | Command-Option-click | fa |
| Go to the mouse pointer (Resolve 21) | C | nf |

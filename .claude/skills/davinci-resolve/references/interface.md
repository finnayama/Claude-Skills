# How DaVinci Resolve is laid out

Resolve is one application divided into **pages**, each a full-screen workspace for one stage of
post. The buttons along the bottom edge switch pages, and **Shift-2 to Shift-8** switch
them from the keyboard. Every page works on the same project and the same timelines, so a cut made on the Edit
page shows up graded on Color and mixed on Fairlight. Nothing is exported between pages.
References are to Reference Manual (`rm`) PDF pages.

## The mental model to teach first

1. **Project Manager** (Shift-1): the projects in the current *project library* (older versions
   call this a database). Projects live in the library, not as files you save beside your media.
   File > Export Project writes a portable `.drp` (rm p75-96).
2. **Media Pool:** importing *links* to your files. Resolve never copies or changes the
   originals (bg p440 answer 2). Moving or renaming a file on disk makes the clip go offline,
   and the fix is to relink it (bg p31).
3. **Timelines** are clips in the Media Pool. A project can hold many: versions, a vertical cut, a
   trailer. Duplicate one before a big change (Edit > Duplicate Timeline, rm p864).
4. **Settings live in three places** (rm p16-19):
   - *Project Settings* (Shift-9): timeline resolution, frame rate, color science. This is per project.
   - *Preferences > System*: hardware, GPU, media storage (the scratch disk for cache files), plugins.
   - *Preferences > User*: UI, autosave (Live Save, project backups), editing defaults, keyboard.
5. **Frame rate is fixed once media is in a timeline.** Set timeline resolution and frame rate
   in Project Settings > Master Settings *before* importing. Resolution can change later, because
   Resolve is resolution independent (rm p144). A single timeline can have its own settings:
   right-click the timeline > Timelines > Timeline Settings, then uncheck Use Project Settings (bg p577).

## The pages

| Page | Key | For | Main panels |
|---|---|---|---|
| Media | Shift-2 | importing, organizing, syncing audio, metadata, cloning cards | Media Storage browser, Viewer, Media Pool, Metadata editor, Audio meters (rm p21-24, p352) |
| Cut | Shift-3 | fast editing, social and short content, quick turnarounds | Media Pool, one viewer, upper (overview) and lower (detail) timelines, Inspector, Quick Export (rm p25-27, p654) |
| Edit | Shift-4 | full editing, the usual home page | Media Pool, Effects Library, Edit Index, Source + Timeline viewers, Inspector, Timeline, Mixer, Metadata, Keyframes (rm p28-33, p814) |
| Fusion | Shift-5 | node-based compositing, VFX, motion graphics, titles | Viewers 1 and 2, Toolbar, Node Editor, Inspector, Effects Library, Keyframes and Spline editors (rm p35-40, p1324) |
| Color | Shift-6 | grading, color management, tracking, noise reduction | Viewer, Gallery, LUT browser, Node Editor, mini timeline, palettes (wheels, curves, qualifier, windows, tracker, blur, key, sizing), scopes (rm p41-45, p3097) |
| Fairlight | Shift-7 | audio editing, mixing, recording VO and ADR, loudness | audio timeline, mixer, meters and loudness, Sound Library, ADR, Inspector, Effects Library (rm p46-51, p3815) |
| Deliver | Shift-8 | rendering files, the render queue, presets | Render Settings, timeline, Viewer, Render Queue (rm p51-54, p4176) |
| Photo (new in 21) | Workspace > Switch to Page | still-photo albums, RAW editing, tethered capture, batch export | (rm p589-652) |

Hide pages you never use with Workspace > Show Page; their effects stay applied (rm p20).
The Cut page is the default first page. Most teaching starts on Edit, and the Beginner's Guide
starts there too.

**Cut versus Edit:** they share the same timeline. Cut is faster for assembling and trimming.
It has Smart Insert, Append, Ripple Overwrite, Close Up, Place on Top and Source Overwrite
buttons, Source Tape view, Sync Bin and Smart Bins. Edit has the full trim tools, track
controls, keyframe editor, Edit Index, dual viewers and the complete Effects Library.
Teach beginners Edit first, then show Cut for speed.

## Inside every page

- **Interface toolbar** (top strip): toggles that page's panels on and off. Right-click it to show
  icons only (rm p57).
- **Inspector** (top right on Cut, Edit and Fusion): every setting for whatever is selected.
  - Video tab: Transform (zoom, position, rotation, flip), Cropping, Dynamic Zoom, Composite
    (blend mode, opacity), Speed Change, Stabilization, Lens Correction, Retime and Scaling.
  - Also Audio, Effects, Transition, Image, File and Subtitle tabs.
  - The diamond button beside a parameter keyframes it (rm p941-961, p1291).
- **Effects Library** (Edit, Cut, Fusion, Fairlight):
  - *Toolbox*: Video Transitions, Audio Transitions, Titles, Generators, Effects (Adjustment
    Clip, Fusion Composition and more).
  - *Open FX*: Resolve FX filters and transitions, plus installed plugins.
  - *Audio FX*: Fairlight FX.
  - Star an effect to add it to Favorites (rm p824-826).
- **Viewer overlays and options:** the viewer's dropdown handles transform, crop, Fusion and
  annotation overlays, safe areas (View > Safe Area) and the "Bypass Color and Fusion" toggle.
  Shift-` hides the overlays.
- **Workspace menu:** layout presets (save, load, export), Reset UI Layout, Dual Screen,
  Full-screen viewer modes, Video Scopes, Console, Background Activity (rendering in the
  background, new in 21) (rm p58-63, p4190).

## Free versus Studio

The free version covers editing, color, Fusion, Fairlight and delivery, and most lessons in
the books work in it. **Studio** (a paid licence) adds the DaVinci Neural Engine AI
features, extra Resolve FX and Fairlight FX, HDR and stereoscopic tools, more GPU and codec
support, collaboration and higher resolutions. Before teaching any feature on the list below, check that the
user has Studio, and give a free alternative if they don't. The full list with pages is in
[effects.md](effects.md#studio-only), and every `S` row in
[manual-index.tsv](manual-index.tsv) is Studio-only.

Commonly asked-for Studio-only features:
- AI transcription, text-based editing, IntelliScript, Create Subtitles from Audio, AI Animated Subtitles
- Smart Reframe, Magic Mask v2, Super Scale, Motion DeBlur, Scene Cut Detection
- Voice Isolation, Dialogue Separator, Music Remixer, AI Music Editor, Audio Assistant,
  Voice Convert, Speech Generator, Remove Silence
- Temporal and spatial Noise Reduction, Face Refinement, Beauty, Film Look Creator, Film Grain,
  Halation, Lens Flare, Lens Blur, Dehaze, UltraSharpen, Object Removal, Deflicker
- Multicam SmartSwitch, IntelliSearch, Slate Finder, Cryptomatte, Deep image compositing

Free-version workarounds the books and manual support:
- Captions: transcribe with the repo's `speech-to-text` skill (Whisper) to get an SRT, then
  File > Import > Subtitle (eg p617) and drag it onto the timeline.
- Vertical reframing: use a vertical timeline with "Scale full frame with crop", then set
  Inspector > Transform Position by hand or with keyframes (bg p577-595).
- Noise reduction without Studio: in Fairlight FX, Noise Reduction (audio) is free. For video,
  try a gentle Gaussian Blur or Box Blur at low Blend, which is a much weaker substitute.
- Background voice cleanup: Fairlight FX Noise Reduction, De-Esser, De-Hummer, Dialogue
  Processor (all free).

## Menus: where things live

| Menu | Notable items |
|---|---|
| DaVinci Resolve | Preferences (Command-,), Keyboard Customization, Extras Download Manager (rm p131) |
| File | New Project, New Timeline, New Bin, Import (Media, Timeline, Subtitle, Fusion composition), Export (Timeline, Subtitle, Project, Current Frame as Still), Quick Export, Project Manager, Project Settings, Media Management, Create Timeline Backup |
| Edit | Undo History, Ripple Cut, Paste Attributes, Remove Attributes, Duplicate Timeline, Delete Gaps, Insert, Overwrite, Replace, Place on Top, Fit to Fill, Append |
| Trim | Normal / Trim / Dynamic Trim / Blade mode, Trim Start / End, Extend Edit, Nudge, Slip, Fade In / Out to Playhead |
| Timeline | Add Transition, Razor, Detect Scene Cuts, AI Tools (Audio Assistant, Create Subtitles from Audio, Speech Generator), Record Voiceover, Audio (bounce, mute, solo), Selection Follows Playhead, Snapping, Linked Selection, Sync Lock |
| Clip | New Compound Clip, New Fusion Clip, Freeze Frame, Retime Controls, Change Clip Speed / Duration, Audio Operations (Trim Audio Levels, Ripple Delete Silence), AI Tools (Voice Convert, Dialogue Matcher), Take Selector, Multicam |
| Mark | In / Out (and video-only, audio-only), Add Keyframe, Add Marker, Modify Marker, Add Flag, Set Clip Color, Create Subclip |
| View | Bypass Color and Fusion, Safe Area, Show Markers / Flags, Viewer Overlay, Show Audio Track Layers |
| Playback | Render Cache (Off / Smart / User), Proxy Handling, Timeline Proxy Resolution, Use Optimized Media if Available, Fast Review, Loop, Go To |
| Fusion, Color, Fairlight | page-specific: Color has Nodes, Reset, Versions, Stills, Memories, Auto Color, Apply Grade From One / Two Clips Prior; Fairlight has Bus Format, Exclusive Solo, Batch Fades, Test Tones |
| Workspace | Switch to Page, Show Page, Layout Presets, Reset UI Layout, Video Scopes, Viewer Mode, Dual Screen, Background Activity, Console |
| Help | the Reference Manual and Release Notes |

The manual's appendix "Menu Descriptions" (rm p4429-4443) lists every menu item with the
page that explains it. Use it when someone asks "what does menu X do".

## Performance: the three fixes, in order

Playback stutters with H.265, 10-bit, 4K or phone footage (rm p196-224).
1. **Proxies.** Select clips > right-click > Generate Proxy Media. Proxies are
   small edit-friendly copies, and Playback > Proxy Handling switches between proxy and
   original. Renders use the originals unless "Use Proxy Media" is ticked in the Deliver
   page's advanced settings (rm p214-219, p4187, eg p347).
2. **Timeline Proxy Resolution.** Playback > Timeline Proxy Resolution > Half or Quarter lowers
   playback quality only (rm p201).
3. **Render cache.** Playback > Render Cache > Smart caches heavy effects and grades in the
   background, shown as a red line turning blue above the clip. Delete it with Playback > Delete
   Render Cache (rm p206-211).

Optimized media is the older relative of proxies (right-click > Generate Optimized Media,
then Playback > Use Optimized Media if Available) (rm p202). Media storage location
(Preferences > System > Media Storage) should be a fast drive with free space (bg p20).

## Saving, backups and archiving

- **Live Save** (Preferences > User > Project Save and Load) saves every change. **Project
  Backups** keeps timed copies in the same panel (bg p441 answer 4, rm p114).
- **Timeline backups:** File > Create Timeline Backup (Option-Command-S) (rm p92).
- **Move a project to another computer:** in Project Manager, right-click > Export Project
  Archive to bundle the project with its media into a `.dra` folder. Export Project (`.drp`)
  saves only the project (bg p617, rm p96).
- **Project libraries** are switched and backed up from the Project Manager's library sidebar
  (bg p618-623, rm p4307).

# Editing recipes (Media, Cut and Edit pages)

Short, verified procedures to teach from. Keys are macOS (Command becomes Ctrl and Option
becomes Alt on Windows). Pages are PDF pages: `rm` is the Reference Manual, `bg` the Beginner's
Guide, `eg` the Editor's Guide. Each recipe names the longer lesson to send a learner to.

## 1. Start a project the right way

1. Project Manager (Shift-1) > **New Project**, name it, Create.
2. **Shift-9 Project Settings > Master Settings:** set timeline resolution (1920x1080, 3840x2160)
   and **timeline frame rate** to match the camera, for example 25, 29.97 or 59.94. The frame rate
   locks once a timeline has clips (rm p144). Save.
3. Optional, for footage from mixed sources: Color Management > Color science **DaVinci YRGB
   Color Managed** (rm p153; see [color.md](color.md)).
4. Lessons: bg p386-404 (Lesson 7), eg p292-300.

## 2. Import and organize

- **Media page:** browse in Media Storage and drag files or whole folders into the Media Pool.
  Dragging a folder keeps its structure as bins. You can also press Command-I on any page
  (bg p375, rm p379).
- If Resolve asks to change the project frame rate to match the first clip, accept only if it's
  the rate you want.
- **Bins** (Shift-Command-N) for organizing. **Smart Bins** fill automatically from metadata
  rules or keywords. **Power Bins** are shared across all projects, which makes them good for logos
  and music (bg p34, p395-409; eg p340).
- **Sync separate audio:** select the clips or bin > right-click > **Auto Sync Audio > Based on
  Waveform** (or Timecode) (rm p455, bg p378).
- Mark selects: In/Out with I/O, then **Option-B** makes a subclip. Rate clips with keywords
  (Option-Shift-1…9) and, in Resolve 21, star ratings (bg p413).
- **Relink** offline media (red clips): right-click > Relink Selected Clips and point at the folder
  (bg p31, rm p416).

## 3. Make a timeline and get clips into it

1. **Command-N** (File > New Timeline), or select clips > right-click > Create New Timeline Using
   Selected Clips (rm p863).
2. Open a clip in the Source viewer (double-click), set **I** and **O**, then:
   - drag from the viewer to the timeline, or onto the Timeline viewer's edit overlays; or
   - press **F9 Insert**, **F10 Overwrite**, **F12 Place on Top**, **Shift-F12 Append**
     (rm p912-913).
3. Clips go to the tracks whose **destination controls** are on: the V1/A1 patches at the track
   headers. Option-1…8 picks the video destination and Option-Command-1…8 the audio one
   (rm p990).
4. **Replace a shot** but keep its timing: mark a frame in the source and place the playhead on
   the timeline clip, then press **F11** (eg p122, rm p1006). **Fit to Fill** (Shift-F11) speeds the
   source up or down to fill the marked gap.
5. **Match frame (F)** opens the timeline clip's source at the same frame (eg p193).

## 4. Cut, delete and close gaps

| Goal | Do this | Ref |
|---|---|---|
| Cut at the playhead | Command-B (or Command-\\) | rm p912 |
| Cut wherever you click | Blade tool **B**, click clips; press **A** to go back | eg p127 |
| Remove a clip, keep the gap | select, Delete | rm p933 |
| Remove a clip and close the gap | select, Shift-Delete (Mac) or Shift-Backspace (Win), or Forward Delete | rm p933, eg |
| Remove a marked range | I and O on the timeline, then Shift-Delete | fa, eg |
| Close every gap | Edit > Delete Gaps | rm p935 |
| Trim the head or tail of the clip under the playhead | Shift-[ or Shift-] | rm p1096 |
| ...and ripple the rest along | Shift-Command-[ or Shift-Command-] | rm p1097 |
| Ripple-trim the selected edit to the playhead | E (extend edit) | rm p1096 |

**Selection mode (A)** resizes without moving anything else and leaves gaps. **Trim mode (T)**
ripples: dragging a clip end moves everything after it, and dragging a clip's middle slips its
content (rm p1086-1119). Tell beginners which mode they're in, because it explains most
"why did everything move" moments.

## 5. Trimming like an editor (Trim mode, T)

- **Ripple:** drag an edit's left or right half. The timeline lengthens or shortens.
- **Roll:** drag the center of an edit. One clip gets longer and its neighbour shorter, so the
  overall duration stays the same.
- **Slip:** drag the middle of a clip's top half to change which frames show, keeping its position.
- **Slide:** drag the clip's name bar to move it, borrowing from its neighbours.
- **Keyboard:** **V** selects the nearest edit, **U** cycles which side, **,** and **.** nudge 1
  frame and Shift nudges 5; **S** toggles slip and slide (rm p1095).
- **Dynamic trim (W):** select an edit, then trim live with J K L during playback (eg p215).
- Lessons: eg p107-121, bg p101-113.

## 6. J and L cuts (split edits)

1. Linked clips move together. Option-click selects just the audio or just the video part
   (rm p1136), or turn off Linked Selection (Shift-Command-L).
2. In Trim mode, roll the audio edit earlier (a J cut: you hear the next shot first) or later (an L
   cut). Alternatively select an edit and press E with the playhead where you want it (eg p208).
3. Turn Linked Selection back on afterwards.

## 7. B-roll over an interview

1. Lay the interview on V1/A1.
2. Put B-roll on **V2**: drag it there, or mark it and use **F12 Place on Top**. To use only its
   picture, Option-drag from the Media Pool (video only, rm p916) or turn off its audio
   destination first.
3. Hide sound bites' jump cuts with B-roll, or add a 2-6 frame **Smooth Cut** transition (rm p778).
4. Lessons: eg p72-83 (B-roll), bg p84-89 (backtiming).

## 8. Speed: fast, slow, freeze, ramp

- **Constant speed:** right-click the clip > Change Clip Speed (or Command-R and use the speed
  menu). Choose Ripple Sequence to push later clips (rm p1255).
- **Smoother slow motion:** Inspector > Retime and Scaling > Retime Process **Optical Flow**,
  Motion Estimation **AI Speed Warp** (very heavy) (rm p948, eg p456).
- **Freeze frame:** playhead on the frame > **Shift-R** freezes the whole clip; for a hold
  mid-clip, use two speed points (rm p1254-1259).
- **Speed ramp:** Command-R shows Retime controls. Add speed points (Clip Speed menu > Add
  Speed Point), then drag a point's top handle (rm p1259-1260). Or choose **Speed Ramp** from
  the speed menu for a ready-made 10%-90% ramp. For smooth curves, right-click > Retime Curve
  and drag its handles (rm p1261-1262). Lessons: eg p432-460.

## 9. Move, zoom and animate (keyframes)

1. Select the clip > **Inspector > Video > Transform**: Zoom, Position, Rotation, Anchor, Pitch,
   Yaw, Flip. Drag in the viewer with the transform overlay on (rm p941-961, p1236).
2. **Keyframe:** move the playhead, click the diamond beside a parameter, move the playhead, then
   change the value. That adds a new keyframe automatically (rm p1291).
3. **Ease:** right-click the keyframe diamond > Ease In, Ease Out, or Ease In and Out (rm p1291).
   The keyframe editor (Clip > Show Keyframe Editor, or Shift-Command-C) shows the curves (eg p589).
4. **Dynamic Zoom** (Inspector) does an automatic start-to-end push-in or pan, with a
   swappable direction (rm p442).
5. Copy a move to other clips: Command-C, select the targets, **Option-V** Paste Attributes,
   then tick only the attributes to copy, such as Zoom or Position (bg p145, rm p1191).

## 10. Titles and lower thirds

1. Effects > Toolbox > **Titles** > drag **Text+** (or a Fusion Title) onto a track above the
   video.
2. In the Inspector, type the text and set font, size, tracking and shading. Text+ offers write-on
   and per-character animation; Fusion Titles have built-in animation.
3. Reuse a styled title by dragging it into the Media Pool (rm p1229).
4. To customize a Fusion Title beyond the Inspector, open it on the Fusion page (bg p548-551).
5. Lessons: bg p147-165, eg p139-148. Templates and Effects: [effects.md](effects.md).

## 11. Transitions

Select an edit (V) > **Command-T** for the standard Cross Dissolve. Drag a different one from
Effects > Video Transitions onto the edit, then set duration and alignment in the Inspector. If
the transition is shorter than expected, the clips lack handles (rm p1196-1199). Use them
sparingly; a cut is the default.

## 12. Vertical (9:16) version for Reels, Shorts and TikTok

1. Duplicate the timeline (right-click > Duplicate Timeline).
2. Right-click the copy > **Timelines > Timeline Settings** > uncheck *Use Project Settings* >
   tick **Use vertical resolution** (1080x1920), and keep Mismatched resolution on *Scale full
   frame with crop* (bg p577-580).
3. Reframe every clip: Inspector > Transform **Position X**, with keyframes for moving subjects.
   With Studio, Inspector > **Smart Reframe** > Reframe does it automatically (rm p978-979,
   eg p592).
4. Put titles inside the safe area: View > Safe Area. Deliver as in [deliver.md](deliver.md).

## 13. Subtitles and captions

- **Studio:** Timeline > **AI Tools > Create Subtitles from Audio**. Set language, caption
  preset, max characters per line, one or two lines, and the gap between subtitles. It fills a
  new subtitle track (rm p1275). AI Animated Subtitles are in rm p1281.
- **Free:** make an SRT with the repo's `speech-to-text` skill (Whisper), then **File > Import >
  Subtitle** (eg p617). In the Media Pool, right-click the subtitle clip > **Insert Selected
  Subtitles to Timeline Using Timecode**, or drag it into the empty area above the video tracks
  (rm p1271). To type them by hand: right-click a track header > Add Subtitle Track, then add
  Subtitle clips from Effects > Toolbox > Titles (rm p1272-1274).
- **Edit and style:** select a subtitle clip > Inspector > Captions. Style the whole track from
  the subtitle track header's inspector (rm p1274).
- **Export:** File > Export Subtitle (SRT or WebVTT), or on the Deliver page under Subtitle
  Settings choose *as a separate file*, *burn into video* (best for Reels) or *embedded
  captions* (rm p1287-1288, eg p620-621).
- Check them before export with the `subtitle-review` plugin skill if it's installed.

## 14. Text-based editing (Studio)

Right-click clips in the Media Pool > **Transcribe Audio** (Studio). Open the transcript, select
words and insert or append them to the timeline, or delete text to cut the matching media.
IntelliScript builds a timeline from a script document (rm p1017-1033, eg p364-388). On the free
version, the repo's `speech-to-text` + `yt-edit` skills give timecoded cut lists you can follow by hand.

## 15. Multicam (podcasts, interviews, events)

1. Select the angle clips (or a bin) > right-click > **Create New Multicam Clip Using Selected
   Clips**. Sync by **Sound**, Timecode, In point or Marker (rm p1061-1062, eg p238).
2. Edit the multicam clip into a timeline, set the source viewer to Multicam mode, play, and
   click angles to cut live. Option-Shift-[ / ] / \\ switches video and audio, video only,
   or audio only (rm p1069).
3. Right-click > Flatten Multicam Clip when finished (eg p236). Lessons: eg p220-267.

## 16. Organize complex timelines

- **Compound clip:** select clips > right-click > New Compound Clip, which nests them as one
  clip; Decompose in Place undoes it (rm p1074-1085).
- **Markers** (M) for notes and to-dos (Command-M types a note). Shift-Up/Down jumps between
  them. Colors filter them in the Edit Index. Markers can become YouTube chapters:
  see the repo's `yt-chapters` skill.
- **Track colors, clip colors, flags** organize footage (rm p1034-1059).
- **Timeline backups** (Option-Command-S) and Duplicate Timeline before risky edits.

## 17. Cut page quick wins

- **Source Tape** shows every clip in the bin as one long tape to scrub through. **Sync Bin**
  shows synced angles for multicam-style cutaways (rm p695-734).
- Edit buttons under the Media Pool: Smart Insert (at the nearest edit), Append, Ripple
  Overwrite, Close Up (auto punch-in), Place on Top, Source Overwrite (syncs a cutaway
  by timecode or audio) (rm p715-731).
- Dissolve, Cut and Smooth Cut buttons sit under the timeline (rm p777).
- **Quick Export** (top right) renders H.264 or H.265, or uploads (rm p810).
- Lessons for the Cut page live in the Reference Manual (rm p653-812); the Resolve 20 books
  teach on Edit.

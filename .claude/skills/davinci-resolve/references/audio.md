# Audio recipes (Edit and Fairlight pages)

Keys are macOS (on Windows Command becomes Ctrl and Option becomes Alt). Pages: `rm` Reference
Manual, `bg` Beginner's Guide (audio is Lesson 3 at bg p166-204 and Lesson 8 at bg p450-516),
`eg` Editor's Guide (Lesson 8 at eg p498-566), `fa` Fairlight Audio Guide. Fairlight shortcuts
are in [shortcuts.md](shortcuts.md#fairlight-page).

## Levels: the numbers to teach

- Meters show **dBFS peaks**. 0 is the ceiling: never touch it, because it clips.
- Dialogue normally peaks around **-12 dBFS**, within about -18 to -9 dBFS. Music and effects
  sit under the voice (eg p537).
- Deliver by **loudness** (LUFS), not peaks: **YouTube and most streaming is -14 LUFS with a
  -1 dBTP true-peak limit**. Broadcast (EBU R128) is -23 LUFS, which is Fairlight's default
  loudness target (eg p600-601, rm p4044).

## 1. Basic clip volume (Edit or Cut page)

- Drag the **volume line** in a clip up or down. Option-click the line to add a keyframe (bg p191).
- Inspector > **Audio > Volume** sets a numeric gain for the selected clip.
- Fades: drag the **fade handles** at the clip's top corners (bg p150). For a crossfade, use
  Shift-T or drag Effects > Audio Transitions > Cross Fade onto an edit (rm p1211).
- **Normalize:** select clips > right-click > **Normalize Audio Levels**. Mode: Sample Peak
  Level (for example -9 dBFS) or a loudness standard. Set Level: *Independent* (each clip) or
  *Relative* (keeps their balance) (bg p172-174, rm p3997).
- Mute or solo a track with the M and S buttons in the track header. Track volume is in the
  Mixer (Edit page: the Mixer button in the interface toolbar, top right).

## 2. Clean up dialogue

| Problem | Tool | Free? | Ref |
|---|---|---|---|
| Uneven levels inside one clip (loud and quiet words) | **Dialogue Leveler** (track FX in the Inspector or Mixer) | free | fa p364-367, rm p1147 |
| Background noise, hiss or air conditioning | **Noise Reduction** Fairlight FX: learn from a noise-only section, then apply | free | fa p394-442, rm p4121 |
| Very noisy location audio | **Voice Isolation** (track or clip Inspector; set the amount) | Studio | fa p419-423, rm p1146 |
| Mains hum (50/60 Hz) | **De-Hummer** | free | rm p4102 |
| Harsh "S" sounds | **De-Esser** | free | rm p4101 |
| Thin or muddy voice | **EQ**: a high-pass around 80-100 Hz, a gentle cut around 200-400 Hz for mud and a boost around 3-5 kHz for clarity | free | rm p4108, fa |
| Voice polish all at once | **Dialogue Processor** or **Vocal Channel** FX | free | rm p4104 |
| Peaks too loud | **Limiter** on the track or bus, ceiling -1 dBTP for web | free | rm p4116 |

Put clip-specific fixes on the clip, and fixes for a whole microphone on the track. Each Fairlight
FX has presets; open the FX window (the knob icon on the clip or in the Mixer slot) to adjust
it, and use its bypass to compare.

## 3. Music under voice (ducking)

- **Ducker** track FX (free): select the music track, then Inspector > Track FX > enable **Ducker**.
  Set **Source** to the dialogue track(s) and tune Duck Level, Lookahead and the attack and
  release controls (fa p579-584, rm p799, p4094).
- Manual method: keyframe the music clip's volume line. Option-click adds points; drag the
  section between two points down 10-20 dB.
- Studio extras: **Music Remixer** splits music into vocals, drums, bass and other stems
  (rm p796), and **Music Editor** makes music fit a length (rm p797).

## 4. Record a voiceover

- **Cut/Edit page Voiceover tool:** click the Voiceover icon in the viewer, choose the input,
  record. It can show a script in its built-in Prompter, from a .txt file (rm p689-691).
- **Fairlight:** add a track, patch its input (Fairlight > Patch Input/Output, or the track's
  input menu in the Mixer), arm it with the **R** button in the track header, then press Record
  in the transport (fa p289-293, fa p274-337).
- Wear headphones, record a few seconds of room silence (for noise reduction later), and aim
  for peaks around -12 dBFS.

## 5. Remove silence and pauses

- Edit or Cut page: select the clip > **Clip > Audio Operations > Ripple Delete Silence**, then
  set the Threshold (dB) and the Pre Head padding (rm p793, p1155). The manual marks the
  similar Fairlight **Remove Silence** command Studio-only (rm p3945) but doesn't mark this one,
  so check that it's there in the free version.
- Free and precise alternative: the repo's `yt-edit` skill (transcript-based cut list) or
  `ffmpeg-skill` silence detection, then cut by hand with the times it gives.

## 6. Mix and finish on Fairlight

1. **Fairlight page (Shift-7):** each track has a channel strip in the **Mixer**: EQ and
   Dynamics (double-click to open), FX slots, pan, fader. The Main bus (Bus 1) is the output.
2. **Buses / Groups:** route all dialogue to one bus and all music to another to control them
   together (fa p502-560).
3. **Loudness:** watch the Loudness meter in the Meters panel and set its **Target Loudness
   Level** in the meter's options (rm p4044, p4135). Play the whole programme and read the
   Integrated value (fa p643-650).
4. A limiter on the Main bus catches peaks.
5. Lessons: fa p28-105 (overview), p340-391 (balancing), p562-639 (mixing).

## 7. Export the right loudness

On the Deliver page > Audio tab, tick **Normalize Audio** > Normalization Mode **Optimize to
standard**, Target **YouTube** (-14 LUFS, -1 dBTP), then Save As New Preset (eg p600-602).
Details are in [deliver.md](deliver.md).

## 8. Audio sources and organization

- **Sound effects:** install the free **Fairlight Sound Library** (a Blackmagic download), then
  open the **Sound Library** panel from the interface toolbar on Edit or Fairlight and search by
  keyword (rm p817, p3850, bg p482). Drag sounds straight to the timeline.
- **Channel mapping:** a stereo mic recorded as two mono channels? Right-click the clip > **Clip
  Attributes > Audio** and remap the channels (bg p389).
- **Sync external audio:** see [editing.md](editing.md#2-import-and-organize) (Auto Sync Audio).
- Studio AI tools: Timeline > AI Tools > **Audio Assistant** makes a rough mix automatically
  (rm p802, p1154). Clip > AI Tools > **Voice Convert** and **Dialogue Matcher** are in rm
  p801-803. Speech Generator is in rm p807.

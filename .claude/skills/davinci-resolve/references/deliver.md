# Deliver page, exports and archiving

Keys are macOS (on Windows Command becomes Ctrl and Option becomes Alt). Pages: `rm` Reference
Manual (Deliver at rm p4171-4250), `bg` Beginner's Guide Lesson 10 (bg p568-624), `eg` Editor's
Guide Lesson 9 (eg p568-640).

## The five-step render (teach this one first)

1. **Deliver page (Shift-8).** Pick the timeline from the viewer's dropdown if you have several.
2. **Render Settings (top left) > preset.** Presets lock out settings they don't need. Choose
   Custom Export for full control (rm p4186).
3. **File name + Location** (Browse). The file name field accepts variables such as Timeline Name
   (bg p597).
4. Check **Resolution** and **Frame rate**; they default to the timeline's.
5. **Add to Render Queue** (bottom of Render Settings), then **Render All** in the Render Queue
   (right) (bg p597-609).

The **range** comes from the timeline under the viewer: *Entire Timeline* or *In/Out Range*.
Set In and Out with I and O there to export just a section.

## Which preset for what

| Destination | Preset / settings | Notes |
|---|---|---|
| YouTube | **YouTube** 720p, 1080p, 1440p or 2160p: MP4, H.264 High, AAC | Tick **Normalize Audio** (YouTube standard). *Upload directly to YouTube* after signing in under Preferences > Internet Accounts. *Chapters from Markers* turns markers of one color into YouTube chapters (rm p4187, bg p202) |
| Vimeo | **Vimeo** 720p, 1080p or 2160p | direct upload too (rm p4188) |
| TikTok / Reels / Shorts | **TikTok** preset on a vertical timeline (1080x1920, "Use vertical resolution") | direct TikTok upload available. For Instagram, render the same file (bg p607, rm p4188) |
| Dropbox / Dropbox Replay | Dropbox presets | (rm p4189) |
| Master / archive copy | **ProRes Master** (QuickTime ProRes 422 HQ), **H.264 Master** or **H.265 Master** | for a high-quality file to keep or re-encode later (rm p4190-4191) |
| Hand off to another editor | Final Cut Pro XML, Premiere XML, Avid AAF | renders media + a timeline file (rm p4191-4192) |
| Audio post (Pro Tools) | **Pro Tools** preset | AAF + media (rm p4192) |
| Audio only (podcast, music) | **Audio Only** | (rm p4193) |
| Still frame | Color page: right-click the viewer > Grab Still, then right-click the still > Export; or render a single frame as TIFF, PNG or JPEG via Custom | (rm p3392) |

## Settings worth explaining (Custom Export > Video tab)

- **Format** (MP4, QuickTime, MXF...) is the container. **Codec** (H.264, H.265/HEVC, ProRes,
  DNxHR) is the compression.
  - H.264: plays everywhere.
  - H.265: smaller file at the same quality, and the usual choice for HDR and 10-bit.
  - ProRes/DNxHR: very large files for editing or mastering.
- **Quality / Restrict to X Kb/s:** Automatic is fine for most web uploads. If you set a cap,
  rough YouTube-friendly values are 1080p at about 10-16 Mb/s (10,000-16,000 Kb/s) and 4K at
  about 35-45 Mb/s. These are advice, not manual values (rm p4196-4205).
- **Encoder:** if the H.264/H.265 options list a hardware encoder (Apple, NVIDIA, Intel or AMD),
  it is usually much faster than software encoding.
- **Use Proxy Media:** off by default, so renders use the original media. Leave it off for
  finals (rm p4187).
- **Render: Single clip** (one file) vs **Individual clips** (one file per timeline clip, used for
  sending shots to a colorist or VFX) (rm p4196).
- **Subtitles:** Video tab > Subtitle Settings > Export Subtitle. Choose *As a separate file*
  (SRT or WebVTT), *Burn into video*, or *As embedded captions* (rm p1287-1288, eg p620-621).
- **Audio tab:** Codec AAC for MP4. **Normalize Audio > Optimize to standard > YouTube**
  (-14 LUFS, -1 dBTP), or ITU-R BS.1770-4 for broadcast (bg p597-598, eg p600-601).

## Save your own preset

Render Settings > **Options (…) > Save As New Preset**, name it, optionally tick **Add to
Quick Export**, Save (bg p602-603). Presets are per user and appear at the top of the
Render Settings and in Quick Export. Use Import/Export Custom Presets to move them between
computers (rm p4193-4194).

## Quick Export (no Deliver page)

**File > Quick Export** or the Quick Export button on the Cut page: H.264, H.265, ProRes, your
saved presets, or direct upload. It renders immediately without a queue (rm p811, p4177,
bg p202).

## Render queue tips

- Queue several timelines (YouTube, TikTok, master) and run them in one go. Options (…) > **Show
  Job Details**, then the pencil icon edits a job and **Update Job** saves it (bg p608).
- Resolve 21 can render in the background while you keep working (nf).
- Render speed: render cache, Optimized Media and hardware encoding help. Fusion effects and
  noise reduction slow renders most (rm p202-211).

## Checking the render

- Play the file in a separate player. Check the start, the end, a few cuts, audio sync,
  subtitles, and loudness. To measure loudness and peaks precisely, the repo's `ffmpeg-skill`
  can analyze the file.
- For YouTube chapters, the repo's `yt-chapters` skill writes and validates them from a
  transcript.

## Saving, moving and archiving projects

- **Export the project file:** File > **Export Project**, or right-click the project in the Project
  Manager > Export Project (`.drp`, small, no media; there's also a version with stills and LUTs).
  Use it to back up or move a project to another computer, then relink the media there (rm p79).
- **Archive with media:** Project Manager > right-click the project > **Archive** writes a `.dra`
  folder holding the project and all of its media. Restore it with right-click > Restore
  (rm p95-96).
- **Media Management** (File > Media Management): copy or transcode the used media for the entire
  project, chosen timelines or clips. You can drop unused frames and keep handles. Good for
  archiving or handing a job to someone (bg p613-614).
- **Live Save** and **Project Backups** are in Preferences > User > Project Save and Load (see
  [interface.md](interface.md)).

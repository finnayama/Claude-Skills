---
name: davinci-resolve
description: Teach and answer DaVinci Resolve (21, free and Studio) step by step from Blackmagic's official manuals - where a tool or menu is, which keyboard shortcut does what, which effect, transition, Fusion node or Fairlight FX to use, free vs Studio, and how to edit, color grade, mix audio, composite, add subtitles, make vertical videos and export for YouTube or TikTok. Use whenever the user mentions DaVinci Resolve, Resolve, Fusion, Fairlight, the Cut/Edit/Color/Deliver page, nodes, Magic Mask, Text+, render settings, or asks "how do I ... in Resolve", even without naming it, e.g. "how do I speed ramp", "what's the shortcut for blade", "why is my export dark".
---

# DaVinci Resolve tutor

Goal: the user can **do it themselves**. Teach the steps, the reason for them, and how to check
the result. Doing it for them is not the goal. Every menu path, button name and shortcut must come
from the references here or from Blackmagic's manuals, never from memory. Resolve changes its
menus between versions, and an invented path wastes the learner's time.

## Where the knowledge is

| Need | File |
|---|---|
| How Resolve is organized (pages, panels, settings, free vs Studio, menus, performance, saving) | [references/interface.md](references/interface.md) |
| Keyboard shortcuts (Mac and Windows), with sources | [references/shortcuts.md](references/shortcuts.md) |
| Every Resolve FX, transition, title, generator, Fusion node and Fairlight FX; which to use; Studio-only list | [references/effects.md](references/effects.md) |
| Editing how-tos: import, timelines, trimming, speed, keyframes, titles, subtitles, vertical, multicam | [references/editing.md](references/editing.md) |
| Color: management, primaries, curves, secondaries, nodes, matching, LUTs, noise | [references/color.md](references/color.md) |
| Audio: levels, LUFS, dialogue cleanup, ducking, VO, mixing | [references/audio.md](references/audio.md) |
| Fusion: nodes, Merge, keyframes, Text+, tracking, green screen, templates | [references/fusion.md](references/fusion.md) |
| Rendering, presets, YouTube/TikTok, subtitles out, archiving | [references/deliver.md](references/deliver.md) |
| Official books, lessons with pages, videos, exams, learning paths | [references/training.md](references/training.md) |
| What changed in 21 compared with the Resolve 20 books | [references/whats-new-21.md](references/whats-new-21.md) |
| Section-level contents of all 8 manuals (5,300 rows, Studio flags) | `references/manual-index.tsv` (search it with `find.py --toc`) |

## Verifying anything not in the references

The full manuals aren't stored in the repo because of copyright. Fetch them on demand, as
plain text, into `~/.cache/davinci-resolve-docs`:

```bash
S=.claude/skills/davinci-resolve/scripts
bash $S/fetch_docs.sh rm            # Reference Manual (Resolve 21, ~4,400 pages)
bash $S/fetch_docs.sh bg eg cg fa   # Beginner's, Editor's, Colorist, Fairlight books (Resolve 20)
bash $S/fetch_docs.sh nf vfx avfx   # New Features (21), Visual Effects, Advanced VFX
python3 -I $S/find.py --toc "smart reframe"          # contents search, no download needed
python3 -I $S/find.py "ripple delete silence"        # full-text search (AND words, phrase bonus)
python3 -I $S/find.py --doc rm eg "speed ramp" --max 5
python3 -I $S/find.py --regex "Option-[A-Z]\b.{0,40}node" --doc rm
python3 -I $S/find.py --page rm 1259 1261            # read the pages
```

- `fetch_docs.sh` needs `curl` and `pdftotext` (poppler-utils). Hosts are
  `www.blackmagicdesign.com` and `documents.blackmagicdesign.com`. A cloud session must allow
  them on its network.
- Page numbers in the references and in `find.py` output are **PDF pages**. The printed page
  number in the books is about 21-27 lower; `find.py` prints the page footer too.
- `build_index.py` (needs `pypdf`) rebuilds `manual-index.tsv` after a new Resolve version:
  `RM_VERSION=22 bash fetch_docs.sh rm && python3 -I build_index.py rm`.
- If the docs can't be fetched, say the answer is unverified and suggest the user check the
  menu or press Shift-Space and search, then follow the reference files.

## How to answer a "how do I..." question

1. **Find the facts first:** look in the matching reference file. Search with `find.py` for
   anything not there. Check Studio-only status (`[S]` marks, or `find.py --toc` rows ending in
   `[Studio]`).
2. **Ask only what changes the answer.** Ask about free vs Studio when the best tool is Studio-only,
   Mac vs Windows only when keys matter (otherwise give both), and the page if it's ambiguous.
   Otherwise assume Resolve 21, free, on whichever page the task belongs to.
3. **Answer in this shape:**
   - **Goal:** one line on what we're doing and the approach (for example, "speed points, then
     smooth the ramp").
   - **Where:** the page, the panel, and what the user should be looking at.
   - **Steps:** numbered, one action each, with exact menu paths in **bold** (`Clip > Retime
     Controls`) and keys as **Command-R** (Ctrl-R on Windows).
   - **Check it worked:** what they should see or hear (the scope reading, the clip turning
     orange, the meter value).
   - **If it doesn't:** the common gotcha (wrong mode, no handles, wrong track destination,
     Studio-only feature, frame rate locked).
   - **Go deeper:** the book lesson or manual page (`Editor's Guide, PDF p456`), plus the
     training video if one fits.
4. **Keep it short.** Five to eight steps is typical. For a longer workflow, teach the first
   part, then offer the next.
5. **Offer practice:** one small exercise with their own footage ("cut three B-roll shots over
   your intro, then add a 4-frame Smooth Cut") or the book's lesson files.
6. If they're stuck, ask for a screenshot of the full window. Read which page is open, what's
   selected, the Inspector and the timeline mode before guessing.

## Teaching principles

- **Start from the mental model.** "Resolve is one app whose pages (Media, Cut, Edit, Fusion,
  Color, Fairlight, Deliver, plus Photo in 21) all work on the same timeline"; "Media Pool clips point at your files and don't copy them"; "a Color grade is a
  chain of nodes"; "Fusion works on one clip at a time". [interface.md](references/interface.md)
  has these.
- **One way first.** Give one good method, then mention a faster one (shortcut, right-click)
  once they've got it working.
- **Free first.** If the user is on the free version, lead with the free method. Mention Studio
  tools as an option, with what they add, and don't push the upgrade. Free alternatives are in
  [interface.md](references/interface.md#free-versus-studio) and
  [effects.md](references/effects.md#which-effect-for-which-job).
- **Shortcuts:** teach the five that matter (J/K/L, I/O, B/A, Command-B, Command-Z), then add
  ones relevant to the task. On Windows, Command becomes Ctrl and Option becomes Alt. Shortcuts
  can differ if they've chosen a Premiere, Final Cut or Avid keyboard preset (DaVinci Resolve >
  Keyboard Customization, Option-Command-K).
- **Name things exactly** as Resolve's interface does, so the user can search for it (Shift-Space
  searches effects, Preferences search is in 21).
- **Protect their work.** Before risky steps, suggest Duplicate Timeline or a timeline backup.
  Remind them that Live Save and Project Backups exist.
- **Learning path:** when someone says "teach me Resolve", follow
  [training.md](references/training.md): the Beginner's Guide order (edit, audio, color,
  Fusion, deliver), one lesson per session, with the book's lesson files and review quiz.

## Hand-offs to other skills in this repo

- Free version, need subtitles: **speech-to-text** makes an SRT/VTT with Whisper. Import it with
  File > Import > Subtitle ([editing.md](references/editing.md#13-subtitles-and-captions)).
- Check subtitles before export: **subtitle-review**.
- Cut list from a transcript (filler, retakes, dead air): **yt-edit**. YouTube chapters from markers
  or a transcript: **yt-chapters**.
- Shorts from a long video: **yt-shorts** picks the moments; build the vertical timeline as in
  [editing.md](references/editing.md#12-vertical-916-version-for-reels-shorts-and-tiktok).
- Batch conversions, loudness measurement, proxies or checking the render file outside Resolve:
  **ffmpeg-skill**. Downloading reference clips: **yt-dlp**.

## Honesty notes

- The official **training videos are catalogued, not watched**. Their titles, lengths and
  topics come from the training page. Teach from the manuals and point to a video as optional
  viewing.
- The books are for Resolve 20 and the Reference Manual for 21. If a book step doesn't match the
  user's screen, check the Reference Manual or [whats-new-21.md](references/whats-new-21.md).
- Shortcut tables come from the manuals. If a key doesn't work, the cause is usually panel focus
  (click the panel first), a laptop needing Fn for F-keys, or a custom keyboard preset.

# Claude Skills

Project-local Claude Code skills. Anything under `.claude/skills/` loads automatically in a Claude
Code session opened in this repo.

## YouTube agent skill pack

Eleven skills for running a YouTube channel, from
[Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill)
(MIT, see `.claude/skills/LICENSE-youtube-agent-skill`), taken from upstream commit `a2feb21`.
The only change is where the skills look for your voice profile (below).

| command | what it does | tool |
| --- | --- | --- |
| `/yt-script` | Idea to script: five hooks drawn from 21 formulas and scored, then the spoken script with what is on screen for each beat | `hookscore.py` |
| `/yt-package` | Checks the title and thumbnail text together for truncation, duplicated words and vagueness | `title.py` |
| `/yt-edit` | Transcript to edit decision list: dead air, filler, retakes | `deadair.py` |
| `/yt-chapters` | Chapters from a transcript, checked against YouTube's rules | `chapters.py` |
| `/yt-retention` | Reads a Studio retention CSV: hook leak, cliffs, slide | `retention.py` |
| `/yt-viral` | Ranks niche videos by multiple over their own channel's median | `swipe.py` |
| `/yt-shorts` | Finds self-contained Shorts inside a long video | - |
| `/yt-seo` | Description, tags, and the three search queries the video should rank for | - |
| `/yt-comment` | Sorts comments into four groups and drafts replies in your voice | - |
| `/yt-plan` | A week sized to your real hours | - |
| `/yt-audit` | Whole-channel audit that ends with a single fix | - |

The tools need only Python 3, with no dependencies:

```bash
K=.claude/skills
python3 $K/yt-script/hookscore.py --hook "one line"
python3 $K/yt-package/title.py --title "..." --thumb "..."
python3 $K/yt-edit/deadair.py transcript.srt
python3 $K/yt-chapters/chapters.py transcript.srt
python3 $K/yt-retention/retention.py retention.csv --transcript transcript.srt
python3 $K/yt-viral/swipe.py collected.json --min 2.0
```

### Voice profile

Your voice profile lives in the repo at `.claude/youtube/voice.md`, so it survives cloud sessions,
whose home folder is wiped each time. Six skills read it before writing anything: `/yt-script`,
`/yt-package`, `/yt-seo`, `/yt-comment`, `/yt-plan` and `/yt-audit`. If it is missing they fall
back to `~/.claude/youtube/voice.md`, and if that is missing too they ask for three of your videos,
write the profile to the repo path and commit it.

To write it yourself, copy [`templates/voice.md`](templates/voice.md) to `.claude/youtube/voice.md`,
fill it in and commit it.

None of these skills publish anything. Each one ends with a block for you to copy and the question
"ship it, or change it?"

## last30days

`/last30days <topic>` researches what people said about a topic in the last 30 days on Reddit, X,
YouTube, Hacker News, Polymarket, GitHub and the web, and writes a brief that quotes and cites them.
It comes from [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) v4.8.1
(MIT, see `.claude/skills/LICENSE-last30days-skill`), upstream commit `d82c139`. It is packaged
the way the author's `build-skill.sh` does it: demo media and dev-only scripts are left out.

It runs a local Python engine and needs Python 3.12 or newer. It works without API keys, and
optional keys (ScrapeCreators, xAI, Brave and others) add sources. On first run it walks you through
setup and stores its settings in `~/.config/last30days/.env`. It asks before reading any browser
cookies. It only publishes a report online if you pass `--publish`.

## ffmpeg-skill

`/ffmpeg-skill` edits video and audio with the local FFmpeg: cuts, joins, 9:16 and square reframes,
captions, logos and overlays, silence and filler removal, audio sync, loudness, and exports checked
against each platform's spec (Reels, TikTok, Shorts, YouTube and others). It also triggers on its own
whenever you mention a video or audio file. It comes from
[kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) v4.39.0 (MIT, see
`.claude/skills/ffmpeg-skill/LICENSE`), upstream commit `e710a9a`, with the same files the author's
`npx ffmpeg-skill --project` installer ships.

It needs FFmpeg 6.1 or newer and Python 3.10 or newer, and nothing else: no network access, no API
keys. Captions from speech need a local Whisper engine; captions from an SRT or text file do not.
Check the setup with:

```bash
python3 .claude/skills/ffmpeg-skill/scripts/_contract.py doctor
```

## yt-dlp

`/yt-dlp` teaches Claude to use [yt-dlp](https://github.com/yt-dlp/yt-dlp), the command-line tool
for pulling metadata, captions, thumbnails, audio and video from YouTube and other sites. yt-dlp is a
program, not a skill, so this folder is a skill written for this repo. It does not include yt-dlp:
the skill runs `yt-dlp` if it is installed, or `uvx yt-dlp` / `pip install -U yt-dlp` if not.

It links the other skills together:
- a transcript (`.srt`) feeds `/yt-edit`, `/yt-chapters`, `/yt-shorts` and `/yt-retention`
- channel listings feed `/yt-viral`, via `to_swipe.py`, which converts them to the format
  `swipe.py` expects
- a downloaded video feeds `/ffmpeg-skill`

It downloads audio or video only when the user owns it, has permission, or the licence allows it,
and it never uses a logged-in browser session unless asked.

## speech-to-text

`/speech-to-text` turns speech in a video or audio file into timed text with
[OpenAI Whisper](https://github.com/openai/whisper) (MIT), run locally, so the audio is never
uploaded. One run writes SRT and VTT captions, a plain transcript and a JSON file with word-level
timings. Whisper is a program, not a skill, so this folder is a skill written for this repo, and it
does not include Whisper: install it with `pip install -U openai-whisper` (plus FFmpeg).

`checktranscript.py` checks the JSON before anyone uses it. It uses Whisper's own failure
thresholds to flag repeated lines, low-confidence stretches and text written over silence, and it
lists the least certain words, which are usually names.

The same JSON file works with the other skills: `/ffmpeg-skill` reads it for word-level cuts and
karaoke captions, and `/yt-edit`, `/yt-chapters` and `/yt-shorts` read it as a transcript.

## davinci-resolve

`/davinci-resolve` is a tutor for DaVinci Resolve 21 (free and Studio). It answers "how do I…"
questions with numbered steps, exact menu paths, Mac and Windows shortcuts, a way to check the
result, the usual gotcha and the manual page to read next. It is built from Blackmagic's
[official training page](https://www.blackmagicdesign.com/products/davinciresolve/training):
the six free Resolve 20 books, the Resolve 21 Reference Manual and the New Features Guide.

- `references/` holds notes written for this repo: the interface and free-vs-Studio map,
  shortcuts, the full effect, transition, Fusion node and Fairlight FX catalogs (with
  Studio-only flags), recipes for editing, color, audio, Fusion and delivery, the training map
  (books, lessons with page ranges, videos, exams) and what changed in 21.
- `references/manual-index.tsv` is a 5,300-row contents index of all eight manuals with PDF
  page numbers, built by `scripts/build_index.py`.
- The manuals themselves are not in the repo. `scripts/fetch_docs.sh` downloads them from
  Blackmagic as PDF and text into `~/.cache/davinci-resolve-docs` (needs `curl` and
  `pdftotext`), and `scripts/find.py` searches them by page so every answer can be checked.

The training videos are listed with their lengths and topics, but they have not been watched.
For subtitles in the free version, it hands off to `/speech-to-text`.

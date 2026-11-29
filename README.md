# Claude Skills

Project-local Claude Code skills. Anything under `.claude/skills/` loads automatically in a Claude
Code session opened in this repo.

## YouTube agent skill pack

Eleven skills for running a YouTube channel, from
[Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill)
(MIT, see `.claude/skills/LICENSE-youtube-agent-skill`). The files are unchanged from upstream
commit `a2feb21`.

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

Every skill first reads `~/.claude/youtube/voice.md`. Fill in [`templates/voice.md`](templates/voice.md)
and copy it there, or give Claude three of your videos and ask it to write the file for you.

None of these skills publish anything. Each one ends with a block for you to copy and the question
"ship it, or change it?"

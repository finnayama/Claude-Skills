#!/usr/bin/env python3
"""checktranscript.py - check a Whisper transcript before anyone captions, cuts or publishes from it.

    python3 checktranscript.py NAME.json             # Whisper's --output_format json (or all)
    python3 checktranscript.py NAME.json --json      # machine-readable
    python3 checktranscript.py NAME.json --words 15  # list more uncertain words

Flags, per segment, the failures Whisper itself measures, at Whisper's own default thresholds:
  REPEAT       the same text as the segment before it - Whisper's best-known failure is looping
  COMPRESSED   compression_ratio > 2.4: repetitive text inside one segment
  LOW-CONF     avg_logprob < -1.0: the model was unsure of the whole segment
  SILENCE?     no_speech_prob > 0.6 while text was written: possibly invented over silence
Then lists the least certain words (needs --word_timestamps True), which are usually names and
jargon, and gives duration, word count and speaking rate. Python 3 standard library only.
"""
import json
import re
import sys

COMPRESSION_MAX, LOGPROB_MIN, NO_SPEECH_MAX = 2.4, -1.0, 0.6


def clock(t):
    t = float(t or 0)
    h, rem = divmod(int(t), 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def norm(text):
    return re.sub(r"[^\w ]+", "", (text or "").lower()).strip()


def check(doc, word_limit=10):
    segs = [s for s in doc.get("segments") or [] if isinstance(s, dict)]
    flags, words, prev = [], [], None
    for s in segs:
        text = (s.get("text") or "").strip()
        why = []
        if prev is not None and text and norm(text) == norm(prev):
            why.append("REPEAT")
        if (s.get("compression_ratio") or 0) > COMPRESSION_MAX:
            why.append("COMPRESSED")
        if s.get("avg_logprob") is not None and s["avg_logprob"] < LOGPROB_MIN:
            why.append("LOW-CONF")
        if (s.get("no_speech_prob") or 0) > NO_SPEECH_MAX and text:
            why.append("SILENCE?")
        if why:
            flags.append({"start": s.get("start"), "end": s.get("end"), "flags": why, "text": text[:90]})
        prev = text
        for w in s.get("words") or []:
            if isinstance(w, dict) and w.get("probability") is not None:
                words.append(w)
    duration = max((float(s.get("end") or 0) for s in segs), default=0.0)
    n_words = sum(len((s.get("text") or "").split()) for s in segs)
    unsure = sorted(words, key=lambda w: w["probability"])[:word_limit]
    return {
        "language": doc.get("language"),
        "segments": len(segs),
        "duration_s": round(duration, 2),
        "words": n_words,
        "wpm": round(n_words / (duration / 60), 1) if duration else None,
        "word_timings": bool(words),
        "flagged": flags,
        "uncertain_words": [{"word": w.get("word", "").strip(), "start": w.get("start"),
                             "probability": round(w["probability"], 2)} for w in unsure],
    }


def main(argv):
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    limit = 10
    if "--words" in argv:
        i = argv.index("--words")
        limit = int(argv[i + 1])
        del argv[i:i + 2]
    if not argv:
        print(__doc__)
        return 1
    with open(argv[0], encoding="utf-8") as fh:
        doc = json.load(fh)
    if not isinstance(doc, dict) or "segments" not in doc:
        print("not a Whisper JSON transcript: there is no 'segments' list", file=sys.stderr)
        return 1
    r = check(doc, limit)
    if as_json:
        print(json.dumps(r, indent=1, ensure_ascii=False))
        return 2 if r["flagged"] else 0
    print(f"\n  {argv[0]}   language {r['language'] or '?'}   {clock(r['duration_s'])} long, "
          f"{r['segments']} segments, {r['words']} words" + (f", {r['wpm']} wpm" if r["wpm"] else ""))
    if r["flagged"]:
        print(f"\n  {len(r['flagged'])} segment(s) to check against the audio:")
        for f in r["flagged"]:
            print(f"    {clock(f['start']):>7}-{clock(f['end']):<7} {','.join(f['flags']):<20} \"{f['text']}\"")
    else:
        print("\n  no segment trips Whisper's repeat, compression, confidence or silence thresholds")
    if r["word_timings"]:
        print("\n  least certain words (often names and jargon - check the spelling):")
        for w in r["uncertain_words"]:
            print(f"    {clock(w['start']):>7}  {w['probability']:.2f}  {w['word']}")
    else:
        print("\n  no word timings: re-run Whisper with --word_timestamps True for word-level cuts and karaoke")
    print()
    return 2 if r["flagged"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

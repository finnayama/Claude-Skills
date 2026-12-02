#!/usr/bin/env python3
"""to_swipe.py - turn yt-dlp JSON into the input /yt-viral's swipe.py expects.

    yt-dlp --flat-playlist -J --playlist-items 1-30 "https://www.youtube.com/@HANDLE/videos" > HANDLE.json
    python3 to_swipe.py HANDLE.json OTHER.json > collected.json
    python3 ../yt-viral/swipe.py collected.json --min 2.0

Accepts a channel or playlist listing (`--flat-playlist -J`) or a single video (`-J`). Writes a
JSON list of {"channel", "title", "views", "url", "duration"} to stdout. Videos without a view
count (upcoming, live, members-only) are skipped and counted on stderr, because a missing count
would read as zero and drag the channel's median down. Python 3 standard library only.
"""
import json
import sys


def channel_name(doc):
    for key in ("channel", "uploader", "playlist_uploader"):
        if doc.get(key):
            return doc[key]
    title = doc.get("title") or "?"
    # A channel tab listing is titled "Name - Videos"; keep the name.
    return title.rsplit(" - ", 1)[0] if " - " in title else title


def video_url(entry):
    url = entry.get("webpage_url") or entry.get("url") or ""
    if url.startswith("http"):
        return url
    return f"https://www.youtube.com/watch?v={entry['id']}" if entry.get("id") else url


def rows(doc):
    entries = doc.get("entries")
    if entries is None:  # a single video
        entries, parent = [doc], {}
    else:
        parent = doc
    for e in entries:
        if not isinstance(e, dict):
            continue
        if e.get("_type") == "playlist" and e.get("entries") is not None:
            yield from rows(e)  # a channel listing that nests its tabs
            continue
        yield {
            "channel": e.get("channel") or e.get("uploader") or channel_name(parent or e),
            "title": e.get("title") or "",
            "views": e.get("view_count"),
            "url": video_url(e),
            "duration": e.get("duration"),
        }


def main(paths):
    if not paths:
        print(__doc__)
        return 1
    out, skipped = [], 0
    for path in paths:
        with open(path, encoding="utf-8") as fh:
            doc = json.load(fh)
        for r in rows(doc):
            if r["views"] is None:
                skipped += 1
                continue
            out.append(r)
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
    sys.stdout.write("\n")
    channels = len({r["channel"] for r in out})
    print(f"{len(out)} videos across {channels} channel(s)"
          + (f"; skipped {skipped} with no view count" if skipped else ""), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

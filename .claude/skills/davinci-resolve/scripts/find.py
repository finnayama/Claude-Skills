#!/usr/bin/env python3
"""Search Blackmagic's DaVinci Resolve manuals and training books by page.

    find.py "ripple delete"                  pages where all words appear, best first
    find.py "smart reframe" --doc rm eg      only some documents
    find.py --regex "Shift-F1[0-2]"          a regular expression instead of words
    find.py --page rm 912 913                print PDF pages 912 to 913
    find.py --toc "fairlight fx"             search the bundled manual index (no download)
    find.py --toc rm "fairlight fx"          ... in one document
    find.py "multicam" --toc --doc bg eg     ... in several (query before --doc)

Page numbers are PDF pages (what a PDF viewer's page box shows). The page
numbers printed in the books (shown in each result's footer) are about 21-27
lower; the Reference Manual's match.
Run scripts/fetch_docs.sh first; it fills the cache this reads.
Standard library only.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(HERE, "..", "references", "manual-index.tsv")
DOCS = os.environ.get("DAVINCI_DOCS", os.path.expanduser("~/.cache/davinci-resolve-docs"))
NAMES = {
    "rm": "Reference Manual", "nf": "New Features Guide", "bg": "Beginner's Guide",
    "eg": "Editor's Guide", "cg": "Colorist Guide", "fa": "Fairlight Audio Guide",
    "vfx": "Visual Effects Guide", "avfx": "Advanced Visual Effects",
}
ORDER = ["bg", "eg", "cg", "fa", "vfx", "avfx", "nf", "rm"]


def load(doc):
    path = os.path.join(DOCS, doc + ".txt")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read().split("\f")


def tidy(text):
    text = re.sub(r"[ \t]{3,}", "  ", text)
    return re.sub(r"\n\s*\n+", "\n", text).strip()


def footer(page):
    lines = [l.strip() for l in page.strip().split("\n") if l.strip()]
    return re.sub(r"\s{2,}", " ", lines[-1])[:90] if lines else ""


def search(args):
    docs = args.doc or ORDER
    phrase = None
    if args.regex:
        pats = [re.compile(args.query, re.I)]
    else:
        words = [w for w in re.split(r"\s+", args.query.strip()) if w]
        pats = [re.compile(r"\b" + re.escape(w), re.I) for w in words]
        if len(words) > 1:
            phrase = re.compile(r"\b" + r"\s+".join(map(re.escape, words)), re.I)
    hits, missing = [], []
    for d in docs:
        pages = load(d)
        if pages is None:
            missing.append(d)
            continue
        for n, page in enumerate(pages, 1):
            flat = re.sub(r"\s+", " ", page)
            counts = [len(p.findall(flat)) for p in pats]
            if all(counts):
                bonus = 3 if pats[0].search(" ".join(page.strip().split("\n")[:3])) else 0
                if phrase:
                    bonus += 10 * len(phrase.findall(flat))
                hits.append((sum(counts) + bonus, d, n, page))
    if missing:
        print(f"not cached: {' '.join(missing)} - run scripts/fetch_docs.sh {' '.join(missing)}", file=sys.stderr)
    if not hits:
        print("no pages match")
        return 1
    hits.sort(key=lambda h: (-h[0], ORDER.index(h[1]) if h[1] in ORDER else 99, h[2]))
    for score, d, n, page in hits[: args.max]:
        print(f"\n== {d} p{n}  ({NAMES.get(d, d)})  {footer(page)}")
        shown = 0
        lines = page.split("\n")
        if phrase:
            lines.sort(key=lambda l: not phrase.search(l))
        for line in lines:
            if any(p.search(line) for p in pats):
                print("   " + re.sub(r"\s{2,}", "  ", line.strip())[:160])
                shown += 1
                if shown >= args.lines:
                    break
    print(f"\n{len(hits)} matching pages; showing {min(len(hits), args.max)}")
    return 0


def show_pages(doc, first, last):
    pages = load(doc)
    if pages is None:
        print(f"{doc} not cached - run scripts/fetch_docs.sh {doc}", file=sys.stderr)
        return 1
    for n in range(first, min(last, len(pages)) + 1):
        print(f"\n----- {doc} p{n} -----\n{tidy(pages[n - 1])}")
    return 0


def toc(docs, query):
    if not os.path.exists(INDEX):
        print("references/manual-index.tsv is missing", file=sys.stderr)
        return 1
    words = [w.lower() for w in query.split()]
    with open(INDEX, encoding="utf-8") as fh:
        rows = [l.rstrip("\n").split("\t") for l in fh if not l.startswith("#")]
    shown = 0
    for row in rows:
        if len(row) < 6:
            continue
        rdoc, part, chapter, entry, page, studio = row[:6]
        if docs and rdoc not in docs:
            continue
        hay = " ".join((part, chapter, entry)).lower()
        if all(w in hay for w in words):
            tag = " [Studio]" if studio == "S" else ""
            path = " > ".join(x.strip() for x in (part, chapter, entry) if x.strip())
            print(f"{rdoc} p{page:>5}  {path}{tag}")
            shown += 1
    if not shown:
        print("no index entries match")
    return 0 if shown else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--doc", nargs="+", choices=list(NAMES), help="limit to these documents")
    ap.add_argument("--regex", action="store_true", help="treat the query as one regular expression")
    ap.add_argument("--max", type=int, default=8, help="pages to show (default 8)")
    ap.add_argument("--lines", type=int, default=4, help="matching lines per page (default 4)")
    ap.add_argument("--page", nargs="+", metavar=("DOC", "N"), help="print pages: DOC FIRST [LAST]")
    ap.add_argument("--toc", nargs="?", const="", metavar="DOC", help="search the bundled index (optionally one DOC)")
    args = ap.parse_args()
    if args.page:
        if len(args.page) < 2:
            ap.error("--page needs DOC FIRST [LAST]")
        first = int(args.page[1])
        last = int(args.page[2]) if len(args.page) > 2 else first
        return show_pages(args.page[0], first, last)
    if args.toc is not None:
        doc, query = args.toc, args.query
        if doc and doc not in NAMES:  # --toc "words" with no DOC
            doc, query = "", " ".join(filter(None, (doc, query)))
        if not query:
            ap.error("--toc needs search words")
        return toc(set(args.doc or []) | ({doc} if doc else set()), query)
    if not args.query:
        ap.error("give a query, --page or --toc")
    return search(args)


if __name__ == "__main__":
    sys.exit(main())

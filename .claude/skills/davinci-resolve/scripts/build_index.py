#!/usr/bin/env python3
"""Rebuild references/manual-index.tsv from the cached PDFs (needs pypdf).

    build_index.py            all cached documents
    build_index.py rm bg      only some

Training books: every bookmark (lesson > section) with its PDF page.
Reference Manual: every chapter's own Contents list, which names each effect,
node and topic with its page, flagged [Studio] where the manual says
"Studio Version Only". Run it again when Blackmagic publishes a new version.
"""
import os
import re
import sys

try:
    import pypdf
except ImportError:
    sys.exit("pypdf is needed: pip install pypdf")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "references", "manual-index.tsv")
DOCS = os.environ.get("DAVINCI_DOCS", os.path.expanduser("~/.cache/davinci-resolve-docs"))
ALL = ["rm", "nf", "bg", "eg", "cg", "fa", "vfx", "avfx"]
STUDIO = re.compile(r"\s*\((?:DaVinci Resolve )?Studio(?: Version)? Only\)", re.I)


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def outline_rows(doc, reader):
    rows = []

    def walk(items, parent):
        last = parent
        for it in items:
            if isinstance(it, list):
                walk(it, last)
                continue
            try:
                page = reader.get_destination_page_number(it) + 1
            except Exception:
                continue
            title = clean(it.title)
            studio = "S" if STUDIO.search(title) else ""
            title = clean(STUDIO.sub("", title))
            if parent is None:
                rows.append((doc, title, "", "", page, studio))
            else:
                rows.append((doc, parent, title, "", page, studio))
            last = title if parent is None else parent

    walk(reader.outline, None)
    return rows


def leader(t):
    return "\ufffd" in t or re.fullmatch(r"[.\u2026 ]{4,}", t) is not None


def chapter_contents(reader, start):
    """Entries of the Contents list that opens a Reference Manual chapter."""
    entries = []
    for k in range(10):
        n = start + k
        if n > len(reader.pages):
            break
        chunks = []

        def visit(text, cm, tm, font, size):
            t = text.strip()
            if t:
                name = str(font.get("/BaseFont")) if font else ""
                chunks.append((round(tm[5]), tm[4], len(chunks), name, t, tm[0]))

        reader.pages[n - 1].extract_text(visitor_text=visit)
        if k > 0 and not any(leader(c[4]) for c in chunks):
            break
        rows = {}
        for c in chunks:
            if abs(c[5] - 9) <= 0.2:
                rows.setdefault(c[0], []).append(c)
        # Two-column contents pages: names that start right of x=250 begin the second column.
        right = [c[1] for c in chunks if abs(c[5] - 9) <= 0.2 and c[1] > 250
                 and not leader(c[4]) and not re.fullmatch(r"\d{1,4}", c[4])]
        split = min(right) - 5 if right else 10_000
        pending = {0: [], 1: []}  # a name whose page number is on the next line
        for y in sorted(rows, reverse=True):
            for col in (0, 1):
                cur = pending[col]
                pending[col] = []
                for _y, x, _i, font, text, _s in sorted(rows[y], key=lambda c: (c[1], c[2])):
                    if (x >= split) != bool(col) or leader(text):
                        continue
                    if re.fullmatch(r"\d{1,4}", text) and cur:
                        name = clean(" ".join(t for _f, t in cur))
                        top = any("Semibold" in f or "Bold" in f for f, _t in cur)
                        studio = "S" if STUDIO.search(name) else ""
                        name = clean(STUDIO.sub("", name))
                        name = re.sub(r"^(?:\d{1,4} )+", "", name)
                        if name and not name.isdigit() and " | Chapter " not in name:
                            entries.append((name, int(text), studio, top))
                        cur = []
                    else:
                        cur.append((font, text))
                if cur and len(cur) < 6:
                    pending[col] = cur
    return entries


def manual_rows(doc, reader):
    rows = []

    def walk(items, part):
        for i, it in enumerate(items):
            if isinstance(it, list):
                continue
            nxt = items[i + 1] if i + 1 < len(items) else None
            page = reader.get_destination_page_number(it) + 1
            title = clean(it.title)
            if isinstance(nxt, list):
                walk(nxt, title)
            elif part:
                rows.append((doc, part, title, "", page, ""))
                for name, p, studio, top in chapter_contents(reader, page):
                    rows.append((doc, part, title, name if top else "  " + name, p, studio))

    walk(reader.outline, None)
    return rows


def main():
    docs = sys.argv[1:] or ALL
    keep = []
    if os.path.exists(OUT) and sys.argv[1:]:
        with open(OUT, encoding="utf-8") as fh:
            keep = [l for l in fh if not l.startswith("#") and l.split("\t")[0] not in docs]
    out = []
    for d in docs:
        pdf = os.path.join(DOCS, d + ".pdf")
        if not os.path.exists(pdf):
            print(f"skip {d}: not cached (run fetch_docs.sh {d})", file=sys.stderr)
            continue
        reader = pypdf.PdfReader(pdf)
        rows = manual_rows(d, reader) if d == "rm" else outline_rows(d, reader)
        out += ["\t".join(map(str, r)) + "\n" for r in rows]
        print(f"{d}: {len(rows)} entries", file=sys.stderr)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# doc\tpart\tchapter\tentry\tpdf_page\tstudio  (built by scripts/build_index.py from Blackmagic's PDFs; S = Studio only)\n")
        fh.writelines(keep + out)


if __name__ == "__main__":
    main()

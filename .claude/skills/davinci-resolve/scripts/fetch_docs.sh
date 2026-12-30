#!/usr/bin/env bash
# Download Blackmagic Design's official DaVinci Resolve PDFs and turn them into
# searchable text (one form feed per page) for find.py.
#
# usage: fetch_docs.sh [doc ...]      doc = rm nf bg eg cg fa vfx avfx | all (default: all)
# env:   DAVINCI_DOCS   cache folder  (default: ~/.cache/davinci-resolve-docs)
#        RM_VERSION     Reference Manual / New Features version (default: 21)
#        BOOK_VERSION   training book version (default: 20)
#
# The PDFs stay outside the repo: they are Blackmagic's copyright, and the
# Reference Manual alone is about 190 MB. Needs curl and pdftotext (poppler).
set -euo pipefail

DOCS="${DAVINCI_DOCS:-$HOME/.cache/davinci-resolve-docs}"
RMV="${RM_VERSION:-21}"
BKV="${BOOK_VERSION:-20}"
BASE="https://documents.blackmagicdesign.com"

url_for() {
  case "$1" in
    rm)   echo "$BASE/UserManuals/DaVinci_Resolve_${RMV}_Reference_Manual.pdf" ;;
    nf)   echo "$BASE/SupportNotes/DaVinci_Resolve_${RMV}_New_Features_Guide.pdf" ;;
    bg)   echo "$BASE/UserManuals/DaVinci-Resolve-${BKV}-Beginners-Guide.pdf" ;;
    eg)   echo "$BASE/UserManuals/DaVinci-Resolve-${BKV}-Editors-Guide.pdf" ;;
    cg)   echo "$BASE/UserManuals/DaVinci-Resolve-${BKV}-Colorist-Guide.pdf" ;;
    fa)   echo "$BASE/UserManuals/DaVinci-Resolve-${BKV}-Fairlight-Audio-Post.pdf" ;;
    vfx)  echo "$BASE/UserManuals/DaVinci-Resolve-${BKV}-Fusion-Visual-Effects.pdf" ;;
    avfx) echo "$BASE/UserManuals/DaVinci-Resolve-${BKV}-Advanced-Visual-Effects.pdf" ;;
    *)    return 1 ;;
  esac
}

command -v curl >/dev/null || { echo "curl is required" >&2; exit 1; }
if ! command -v pdftotext >/dev/null; then
  echo "pdftotext is required: apt-get install poppler-utils  |  brew install poppler" >&2
  exit 1
fi

docs=("$@")
if [ ${#docs[@]} -eq 0 ] || [ "${docs[0]}" = all ]; then
  docs=(rm nf bg eg cg fa vfx avfx)
fi

mkdir -p "$DOCS"
for d in "${docs[@]}"; do
  url="$(url_for "$d")" || { echo "unknown doc '$d' (use rm nf bg eg cg fa vfx avfx)" >&2; exit 2; }
  pdf="$DOCS/$d.pdf"; txt="$DOCS/$d.txt"
  if [ ! -s "$pdf" ]; then
    echo "downloading $d  <- $url"
    curl -fsSL --retry 3 --max-time 1800 -o "$pdf.part" "$url"
    mv "$pdf.part" "$pdf"
  fi
  if [ ! -s "$txt" ] || [ "$pdf" -nt "$txt" ]; then
    pdftotext -layout "$pdf" "$txt" 2>/dev/null
  fi
  printf '%-5s %5s pages  %s\n' "$d" "$(tr -cd '\f' < "$txt" | wc -c)" "$txt"
  echo "$url" > "$DOCS/$d.url"
done
echo "cache: $DOCS"

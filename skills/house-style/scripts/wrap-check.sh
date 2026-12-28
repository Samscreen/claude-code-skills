#!/bin/sh
# Names each Markdown line over 100 characters, as FILE:LINE, and exits 1 if it names any.
# Usage: wrap-check.sh FILE...   such as: git ls-files -z '*.md' | xargs -0 wrap-check.sh
#
# Left out: frontmatter, fenced code, table rows and lines of HTML. URLs aren't counted, so only a URL that
# pushes a line past 100 lets it run long. A fence closes only on its own mark, as long or
# longer, so a block can hold a shorter fence. LC_ALL=C makes every awk count bytes, and
# dropping UTF-8's continuation bytes leaves one per character.
LC_ALL=C
export LC_ALL
if [ $# -eq 0 ]; then
  echo "wrap-check.sh: no file given, so nothing was checked" >&2
  exit 2
fi
# awk takes a name holding "=", such as a=b.md, for a setting, and skips that file.
for file do
  shift
  case $file in /*) ;; *) file=./$file ;; esac
  set -- "$@" "$file"
done
exec awk '
  { sub(/\r$/, "") }
  FNR == 1 { fence = ""; front = /^---$/; if (front) next }
  front { if (/^---$/) front = 0; next }
  match($0, /^ *(```+|~~~+)/) {
    mark = substr($0, RSTART, RLENGTH); sub(/^ */, "", mark)
    if (fence == "") { fence = mark; next }
    if (substr(mark, 1, 1) == substr(fence, 1, 1) && length(mark) >= length(fence) &&
        /^ *[`~]+ *$/) { fence = ""; next }
  }
  fence != "" || /^ *[|<]/ { next }
  { line = $0; gsub(/https?:\/\/[^ )>]+/, "", line); gsub(/[\200-\277]/, "", line) }
  length(line) > 100 { name = FILENAME; sub(/^\.\//, "", name); print name ":" FNR; found = 1 }
  END { exit found }
' "$@"

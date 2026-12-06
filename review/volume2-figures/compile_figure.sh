#!/usr/bin/env bash
# Compile one Volume 2 figure on its own, as the book build does.
# Usage: review/volume2-figures/compile_figure.sh ch05-orders   (from the repository root)
# Writes /tmp/v2fig/<name>.pdf and .png; prints the log tail on failure.
set -euo pipefail
name="$1"; out=/tmp/v2fig; mkdir -p "$out"
cd "$(git rev-parse --show-toplevel)"
if ! xelatex -interaction=nonstopmode -halt-on-error -output-directory="$out" -jobname="$name" \
    "\\def\\FIG{volume2-integers/figures/$name}\\input{tools/figure.tex}" >"$out/$name.out" 2>&1; then
  tail -30 "$out/$name.log"; exit 1
fi
command -v pdftoppm >/dev/null && pdftoppm -png -r 110 -singlefile "$out/$name.pdf" "$out/$name"
echo "OK $out/$name.pdf"

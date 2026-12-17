#!/usr/bin/env bash
# Baut alle src/*.tex (ohne pre.tex) zu PNG (300 dpi) in diesen Ordner.
#   ./build.sh            alle
#   ./build.sh honeycomb  nur eines
set -e
cd "$(dirname "$0")/src"
export TEXINPUTS="../../../tools/lecture//:.:"
names=${1:-$(ls *.tex | grep -v '^_' | sed 's/\.tex$//')}
for n in $names; do
  pdflatex -interaction=nonstopmode -halt-on-error "$n.tex" > "$n.log" 2>&1 || { echo "FEHLER $n (siehe src/$n.log)"; grep -m3 "^!" "$n.log"; continue; }
  gs -q -dSAFER -sDEVICE=png16m -r300 -dTextAlphaBits=4 -dGraphicsAlphaBits=4 -o "../$n.png" "$n.pdf"
  echo "ok  $n"
done
rm -f *.aux *.pdf; for n in $names; do [ -f "../$n.png" ] && rm -f "$n.log"; done; true

#!/bin/sh
# Typeset the volumes: latex/make.sh [volume ...]      (LuaLaTeX, TeX Live 2026 or later)
# The PDFs go to pdf/, everything else to latex/build/.  Volumes run side by side.
# build/<volume>.xr tells the other volumes where things are: 0 refers to all the others,
# and they to it, so one pass more is needed.
cd "$(dirname "$0")" || exit 1
mkdir -p build ../pdf
for pass in 1 2 3 4; do
  for v in ${*:-0-praeliminaria 1-hiemalis 2-verna 3-aestiva 4-autumnalis}; do
    (lualatex -interaction=nonstopmode -output-directory=build "$v.tex" >"build/$v.out.txt" || echo "$v, pass $pass: see latex/build/$v.log"
     cp "build/$v.aux" "build/$v.xr.new") &
  done
  wait
  for f in build/*.xr.new; do mv "$f" "${f%.new}"; done
done
for v in ${*:-0-praeliminaria 1-hiemalis 2-verna 3-aestiva 4-autumnalis}; do mv "build/$v.pdf" "../pdf/breviarium-$v.pdf"; done

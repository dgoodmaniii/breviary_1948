#!/bin/sh
# Typeset the volumes: latex/make.sh [volume ...]      (LuaLaTeX, TeX Live 2026 or later)
# The PDFs go to pdf/, everything else to latex/build/.
cd "$(dirname "$0")" || exit 1
mkdir -p build ../pdf
for v in ${*:-1-hiemalis 2-verna 3-aestiva 4-autumnalis}; do
  for pass in 1 2 3; do
    lualatex -interaction=nonstopmode -output-directory=build "$v.tex" >"build/$v.out.txt" || echo "$v, pass $pass: see latex/build/$v.log"
  done
  mv "build/$v.pdf" "../pdf/breviarium-$v.pdf"
done

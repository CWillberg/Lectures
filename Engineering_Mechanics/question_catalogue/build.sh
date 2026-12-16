#!/usr/bin/env bash
# Builds both PDFs of the question catalogue (without and with solutions).
set -e
cd "$(dirname "$0")"
export TEXINPUTS="../../tools/lecture//:"
for i in 1 2; do
  lualatex -interaction=nonstopmode -halt-on-error -jobname=EM_question_catalogue catalogue.tex > /dev/null
  lualatex -interaction=nonstopmode -halt-on-error -jobname=EM_question_catalogue_solutions "\def\withsolutions{}\input{catalogue.tex}" > /dev/null
done
rm -f *.aux *.log *.out *.toc
ls -l *.pdf

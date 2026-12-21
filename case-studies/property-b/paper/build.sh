#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if ! command -v latexmk >/dev/null 2>&1 && [ -d "$HOME/Library/TinyTeX/bin/universal-darwin" ]; then
  export PATH="$HOME/Library/TinyTeX/bin/universal-darwin:$PATH"
fi
mkdir -p build
latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex
cp build/main.pdf paper-propertyb-mathrsi.pdf

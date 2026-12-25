#!/bin/bash
# Builds every logo version (light, dark, black, white, and one ink; large and small) as SVG and PDF from brand/logo/.
# Usage: bash .impeccable/tools/logo-versions/make.sh <folder>
O=$(mkdir -p "$1" && cd "$1" && pwd); W=$(mktemp -d); cp "$(dirname "$0")"/*.{py,swift} $W; cd $W
python3 shapes.py && swift build.swift && python3 clean.py "$O" && swift pdf.swift layers.json "$O"; rm -rf $W

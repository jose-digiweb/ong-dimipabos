#!/bin/bash
# Pictures drawn pages whole, at double sharpness, for the review canvas.
# Usage: bash .impeccable/tools/canvas-pictures.sh <out folder> <heights file> [page ...]   (page: index, en/index, ...; none = all 22)
# Heights file: lines "H <page> <width> <height>", with the full height of each page at each width.
cd "$(dirname "$0")/../.."; O=$1; HF=$2; shift 2; mkdir -p "$O"
one(){ n=$(echo "$1" | tr / -); f="$O/$n-$2"; bash .impeccable/tools/shot.sh ".impeccable/mocks/site/$1.html" $2 $3 "$f.png" 2 >/dev/null && magick "$f.png" -sampling-factor 4:4:4 -quality 86 "$f.jpg" && rm "$f.png"; }
export -f one; export O
grep '^H ' "$HF" | sed 's/<.*//' | while read -r _ p w h _; do { [ $# = 0 ] || [[ " $* " == *" $p "* ]]; } && echo "$p $w $h"; done | xargs -P 9 -L 1 bash -c 'one $0 $1 $2'

#!/bin/bash
# Pictures the brand page (desktop and phone, two parts each: a canvas board can be 8000 px tall at most) and the three PDF pages, for the canvas page "Marca".
# Usage: bash .impeccable/tools/brand-boards.sh <out folder>   (prints each picture's board size; run brand-refresh.py first if the logo or website changed)
R=$(cd "$(dirname "$0")/.." && pwd); mkdir -p "$1"; O=$(cd "$1" && pwd); W=$(mktemp -d); C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
P=file://$R/brand/marca.html; Q=file://$R/brand/cliente/fonte/logotipo-dimipabos.html
part(){ # name url width full-height top height
  echo "<!doctype html><style>body{margin:0;overflow:hidden}iframe{border:0;display:block;width:$3px;height:$4px;margin-top:-$5px}</style><iframe src='$2'></iframe>" > $W/$1.html
  "$C" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --user-data-dir=$W/u-$1 --window-size=$(($3<500?500:$3)),$6 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot=$W/$1.png file://$W/$1.html >/dev/null 2>&1
  magick $W/$1.png -crop $(($3*2))x+0+0 +repage -sampling-factor 4:4:4 -quality 88 "$O/$1.jpg"; echo "$1 $3 $6"; }
for w in 1440 390; do # full height, and where the colours section starts
  echo "<!doctype html><iframe id=f style='border:0;width:${w}px;height:900px' src='$P'></iframe><script>setTimeout(()=>{const d=f.contentDocument,p=document.createElement('pre');p.textContent='H '+Math.floor(d.body.getBoundingClientRect().height)+' '+Math.round(d.querySelector('.day').getBoundingClientRect().top)+' E';document.body.append(p)},3000)</script>" > $W/h$w.html
  read -r _ h t _ <<< "$("$C" --headless=new --disable-gpu --allow-file-access-from-files --disable-web-security --user-data-dir=$W/uh$w --window-size=1500,1000 --virtual-time-budget=8000 --dump-dom file://$W/h$w.html 2>/dev/null | grep -o 'H [0-9]* [0-9]* E')"
  part marca-$w-1 "$P" $w $h 0 $t; part marca-$w-2 "$P" $w $h $t $((h-t)); done
for i in 0 1 2; do part marca-pdf-$((i+1)) "$Q" 1080 4050 $((i*1350)) 1350; done; rm -rf "$W"

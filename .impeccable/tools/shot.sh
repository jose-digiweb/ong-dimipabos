#!/bin/bash
# Pictures one drawn page. Usage: bash .impeccable/tools/shot.sh <html file> <width> <height> <out.png> [pixel ratio]
# Widths under 500 px go through a frame, because headless Chrome cannot open a narrower window.
# Two guards, because a picture can be made too early:
# 1. The typeface comes from Google Fonts. The page stays invisible until it is there, and a blank picture is taken again.
# 2. Sometimes a part of the page is not painted yet. So a picture is kept only when the next one shows the same.
# After six pictures without two good ones that match, the tool stops with an error and leaves no picture.
P=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); W=$(mktemp -d); R=${5:-1}; V=$(( $2<500?500:$2 )); F=${P%%#*}
G=0; grep -q 'fonts.googleapis.com' "$F" && G=1
cat > $W/f.html <<H
<!doctype html><style>body{margin:0;background:#fff}iframe{border:0;display:block;width:$2px;height:$3px}</style><iframe src='file://$P' style='opacity:$((1-G))'></iframe>
<script>if($G){const f=document.querySelector('iframe'),t=setInterval(()=>{const d=f.contentDocument;if(!d||d.readyState!='complete')return;const s=[...d.fonts].map(x=>x.status);if(s.includes('loaded')&&!s.includes('loading')){f.style.opacity=1;clearInterval(t)}},50)}</script>
H
# how many pixels differ clearly; the edges of letters and clouds differ faintly between two good pictures (up to 8%)
apart(){ magick "$1" "$2" -compose difference -composite -colorspace gray -threshold 15% -format '%[fx:round(mean*w*h)]' info:; }
L=; OK=; N=$(basename "$4")
for n in 1 2 3 4 5 6; do I=$W/$n.png
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --disable-web-security --user-data-dir=$W/u$n --window-size=$V,$3 --force-device-scale-factor=$R --virtual-time-budget=6000 --screenshot="$I" file://$W/f.html >/dev/null 2>&1
[ -f "$I" ] || { echo "Chrome made no picture, trying again: $N" >&2; continue; }
[ $2 -lt 500 ] && magick "$I" -crop $(($2*R))x+0+0 +repage "$I"
[ $G = 1 ] && [ "$(magick "$I" -resize 200x200! -format '%[fx:standard_deviation>0.004]' info:)" != 1 ] && { echo "no typeface yet, trying again: $N" >&2; continue; }
if [ -n "$L" ]; then D=$(apart "$L" "$I"); [ "$D" -le 20 ] && { OK=1; break; }; echo "two pictures differ in $D pixels, trying again: $N" >&2; fi
L=$I; done
[ -n "$OK" ] && cp "$I" "$4"; rm -rf "$W"; [ -n "$OK" ] || { echo "FAILED: no two pictures matched or the typeface did not load, no picture made: $4" >&2; exit 1; }
ls -la "$4"

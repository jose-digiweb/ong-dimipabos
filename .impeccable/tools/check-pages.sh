#!/bin/bash
# Checks all 22 drawn pages at 390, 834 and 1440 px: sideways scroll, content past the edge, tap targets under 44 px, one h1, and that the typeface was there (font=1).
# Usage: bash .impeccable/tools/check-pages.sh   (takes about a minute; prints only the pages with something to look at)
H=$(cd "$(dirname "$0")" && pwd); O=$H/../mocks/site; W=$(mktemp -d); C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
one(){ "$C" --headless=new --disable-gpu --allow-file-access-from-files --user-data-dir=$W/u$(($3%12)) --window-size=1500,1000 --virtual-time-budget=3000 --dump-dom "file://$W/w-$3.html" 2>/dev/null | grep -o 'PROBE.*END' | tail -1 | sed "s|^|$2 $1 |"; }
k=0; for l in pt en; do for n in index centro dar sobre parceiros contacto ajudar 404 privacidade termos cookies; do s=$O/$n.html; [ $l = en ] && s=$O/en/$n.html; cat "$s" "$H/page-check.js" > $W/$l-$n.html
for w in 390 834 1440; do k=$((k+1)); echo "<!doctype html><iframe style='border:0;width:${w}px;height:900px' src='$l-$n.html'></iframe><script>setInterval(()=>{const p=[...frames[0].document.querySelectorAll('pre')].pop();if(p&&!document.querySelector('pre'))document.body.append(p.cloneNode(true))},100)</script>" > $W/w-$k.html; one $l-$n $w $k >> $W/out.txt & [ $((k%12)) = 0 ] && wait; done; done; done; wait
echo "pages checked: $(wc -l < $W/out.txt | tr -d ' ') of 66"; grep -v 'sw=0 over=\[\] small=\[\] h1=1 lang=.. font=1' $W/out.txt | cut -c1-300 | sort; rm -rf "$W"

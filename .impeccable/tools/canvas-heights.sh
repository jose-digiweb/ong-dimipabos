#!/bin/bash
# Measures the full height of all 22 pages at 1440, 834 and 390 into canvas-heights.txt. Run after a change that makes a page longer or shorter.
D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d)
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --allow-file-access-from-files --disable-web-security --user-data-dir=$W --window-size=1500,900 --virtual-time-budget=20000 --dump-dom "file://$D/canvas-heights.html" 2>/dev/null | sed 's/.*<pre id="o">//' | grep '^H .* [0-9]*$' > $W/h.txt
[ $(wc -l < $W/h.txt) = 66 ] && cp $W/h.txt "$D/canvas-heights.txt" && echo "66 heights measured" || echo "FAILED: not all pages were measured"; rm -rf "$W"

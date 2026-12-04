#!/bin/bash
# same six pictures, the pale wall replaced by one saturated flat colour: white objects can then be separated cleanly
cd "$(dirname "$0")"
one(){ [ -f art/covb$1-v1.png ] && return; python3 tmo.py 600 ~/.claude/skills/codex-image/scripts/codex-image.sh -p "Edit the attached picture. Keep everything exactly the same: same person, face, pose, hands, clothes, objects, table, framing, sizes and positions. Change ONLY the pale grey wall behind them: make it one perfectly flat, even, solid $2 ($3) with no gradient, no texture, no shadow and no glow on the wall, also in every small gap between objects, arms and railings. The white table and all white or pale objects keep their own clean white colour with crisp edges. $4 No text, letters, numbers or logos." -r "art/cov$1-v1.png" -a 3:2 -o art -n "covb$1-v1" </dev/null >"art/covb$1.log" 2>&1; [ -f art/covb$1-v1.png ] && echo ok $1 || echo FAIL $1; }
one 1 "hot pink" "#FF2F82" "" &
one 2 "violet" "#9A7BFF" "" &
one 3 "bright yellow" "#FFD400" "The light bulb stays clearly visible as a glass bulb." &
wait
one 4 "orange" "#FF8A2B" "The robot stays complete: white head, both arms, both legs, antenna." &
one 5 "lime green" "#BDEB3A" "The factory stays complete: silo, railing, three white chimneys; both white shirt sleeves stay complete." &
one 6 "cyan" "#2ED9EC" "" &
wait

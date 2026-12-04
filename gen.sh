H="$(cd "$(dirname "$0")" && pwd)/art"; C="/Users/a2t/Desktop/IRIS/2026_IRIS_VDO-MicroLeraning/00_Demo/HR-AI_Skill1-Opportunity/_Production/Skill1_HR-AI-Opportunity/remotion/public/img/cast"
one(){ [ -f "$H/$1-v1.png" ] && return; R=(); for x in $2; do R+=(-r "$C/char-$x-v1.png"); done
python3 "$H/../tmo.py" 600 ~/.claude/skills/codex-image/scripts/codex-image.sh -p "The people from the attached character reference sheets, exactly as in their sheets (face, hair, glasses, outfit), waist-up: $3. Soft 3D clay illustration, soft studio lighting. Square framing: heads fully visible with clear headroom (top 12% empty), bodies continue to the bottom edge, nothing touches the left or right edge. Plain even very pale grey background, completely empty, no furniture behind, no floating icons. Props in white, grey and light wood only. Each person has exactly two arms and two hands with correct anatomy. No text, letters, numbers or logos." "${R[@]}" -a 1:1 -o "$H" -n "$1-v1" </dev/null >"$H/$1.log" 2>&1; [ -f "$H/$1-v1.png" ] && echo ok $1 || echo FAIL $1; }
for round in $(seq 1 30); do
one home "chon-sales paduan-cs" "the man waves hello and the woman beside him holds a tablet and smiles, welcoming"
one profile "mok-hrbp" "a single person holding up a blank white ID card with both hands"
one assess "raj-kam" "a single person ticking a blank checklist on a clipboard with a pen, thoughtful"
one gap "kenji-lean sompoi-it" "the two hold one tall plain wooden ruler upright between them without any markings and look at it"
one project "ranat-proc tonkhao-cs" "the two assemble a small model from plain wooden blocks on a tabletop"
one verify "ngao-legal" "a single person pressing a wooden rubber stamp onto a blank sheet on a tabletop, confident"
one passport "baibua-mkt" "a single person proudly holding up a small closed plain passport booklet"
one explore "khlui-ld" "a single person holding an open plain folded map and a compass, curious"
one quiz "khaotu-ai" "a single person writing answers on a blank paper at a small table, focused"
one team "phutson-hr jop-cfo" "the two look together at a tablet held between them, discussing a team, pleased"
[ $(ls "$H"/*-v1.png | wc -l) -ge 10 ] && break; perl -e "sleep 180"; done

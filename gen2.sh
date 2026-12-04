cd "$(dirname "$0")"; C="/Users/a2t/Desktop/IRIS/2026_IRIS_VDO-MicroLeraning/00_Demo/HR-AI_Skill1-Opportunity/_Production/Skill1_HR-AI-Opportunity/remotion/public/img/cast"
one(){ [ -f art/$1-v1.png ] && return; R=(); for x in $2; do R+=(-r "$C/char-$x-v1.png"); done
python3 tmo.py 600 ~/.claude/skills/codex-image/scripts/codex-image.sh -p "The people from the attached character reference sheets, exactly as in their sheets (face, hair, glasses, outfit): $3. Soft 3D clay illustration, soft studio lighting, natural believable pose, friendly and professional. Square framing: heads fully visible with clear headroom (top 10% empty), nothing touches the left or right edge. Plain even very pale grey background, completely empty, no floating icons. Each person has exactly two arms and two hands with correct anatomy. No text, letters, numbers or logos." "${R[@]}" -a 1:1 -o art -n "$1-v1" </dev/null >"art/$1.log" 2>&1; [ -f art/$1-v1.png ] && echo ok $1 || echo FAIL $1; }
for r in $(seq 1 25); do
one gap2 "phutson-hr mok-hrbp" "waist-up, seated side by side behind a plain white table that spans the full width of the picture; on the table stand three plain wooden bar-chart blocks of clearly different heights, short, medium and tall; the HR director points with an open hand at the tallest block, the young woman looks at it with interest, hand on chin"
one sk1 "ong-ceo" "waist-up, one person inspecting three large connected colorful chain links through a big magnifying glass held in one hand, curious"
one sk2 "khlui-ld" "waist-up, one person joining two large puzzle pieces, one red and one blue, held in front with both hands, pleased"
one sk3 "raj-kam" "waist-up, one person holding a small simple cardboard product prototype box in one hand and a glowing light bulb in the other, delighted with an idea"
one sk4 "khaotu-ai" "waist-up, one person holding a round red and white target board with a gold coin at its exact centre, pointing at the coin"
one sk5 "kenji-lean" "waist-up, one person at a small table balancing a golden scale with a gold gear on one pan and a green leaf on the other pan"
one sk6 "baibua-mkt" "waist-up, one person holding a large white funnel and dropping a blue ball into the top while one gold coin comes out at the bottom, cheerful"
[ $(ls art/gap2-v1.png art/sk?-v1.png 2>/dev/null | wc -l) -ge 7 ] && break; perl -e "sleep 120"; done

# collect finished clips from this session's own batch results
import re,subprocess,os
F='/Users/a2t/.claude/projects/-Users-a2t-Desktop-IRIS-2026-IRIS-VDO-MicroLeraning-00-Plan/e245c9fb-f046-42fe-a2ef-17f1ede66946.jsonl'
t=open(F).read().replace('\\"','"').replace('\\u0026','&') if os.path.exists(F) else ''
t=t.replace('\\\\"','"')
for u,n in re.findall(r'"url":"(https://storage\.googleapis\.com/comfy-cloud-assets/[^"\\]+)","suggested_save_path":"~/Downloads/ComfyUI/comfy_([a-z0-9]+)-\d+\.mp4"',t):
    o=f'art/{n}-loop-raw.mp4'
    if os.path.exists(o): continue
    print(n,subprocess.run(['curl','-sL','--fail','-o',o,u]).returncode)

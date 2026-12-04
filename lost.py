# shows what the cut-out lost: red = original differs from the plain backdrop but is transparent
import numpy as np
from PIL import Image
S=Image.new('RGB',(2340,1060))
for k in range(1,7):
    o=np.asarray(Image.open(f'art/cov{k}-v1.png').convert('RGB')).astype(int);a=np.asarray(Image.open(f'art/cov{k}-clean.png'))[:,:,3]
    m=np.asarray(Image.fromarray(o.astype('uint8')).resize((24,16),Image.BOX).resize((1536,1024),Image.BICUBIC)).astype(int)
    bg=np.median(o[a<5],axis=0);L=(a<60)&(np.abs(o-bg).max(2)>16);v=o//2+110;v[L]=(255,0,0);S.paste(Image.fromarray(v.clip(0,255).astype('uint8')).resize((780,520)),(((k-1)%3)*780,((k-1)//3)*530))
S.save('/private/tmp/claude-501/-Users-a2t-Desktop-IRIS-2026-IRIS-VDO-MicroLeraning-00-Plan/e245c9fb-f046-42fe-a2ef-17f1ede66946/scratchpad/lost.png')
Image.open('art/cov4-v1.png').crop((60,360,560,720)).resize((1000,720)).save('/private/tmp/claude-501/-Users-a2t-Desktop-IRIS-2026-IRIS-VDO-MicroLeraning-00-Plan/e245c9fb-f046-42fe-a2ef-17f1ede66946/scratchpad/rb.png')

import json,glob,os,numpy as np
from PIL import Image
WIDE='gap project verify'.split(); B={}; D={}
for f in sorted(glob.glob('art/*-clean.png')):
    n=os.path.basename(f)[:-10]
    if n.startswith(('sk','cat')) or n=='gap2': continue
    w=960 if n in WIDE else 880; o=Image.new('RGBA',(960,960)); o.paste(Image.open(f).resize((w,w),Image.LANCZOS),((960-w)//2,960-w)); k=n if n.startswith('cut') else 'p-'+n; o.resize((900,900),Image.LANCZOS).save(f'img/{k}.png')
    a=np.asarray(o)[:,:,3]>100; y=np.where(a.any(1))[0]
    x=np.where(a[:(700 if n in WIDE else 960)].any(0))[0]; B[k]=[float(round(v,4)) for v in (x[0]/960,y[0]/960,(x[-1]+1)/960,1 if y[-1]>950 else (y[-1]+1)/960,1)]
    if n in WIDE:
        p=np.asarray(o); row=p[:,20,3]>200; top=int(np.where(row)[0].min()); D[k]=[round(top/960,4),'#%02x%02x%02x'%tuple(int(v) for v in p[min(959,top+30),20,:3])]
for f in glob.glob('img/p-team.png'): pass
open('boxes.js','w').write('window.BOX='+json.dumps(B)+';window.DESK='+json.dumps('p-gap p-project p-verify p-quiz cut02 cut07'.split())+';window.TABLE='+json.dumps(D)+';'); print(B,D)

# remove background leftovers: grow the transparent area into pixels that still match the plain backdrop
import sys,numpy as np
from PIL import Image,ImageFilter
n=sys.argv[1]; o=np.asarray(Image.open(f'art/{n}-v1.png').convert('RGB')).astype(int); a=np.asarray(Image.open(f'art/{n}-cut.png').convert('RGBA'))[:,:,3].astype(int)
bg=np.median(o[a<5],axis=0); like=(np.abs(o-bg).max(2)<30)&(np.abs((o.max(2)-o.min(2))-(bg.max()-bg.min()))<9); out=a<128; k=out.copy()
def dil(m):
    d=m.copy(); d[1:]|=m[:-1]; d[:-1]|=m[1:]; d[:,1:]|=m[:,:-1]; d[:,:-1]|=m[:,1:]; return d
for p in sys.argv[2:]:               # keep:x0,y0,x1,y1 protects a light prop, seed:x,y opens a closed gap
    t,v=p.split(':'); v=list(map(int,v.split(',')))
    if t=='keep': like[v[1]:v[3],v[0]:v[2]]=False
    elif t=='seed':
        y,x=v[1],v[0]; w=like[y-22:y+22,x-22:x+22]; k[y-22:y+22,x-22:x+22]|=w
for _ in range(4): k=dil(k)          # reach gaps hidden behind the soft edge
k=(k&(like|out))
while 1:
    g=dil(k)&like|k
    if (g==k).all(): break
    k=g
for p in sys.argv[2:]:               # solid:x0,y0,x1,y1 keeps a whole region such as a desk
    t,v=p.split(':'); v=list(map(int,v.split(',')))
    if t=='poly':
        from PIL import ImageDraw
        M=Image.new('L',(o.shape[1],o.shape[0]),0); ImageDraw.Draw(M).polygon(v,fill=255); M=np.asarray(M)>0; k[M]=False; out[M]=False
    if t=='solid': k[v[1]:v[3],v[0]:v[2]]=False; out[v[1]:v[3],v[0]:v[2]]=False
m=Image.fromarray(np.where(k|out,0,255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.9))
Image.fromarray(np.dstack([o.astype('uint8'),np.asarray(m)])).save(f'art/{n}-clean.png'); print(n,bg,int((k&~out).sum()),'px removed')

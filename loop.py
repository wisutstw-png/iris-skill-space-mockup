# green/magenta loop -> side-by-side (colour | mask) mp4 for pattern.js, plus a check strip on brand red
import sys,subprocess as sp,numpy as np
from PIL import Image,ImageFilter
def _blur(z,r):
    n=2*r+1
    for ax in (0,1):
        p=np.pad(z,[(r+1,r) if i==ax else (0,0) for i in (0,1)],mode='edge').cumsum(ax); z=(np.take(p,range(n,p.shape[ax]),ax)-np.take(p,range(0,p.shape[ax]-n),ax))/n
    return z
W=720; O=1080; KEEP={'cut08':(440,500,620,680)}; PINK='profile project gap cut06 cut07'.split()
for n in sys.argv[1:]:
    raw=sp.run(['ffmpeg','-v','error','-i',f'art/{n}-loop-raw.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,W,W,3).astype(np.float32); pink=n in PINK; bg=np.median(F[:,:40,:40].reshape(-1,3),0)
    p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{O*2}x{O}','-r','16','-i','-','-c:v','libx264','-crf','23','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',f'video/loop-{n}.mp4'],stdin=sp.PIPE)
    sheet=Image.new('RGB',(8*240,240),(218,41,40)); k=0
    for i,f in enumerate(F[:-1]):
        c=f.copy()
        if pink:
            d=np.minimum(f[...,0],f[...,2])-f[...,1]; a=1-np.clip((d-70)/85,0,1); e=np.clip(d-18,0,None)*(a<.995)
            c[...,0]-=e; c[...,2]-=e
            near=np.zeros(d.shape,bool); b=a<.5
            for s in range(1,4): near|=np.roll(b,s,0)|np.roll(b,-s,0)|np.roll(b,s,1)|np.roll(b,-s,1)
            q=np.clip(d,0,None)*(near&(d>12)); c[...,0]-=q*(a>=.995); c[...,2]-=q*(a>=.995)
            # magenta reflected on fingers near the edge: skin has blue below green
            nb=_blur((a<.5).astype(np.float32),9)>.002; skin=nb&(c[...,0]>c[...,1]+18)&(c[...,2]>c[...,1]*.86)
            lum=c.sum(2); c[...,2]=np.where(skin,c[...,1]*.8,c[...,2]); g=np.where(skin,np.clip(c[...,0]*.74-c[...,1],0,60),0); c[...,1]+=g; c[...,2]+=g*.7
        else:
            m=np.maximum(f[...,0],f[...,2]); d=f[...,1]-m; a=1-np.clip((d-14)/62,0,1); c[...,1]=np.minimum(f[...,1],m)
            if n in KEEP:   # a green prop inside this box is not background: keep what is far from the screen colour
                x0,y0,x1,y1=KEEP[n]; far=np.abs(f-bg).max(2)>70; z=np.zeros(far.shape,bool); z[y0:y1,x0:x1]=True; k2=z&far; a=np.where(k2,1.0,a); c=np.where(k2[...,None],f,c)
        c=np.where(a[...,None]>.02,c,90)
        # smooth edge: spread inner colour outward, blur and pull the mask in, then upscale
        s=a>.97; m1=c*s[...,None]; w=s.astype(np.float32); G=lambda z,r:np.asarray(Image.fromarray(z.astype(np.float32),'F').filter(ImageFilter.BoxBlur(r)) if 0 else _blur(z,r))
        wb=_blur(w,3); cb=np.dstack([_blur(m1[...,k],3) for k in range(3)])/np.maximum(wb,1e-3)[...,None]; c=np.where(s[...,None],c,np.where(wb[...,None]>.004,cb,c))
        am=np.clip((_blur(a,1)-.42)/.5,0,1); ci=Image.fromarray(np.clip(c,0,255).astype(np.uint8)).resize((O,O),Image.LANCZOS); mi=Image.fromarray((am*255).astype(np.uint8)).resize((O,O),Image.BICUBIC).filter(ImageFilter.GaussianBlur(.8)); a=am
        p.stdin.write(np.concatenate([np.asarray(ci),np.repeat(np.asarray(mi)[...,None],3,2)],1).astype(np.uint8).tobytes())
        if i%10==0 and k<8:
            o=c*a[...,None]+np.array([218,41,40])*(1-a[...,None]); sheet.paste(Image.fromarray(np.clip(o,0,255).astype(np.uint8)).resize((240,240)),(k*240,0)); k+=1
    p.stdin.close(); p.wait(); sheet.save(f'art/check-{n}.png'); print(n,len(F),'bg',bg,'seam',abs(F[0]-F[-1]).mean().round(1))

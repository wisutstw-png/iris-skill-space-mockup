# six course covers: no text, one colour each, heads same size on one line. The wall is already coloured in the picture, so nothing is cut out: the pattern is only added on wall pixels.
import numpy as np, os, math
from PIL import Image, ImageDraw
H={1:(98,421),2:(116,432),3:(40,393),4:(70,400),5:(78,405),6:(78,380)}; T={1:835,2:925,3:890,4:890,5:870,6:775}; W,Hh=1280,720
def shape(d,k):
    if k==1:
        for x,r in((250,150),(450,210),(690,280)): d.ellipse((x-r,300-r,x+r,300+r),outline=255,width=26)
    if k==2:
        for x,y in((80,70),(420,70),(760,70),(1100,70),(250,300),(590,300)): d.rounded_rectangle((x,y,x+250,y+160),26,fill=255)
    if k==3:
        for i in range(13):
            for j in range(7):
                if (i+j)%2==0: d.rectangle((i*110,j*110,i*110+109,j*110+109),fill=255)
    if k==4:
        for y,x in((90,420),(190,760),(290,300),(390,640)): d.line((-20,y,x,y,x+110,y+70,1400,y+70),fill=255,width=14,joint='curve'); d.ellipse((x-20,y-20,x+20,y+20),fill=255)
    if k==5:
        for x,y,r in((230,190,140),(560,150,110),(1130,330,210)):
            d.polygon([(x+(r if i%4<2 else r*.8)*math.cos(i*math.pi/20),y+(r if i%4<2 else r*.8)*math.sin(i*math.pi/20)) for i in range(40)],fill=255); d.ellipse((x-r*.4,y-r*.4,x+r*.4,y+r*.4),fill=0)
    if k==6:
        for r in range(760,60,-140): d.ellipse((330-r,330-r,330+r,330+r),outline=255,width=44)
for k,(t,b) in H.items():
    p=f'art/covb{k}-v1.png'
    if not os.path.exists(p): print('missing',k); continue
    c=Image.open(p).convert('RGB'); s=240/(b-t); tb=round(T[k]*s)+round(56-t*s); c=c.resize((round(c.width*s),round(c.height*s)),Image.LANCZOS); a=np.asarray(c).astype(float); x=(W-c.width)//2; y=round(56-t*s)
    a=np.concatenate([np.repeat(a[:,4:5],x,1),a,np.repeat(a[:,-5:-4],W-x-c.width,1)],1); n=np.zeros((Hh,W,3)); 
    if y>0: a=np.concatenate([np.repeat(a[4:5],y,0),a],0); y=0
    a=a[-y:-y+Hh]; 
    if len(a)<Hh: a=np.concatenate([a,np.repeat(a[-2:-1],Hh-len(a),0)],0)
    bg=np.median(a[8:60,8:300].reshape(-1,3),axis=0); w=np.clip(1-(np.abs(a-bg).max(2)-22)/34,0,1); w[min(tb,Hh-1):]=0
    m=Image.new('L',(W*2,Hh*2),0); q=Image.new('L',(W,Hh),0); shape(ImageDraw.Draw(q),k); w=w*np.asarray(q)/255*.3
    o=a+(255-a)*w[:,:,None]; Image.fromarray(o.clip(0,255).astype('uint8')).save(f'img/cov{k}.png')

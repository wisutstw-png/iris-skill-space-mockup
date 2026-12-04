import json,re,os,subprocess,glob
R='/Users/a2t/Desktop/IRIS/2026_IRIS_VDO-MicroLeraning/';M=R+'07_Plarftom-SGC/mockup/'
P={p['path']:p['text'].replace('​','') for p in json.load(open(R+'07_Plarftom-SGC/scg-skillspace-capture.json'))['pages']}
L=lambda t:[x.strip() for x in t.split('\n') if x.strip()]
def after(l,k): return l[l.index(k)+1]
J={x['id']:x for x in json.load(open(R+'00_Plan/covers-all/jobs.json')) if x['kind']=='clip'}
D={d['no']:d for d in json.load(open(R+'00_Plan/domain-themes/domains.json'))}
MAP=[('C001','S4','S5'),('C143','S5','S6'),('C035','S5','S6'),('C109','S4','S5'),('C128','S4','S5'),('C044','S5','S6')]
def groups(l):
  g=[];n=1
  for i,x in enumerate(l):
    if x==str(n) and n<=4: g.append([]);n+=1
    elif g: g[-1].append(x)
  return g
def sh(*a): subprocess.run(a,check=True)
def img(src,out,w):
  if not os.path.exists(M+out): sh('ffmpeg','-v','error','-y','-i',src,'-vf',f'scale={w}:-2',M+out)
def vid(src,out,w=1280):
  if not os.path.exists(M+out): sh('ffmpeg','-v','error','-y','-i',src,'-vf',f'scale={w}:-2','-c:v','libx264','-crf','27','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',M+out)
C=[]
for i,(c,s,s2) in enumerate(MAP,1):
  a=f'ABC-{i}';o=L(P[f'/course/{a}/overview']);mod=groups(L(P[f'/course/{a}/modules'])[1:]);pt=groups(L(P[f'/course/{a}/points']));tr=groups(L(P[f'/course/{a}/transcript']))
  sub=re.sub(r' (ต้องเรียน|เรียนเพิ่มเติมได้)$','',o[2]);lo=o.index('สิ่งที่คุณจะได้เรียนรู้');ref=next(k for k,x in enumerate(o) if x.startswith('แหล่งอ้างอิง'))
  dn=J[f'{c}-SK2-{s}-01']['d'];d=D[dn];vid(f'{R}00_Plan/domain-themes/motion/out/{dn}.mp4',f'video/d{dn}.mp4')
  ls=[]
  for k in range(1,5):
    j=J[f'{c}-SK2-{s}-0{k}'] if k<4 else J[f'{c}-{"SK2"}-{s2}-01'];img(R+'IRIS_MicroLearning/'+j['out'],f'img/{a}-{k}.png',960)
    w=L(P[f'/watch/v-abc-{i}-{k}']);m=mod[k-1];v=f'video/d{dn}.mp4'
    if i==4 and k<4: v=f'video/C108-S1_0{k}.mp4';vid(f'{R}00_Plan/domain-themes/motion/out/C108-S1_0{k}.mp4',v,960)
    mm=re.match(r'(\d+) นาที · ระดับ (\d)',m[2])
    ls.append(dict(id=f'v-abc-{i}-{k}',t=m[0],d=m[1],min=int(mm[1]),lv=int(mm[2]),pts=[x for x in pt[k-1][1:] if x not in('กลับไปเส้นทางการเรียนรู้','เริ่มเรียน')],tr=tr[k-1][2],why=after(w,'ทำไมอยู่ในเส้นทางของคุณ'),lvn=after(w,'ระดับเนื้อหา'),v=v,img=f'img/{a}-{k}.png'))
  cut=f'img/cut{dn}.png';src=R+f'00_Plan/domain-themes-B/art/d{dn}-cut.png'
  if os.path.exists(src): img(src,cut,900)
  C.append(dict(id=a,t=o[1],sub=sub,req='เรียนเพิ่มเติมได้' not in o[2],about=after(o,'เกี่ยวกับคอร์สนี้'),why=after(o,'ทำไมทักษะนี้จึงสำคัญกับ SCG'),ai=after(o,'AI+'),learn=o[lo+1:ref],ref=o[ref],exp=after(o,'ระดับที่คาดหวัง'),now=after(o,'การประเมินโดยผู้บังคับบัญชา'),comp=after(o,'สมรรถนะ'),dom=dn,ac=d['accent'],soft=d['soft'],deep=d['deep'],cut=cut if os.path.exists(src) else None,ls=ls))
W=[]
for i in range(1,5):
  l=L(P[f'/workshop/abc-lab{i}']);at=lambda k:l.index(k)
  stop=at('ก่อนเข้าร่วม')
  W.append(dict(id=f'abc-lab{i}',t=l[3] if l[2]=='เวิร์กช็อป' else l[l.index('เวิร์กช็อป')+1],when=after(l,'วันและเวลา'),where=after(l,'สถานที่'),len=after(l,'ความยาว'),get=after(l,'สิ่งที่คุณจะได้รับ'),sk=l[at('ทักษะใน Workshop นี้')+1:at('กำหนดการ')],ag=l[at('กำหนดการ')+3:stop],pre=l[stop+1],day=after(l,'การเข้าร่วม'),note=next(x for x in l if x.startswith('IRIS บันทึก'))))
pth=L(P['/path'])
open(M+'data.js','w').write('window.DATA='+json.dumps(dict(courses=C,workshops=W,todo=after(pth,'ต้องทำอะไรในหน้านี้')),ensure_ascii=False))
for c in C: print(c['id'],c['sub'],c['req'],c['dom'],len(c['learn']),[len(x['pts']) for x in c['ls']],c['cut'])
for w in W: print(w['t'],w['when'],len(w['sk']),len(w['ag']))

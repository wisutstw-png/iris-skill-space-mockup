// ทรานซิชันหกเหลี่ยม: แผ่จากจุดคลิกจนเต็มจอ เปลี่ยนหน้า แล้วหดออก
(()=>{
const c=document.createElement('canvas');c.className='hexfx';c.setAttribute('aria-hidden','true');document.body.append(c);const g=c.getContext('2d'),calm=matchMedia('(prefers-reduced-motion:reduce)'),IN=420,OUT=520;let run=null,pt=null;
const path=h=>h.replace(/^#\/?/,'').split('/'),same=(a,b)=>{const[x,y]=[path(a),path(b)];return x[0]==y[0]&&(['assess','verify','explore'].includes(x[0])||(x[0]=='course'&&x[1]==y[1]))};
const ease=x=>1-(1-x)**3;
function play(x,y,mid,cover=true){const w=innerWidth,h=innerHeight,d=Math.min(2,devicePixelRatio);c.width=w*d;c.height=h*d;g.setTransform(d,0,0,d,0,0);const R=w<640?44:64,dx=R*Math.sqrt(3),dy=R*1.5,cells=[];let far=0;for(let j=-1;j*dy<h+R*2;j++)for(let i=-1;i*dx<w+dx*2;i++){const cx=i*dx+(j&1?dx/2:0),cy=j*dy,k=Math.hypot(cx-x,cy-y);far=Math.max(far,k);cells.push([cx,cy,k,(i*7+j*13)%5])}
const cs=getComputedStyle(document.documentElement),v=n=>cs.getPropertyValue(n).trim(),A=v('--brand'),B2=v('--hover'),L=v('--on');const me=run={mid};c.style.display='block';const draw=f=>{g.clearRect(0,0,w,h);for(const[cx,cy,k,t]of cells){const s=f(k/far);if(s<=.01)continue;const r=R*s*1.03;g.beginPath();for(let i=0;i<6;i++){const q=Math.PI/6+i*Math.PI/3;g.lineTo(cx+Math.cos(q)*r,cy+Math.sin(q)*r)}g.closePath();g.fillStyle=t?A:B2;g.fill();g.strokeStyle=L;g.globalAlpha=.28*s;g.lineWidth=2;g.beginPath();for(let i=0;i<6;i++){const q=Math.PI/6+i*Math.PI/3;g.lineTo(cx+Math.cos(q)*r*.72,cy+Math.sin(q)*r*.72)}g.closePath();g.stroke();g.globalAlpha=1}};
const clamp=n=>Math.max(0,Math.min(1,n)),out=t0=>{const step=t=>{if(run!=me)return;const p=(t-t0)/OUT;draw(k=>1-ease(clamp((p-k*.55)/.45)));if(p<1)requestAnimationFrame(step);else{c.style.display='none';run=null}};requestAnimationFrame(step)};
const swap=()=>{const m=me.mid;me.mid=null;m&&m();requestAnimationFrame(()=>requestAnimationFrame(out))};
if(!cover){draw(()=>1);return swap()}
const t0=performance.now(),step=t=>{if(run!=me)return;const p=Math.max(0,(t-t0)/IN);draw(k=>ease(clamp((p-k*.55)/.45)));if(p<1)requestAnimationFrame(step);else{draw(()=>1);swap()}};requestAnimationFrame(step);setTimeout(()=>{if(run==me&&me.mid)swap()},IN+500)}
addEventListener('pointerdown',e=>pt=[e.clientX,e.clientY,performance.now()],true);
const xy=el=>{if(pt&&performance.now()-pt[2]<900)return pt.slice(0,2);const r=el?.getBoundingClientRect?.();return r&&r.width?[r.x+r.width/2,r.y+r.height/2]:[innerWidth/2,innerHeight/2]};
let mine=false;document.addEventListener('click',e=>{const a=e.target.closest?.('a[href^="#/"]');if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button||calm.matches)return;const to=a.getAttribute('href');if(to==location.hash||same(to,location.hash||'#/home'))return;e.preventDefault();if(run?.mid){run.mid=()=>{mine=true;location.hash=to};return}const[x,y]=xy(a);play(x,y,()=>{mine=true;location.hash=to})});
let prev=location.hash;addEventListener('hashchange',()=>{const p=prev;prev=location.hash;if(mine){mine=false;return}if(calm.matches||document.hidden||same(location.hash||'#/home',p||'#/home')||run)return;play(...xy(),null,false)});
window.__hex=()=>({run:!!run,show:c.style.display});
})();

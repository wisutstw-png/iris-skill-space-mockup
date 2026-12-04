import base64,glob,os
out=[]
for f in sorted(glob.glob('video/loop-*.mp4')):
    n=os.path.basename(f)[5:-4]; out.append(f"get '{n if n.startswith('cut') else 'p-'+n}'(){{return L('{n}','{base64.b64encode(open(f,'rb').read()).decode()}')}}")
open('loops.js','w').write("window.LOOPS=(()=>{const C={},L=(k,b)=>C[k]??=URL.createObjectURL(new Blob([Uint8Array.from(atob(b),c=>c.charCodeAt(0))],{type:'video/mp4'}));return{"+','.join(out)+"}})();")

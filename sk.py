# six skill pictures: same head size, same crown line, clear space above. numbers = crown, chin on a 600px version
import numpy as np
from PIL import Image
H={1:(57,257),2:(60,278),3:(45,247),4:(75,272),5:(72,243),6:(43,240)}
for k,(t,b) in H.items():
    c=Image.open(f'art/sk{k}-clean.png').convert('RGBA'); s=245/(b-t)*600/c.width; c=c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
    a=np.asarray(c)[:,:,3]>100; x=np.where(a.any(0))[0]; o=Image.new('RGBA',(880,704)); o.paste(c,(int(440-(x[0]+x[-1])/2),int(95-t*245/(b-t))),c); o.save(f'img/sk{k}.png')

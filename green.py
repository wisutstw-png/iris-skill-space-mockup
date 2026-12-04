# start frames: green backdrop, magenta when someone wears green
import sys
from PIL import Image
PINK='profile project gap cut06 cut07'.split()
for n in sys.argv[1:]:
    c=Image.open(f'art/{n}-clean.png'); bg=(255,0,255) if n in PINK else (0,177,64); f=Image.new('RGB',(960,960),bg); w=960 if n in ('gap','project','verify') else 880; c=c.resize((w,w),Image.LANCZOS); f.paste(c,((960-w)//2,960-w),c); f.save(f'art/{n}-frame.png')

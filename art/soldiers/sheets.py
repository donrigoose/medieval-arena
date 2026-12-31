import subprocess,struct,time,sys
from PIL import Image,ImageFilter
import numpy as np
O='/home/claude/repo/medieval-arena-app/units/'
for u,n,px in(('spear',140,1.56),('archer',96,1.56),('knight',148,1.8)):
    t=time.time();subprocess.run(['./soldiers',u,'s.rgba',str(n),str(px)],check=True);d=open('s.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);im=Image.frombytes('RGBA',(w,h),d[8:]);im.save(u+'.png');im.save(O+f'aztec-{u}.webp',quality=88,method=6);print(u,round(time.time()-t),im.size,flush=True)

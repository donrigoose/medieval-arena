# Ming troop sheets, cards and icons. Run from a folder that holds the compiled soldiers program and look.py
import subprocess,struct,numpy as np,cv2,sys
from PIL import Image
from look import r
O='/home/claude/repo/medieval-arena-app/units/'
for u,n,px in(('spear',140,1.56),('archer',96,1.56),('knight',148,1.8)):
    if sys.argv[1:] and u not in sys.argv[1:]:continue # name a troop to redo only his sheet
    subprocess.run(['./soldiers','m-'+u,'s.rgba',str(n),str(px)],check=True);d=open('s.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);a=np.frombuffer(d[8:],np.uint8).reshape(h,w,4).astype(np.float32).copy()
    body=a[...,:3].sum(2)>0;al=a[...,3];sh=np.where(body,0,al);out=al.copy();g=lambda q:cv2.GaussianBlur(q,(0,0),1.5,borderType=cv2.BORDER_CONSTANT)
    for y in range(0,h,n): # soften the ground shadows
        for x in range(0,w,n): s=sh[y:y+n,x:x+n];b=body[y:y+n,x:x+n].astype(np.float32);v=g(s)/np.maximum(g(1-b),.25);o=out[y:y+n,x:x+n];o[b==0]=v[b==0]
    a[...,3]=np.clip(out,0,255);Image.fromarray(a.astype(np.uint8)).save(O+f'ming-{u}.webp',quality=88,method=6)
if sys.argv[1:]:sys.exit()
cards=Image.new('RGBA',(780,260))
for i,(u,f,d,px,ox,oy) in enumerate((('archer',6,1,7.0,.42,.90),('spear',0,2,7.3,.46,.90),('knight',5,1,5.2,.42,.86))):cards.alpha_composite(r('m-'+u,260,px,f,d,ox,oy,0,3),(i*260,0))
cards.save(O+'ming-cards.webp',quality=90,method=6)
old=Image.open(O+'icons.webp').convert('RGBA');ic=old.copy();ic.paste((0,0,0,0),(240,0,480,240));ic.alpha_composite(r('icon-pudao',240,8.8,0,0,.5,.5,0,3),(240,0));ic.save(O+'ming-icons.webp',quality=90,method=6)

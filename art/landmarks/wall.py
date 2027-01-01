# Renders the Great Wall round the Ming camp in slices. Run from a folder that holds the compiled landmarks program
import subprocess,struct,numpy as np,cv2,sys
from PIL import Image
U='/home/claude/repo/medieval-arena-app/';PX=float(sys.argv[1]) if len(sys.argv)>1 else 2.4;SS=sys.argv[2] if len(sys.argv)>2 else '3'
assert abs(110*PX-round(110*PX))<1e-6 # or the slices drift sideways
for t,(y0,y1) in ((0,(-70,310)),(1,(-310,70))): # screen rows, measured down from the base
    rows=[]
    for x in range(-770,770,110):
        subprocess.run(['./landmarks',f'wall{t}',str(x),str(y0),str(x+110),str(y1),str(PX),SS],check=True);d=open(f'wall{t}.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);rows.append(np.frombuffer(d[8:],np.uint8).reshape(h,w,4))
    a=np.hstack(rows).astype(np.float32);h,w=a.shape[:2]
    al=a[...,3]
    sh=(a[...,:3].sum(2)<200)&(al<150);g=lambda v:cv2.GaussianBlur(v,(0,0),2.6);mm=np.maximum(sh.astype(np.float32),al<1);soft=g(np.where(mm>0,al,0))/np.maximum(g(mm.astype(np.float32)),.2);al=np.where(mm>0,soft,al);a[...,:3][mm>0]=np.array([18,24,10])
    a[...,3]=al;Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(U+f'units/ming-wall{t}.webp',quality=86,method=6);print(t,w,h)

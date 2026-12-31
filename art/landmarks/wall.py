# Renders the Great Wall behind the Ming base in slices and hides its two ends among the trees. Run from a folder that holds the compiled landmarks program
import subprocess,struct,numpy as np,cv2,sys
from PIL import Image
U='/home/claude/repo/medieval-arena-app/';PX=float(sys.argv[1]) if len(sys.argv)>1 else 2.4;SS=sys.argv[2] if len(sys.argv)>2 else '3'
assert abs(110*PX-round(110*PX))<1e-6 # or the slices drift sideways
M=np.asarray(Image.open(U+'battlefield.webp').convert('RGB')).astype(np.float32);q=M.shape[1]/2240
for t,(y0,y1) in ((0,(-70,250)),(1,(-250,70))): # screen rows, measured down from the base
    rows=[]
    for x in range(-880,880,110):
        subprocess.run(['./landmarks',f'wall{t}',str(x),str(y0),str(x+110),str(y1),str(PX),SS],check=True);d=open(f'wall{t}.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);rows.append(np.frombuffer(d[8:],np.uint8).reshape(h,w,4))
    a=np.hstack(rows).astype(np.float32);h,w=a.shape[:2]
    # the trees standing in front of the wall's ends
    by=170 if t else 2230;xs=(np.arange(w)/PX-880+1000+120)*q;ys=(np.arange(h)/PX+y0+by+120)*q;gx,gy=np.meshgrid(xs.astype(np.float32),ys.astype(np.float32))
    m=cv2.remap(M,gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);lum=m.mean(2);sd=lambda v,s:cv2.GaussianBlur(v,(0,0),s)
    mean=sd(lum,7);dev=np.sqrt(np.maximum(sd(lum*lum,7)-mean*mean,0));tree=np.clip((dev-13)/7,0,1)*np.clip((118-mean)/22,0,1);tree=np.clip(sd(cv2.morphologyEx(tree.astype(np.float32),cv2.MORPH_CLOSE,np.ones((47,47))),2.2)*3-1,0,1)
    X=np.abs(np.arange(w)/PX-880);end=np.clip((X-722)/10,0,1)[None,:];far=np.clip((X-(714 if t else 812))/(4 if t else 14),0,1)[None,:] # only the ends go in among the trees; the last stretch fades out altogether
    cut=np.maximum(tree*end,far);al=a[...,3]
    sh=(a[...,:3].sum(2)<200)&(al<150);g=lambda v:cv2.GaussianBlur(v,(0,0),2.6);mm=np.maximum(sh.astype(np.float32),al<1);soft=g(np.where(mm>0,al,0))/np.maximum(g(mm.astype(np.float32)),.2);al=np.where(mm>0,soft,al);a[...,:3][mm>0]=np.array([18,24,10])
    # the fort's picture is laid over this one and brings its own ground shadow; take that out in advance so the wall isn't darkened twice
    b=Image.open(U+'units/base-ming.webp').convert('RGBA').resize((round(205*1.75*PX),round(190*1.75*PX)),3);b=np.asarray(b).astype(np.float32);bx=round((880-75*1.75)*PX);by0=round((-115*1.75-y0)*PX);S=np.zeros((h,w),np.float32);u0=max(0,by0);u1=min(h,by0+b.shape[0]);v=b[u0-by0:u1-by0];S[u0:u1,bx:bx+b.shape[1]]=np.where(v[...,:3].max(2)<70,v[...,3],0)/255
    on=(al>250)&(np.arange(w)/PX-880>96)[None,:];k=np.clip(S,0,.8)[...,None];a[...,:3]=np.where(on[...,None],np.clip((a[...,:3]-k*np.array([18,24,10]))/(1-k),0,255),a[...,:3])
    a[...,3]=al*(1-cut);Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(U+f'units/ming-wall{t}.webp',quality=86,method=6);print(t,w,h)

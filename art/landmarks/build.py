# Compiles landmarks.cpp, renders the four home bases and saves units/base-<kingdom>.webp. Run from an empty work folder
import sys,subprocess,struct,os,numpy as np,cv2
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));out=here+'/../../medieval-arena-app/units/'
subprocess.run(['g++','-O3','-march=native','-ffast-math','-fopenmp',here+'/landmarks.cpp','-o','landmarks'],check=True,stderr=subprocess.DEVNULL)
only=sys.argv[1:]
for k in('french','english','scottish','aztec','ming'):
  for dm in(0,1,2): # whole, tower at half strength, tower off. 4.4 pixels to a unit (France is drawn larger, so 5.7). The picture runs from -75 to 130 across and from -115 to 75 down
    if only and f'{k}{dm}' not in only and k not in only: continue
    subprocess.run(['./landmarks',k,'-75','-115','130','75','5.7' if k=='french' else '4.4','3',str(dm)],check=True)
    d=open(k+'.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);a=np.frombuffer(d[8:],np.uint8).reshape(h,w,4).astype(np.float32)
    al=a[...,3];sh=(a[...,:3].sum(2)<200)&(al<150);g=lambda q:cv2.GaussianBlur(q,(0,0),4.4)
    m=sh.astype(np.float32);empty=(al<1);m=np.maximum(m,empty);soft=g(np.where(m>0,al,0))/np.maximum(g(m),.2)
    a[...,3]=np.where(m>0,soft,al);y,x=np.mgrid[0:h,0:w];edge=np.clip(np.minimum.reduce([x,y,w-1-x,h-1-y])/14,0,1);a[...,3]*=edge
    a[...,:3][m>0]=np.array([18,24,10])
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out+f'base-{k}{dm or ""}.webp',quality=88,method=6)

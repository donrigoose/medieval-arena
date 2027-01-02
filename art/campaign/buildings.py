# Renders the buildings of the campaign maps to units/campaign/<name>.webp, 4 pixels to a unit. Run from an empty work folder
import sys,subprocess,struct,os,json,numpy as np,cv2
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));out=here+'/../../medieval-arena-app/campaign/';os.makedirs(out,exist_ok=True)
subprocess.run(['g++','-O3','-march=native','-ffast-math','-fopenmp',here+'/../landmarks/landmarks.cpp','-o','landmarks'],check=True,stderr=subprocess.DEVNULL)
BOX=dict(chinon=(-118,-118,212,92),towngate=(-144,-62,196,58),abbey=(-68,-88,112,66),bridge=(-48,-98,66,98)) # x0 y0 x1 y1 on the map: left, top, right, bottom of the picture
for k,(x0,y0,x1,y1) in BOX.items():
    if sys.argv[1:] and k not in sys.argv[1:]:continue
    subprocess.run(['./landmarks',k,*map(str,(x0,y0,x1,y1)),'4','3','0'],check=True)
    d=open(k+'.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);a=np.frombuffer(d[8:],np.uint8).reshape(h,w,4).astype(np.float32)
    al=a[...,3];sh=(a[...,:3].sum(2)<200)&(al<150);g=lambda q:cv2.GaussianBlur(q,(0,0),4.);m=np.maximum(sh.astype(np.float32),(al<1));soft=g(np.where(m>0,al,0))/np.maximum(g(m),.2)
    a[...,3]=np.where(m>0,soft,al);a[...,:3][m>0]=np.array([18,24,10]);Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out+k+'.webp',quality=86,method=6)
json.dump(BOX,open('boxes.json','w'))

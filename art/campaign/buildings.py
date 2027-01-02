# Renders the buildings of the campaign maps to units/campaign/<name>.webp, 4 pixels to a unit. Run from an empty work folder
import sys,subprocess,struct,os,json,numpy as np,cv2
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));out=here+'/../../medieval-arena-app/campaign/';os.makedirs(out,exist_ok=True)
subprocess.run(['g++','-O3','-march=native','-ffast-math','-fopenmp',here+'/../landmarks/landmarks.cpp','-o','landmarks'],check=True,stderr=subprocess.DEVNULL)
BOX=dict(abbey=(-68,-88,112,66),bridge=(-48,-98,66,98),tourelles=(-132,-112,214,66),tourelles1=(-132,-92,214,66),outwork=(-262,-152,300,152),outwork1=(-262,-152,300,152),longbridge=(-48,-215,72,215)) # x0 y0 x1 y1 on the map: left, top, right, bottom of the picture
for k,(x0,y0,x1,y1) in BOX.items():
    if sys.argv[1:] and k not in sys.argv[1:]:continue
    subprocess.run(['./landmarks',k,*map(str,(x0,y0,x1,y1)),'4','3','0'],check=True)
    d=open(k+'.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);a=np.frombuffer(d[8:],np.uint8).reshape(h,w,4).astype(np.float32)
    al=a[...,3];sh=(a[...,:3].sum(2)<200)&(al<150);g=lambda q:cv2.GaussianBlur(q,(0,0),4.);m=np.maximum(sh.astype(np.float32),(al<1));soft=g(np.where(m>0,al,0))/np.maximum(g(m),.2)
    a[...,3]=np.where(m>0,soft,al);a[...,:3][m>0]=np.array([18,24,10]);Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out+k+'.webp',quality=86,method=6)
def strip(k,x0,y0,x1,y1,step): # a whole city, a slice at a time, 2.25 pixels to a unit
    P=[]
    for x in range(x0,x1,step):
        subprocess.run(['./landmarks',k,str(x),str(y0),str(x+step),str(y1),'2.25','2','0'],check=True);d=open(k+'.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);P.append(np.frombuffer(d[8:],np.uint8).reshape(h,w,4));print(x,flush=True)
    a=np.hstack(P).astype(np.float32);al=a[...,3];sh=(a[...,:3].sum(2)<200)&(al<150);g=lambda q:cv2.GaussianBlur(q,(0,0),2.6);m=np.maximum(sh.astype(np.float32),(al<1));soft=g(np.where(m>0,al,0))/np.maximum(g(m),.2)
    a[...,3]=np.where(m>0,soft,al);a[...,:3][m>0]=np.array([18,24,10]);Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out+k+'.webp',quality=86,method=6)
if not sys.argv[1:] or 'city' in sys.argv[1:]:strip('city',-440,-330,560,300,100)
if not sys.argv[1:] or 'orleans' in sys.argv[1:]:strip('orleans',-920,-330,920,70,160)
json.dump(BOX,open('boxes.json','w'))

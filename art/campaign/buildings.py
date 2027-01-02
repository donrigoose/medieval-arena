# Renders the buildings of the campaign maps to units/campaign/<name>.webp, 4 pixels to a unit. Run from an empty work folder
import sys,subprocess,struct,os,json,numpy as np,cv2
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));out=here+'/../../medieval-arena-app/campaign/';os.makedirs(out,exist_ok=True)
subprocess.run(['g++','-O3','-march=native','-ffast-math','-fopenmp',here+'/../landmarks/landmarks.cpp','-o','landmarks'],check=True,stderr=subprocess.DEVNULL)
BOX=dict(abbey=(-68,-88,112,66),bridge=(-48,-98,66,98),tourelles=(-132,-112,214,66),tourelles1=(-132,-92,214,66),longbridge=(-48,-230,72,230),patay=(-262,-190,300,70),**{f'stake{v}{f}':(-52,-44,56,16) for v in range(4) for f in range(6)},**{f'stag{i}':(-24,-48,44,16) for i in range(4)}) # x0 y0 x1 y1 on the map: left, top, right, bottom of the picture
for k,(x0,y0,x1,y1) in BOX.items():
    if sys.argv[1:] and k not in sys.argv[1:]:continue
    subprocess.run(['./landmarks',k,*map(str,(x0,y0,x1,y1)),'4','3','0'],check=True)
    d=open(k+'.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);a=np.frombuffer(d[8:],np.uint8).reshape(h,w,4).astype(np.float32)
    al=a[...,3];sh=(a[...,:3].sum(2)<200)&(al<150);g=lambda q:cv2.GaussianBlur(q,(0,0),4.);m=np.maximum(sh.astype(np.float32),(al<1));soft=g(np.where(m>0,al,0))/np.maximum(g(m),.2)
    a[...,3]=np.where(m>0,soft,al);a[...,:3][m>0]=np.array([18,24,10]);Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out+k+'.webp',quality=86,method=6)
def strip(k,x0,y0,x1,y1,step,z=2.25): # a whole city, a slice at a time, 2.25 pixels to a unit
    P=[]
    for x in range(x0,x1,step):
        subprocess.run(['./landmarks',k,str(x),str(y0),str(x+step),str(y1),str(z),'2','0'],check=True);d=open(k+'.rgba','rb').read();w,h=struct.unpack('ii',d[:8]);P.append(np.frombuffer(d[8:],np.uint8).reshape(h,w,4));print(x,flush=True)
    a=np.hstack(P).astype(np.float32);al=a[...,3];sh=(a[...,:3].sum(2)<200)&(al<150);g=lambda q:cv2.GaussianBlur(q,(0,0),2.6);m=np.maximum(sh.astype(np.float32),(al<1));soft=g(np.where(m>0,al,0))/np.maximum(g(m),.2)
    a[...,3]=np.where(m>0,soft,al);a[...,:3][m>0]=np.array([18,24,10]);Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out+k+'.webp',quality=86,method=6)
if not sys.argv[1:] or 'city' in sys.argv[1:]:strip('city',-440,-330,560,300,100)
if not sys.argv[1:] or 'orleans' in sys.argv[1:]:strip('orleans',-920,-330,920,70,160)
if not sys.argv[1:] or 'reims' in sys.argv[1:]:strip('reims',-920,-330,920,70,160)
for k in('troyes','chalons'):
    if not sys.argv[1:] or k in sys.argv[1:]:strip(k,-222,-200,278,160,125,3)
for k in('outwork','outwork1','outwork2'):
    if not sys.argv[1:] or k in sys.argv[1:]:strip(k,-262,-152,302,158,94,3)
json.dump(BOX,open('boxes.json','w'))
for K,cut in(('orleans',40),('reims',130)): # the roofs of Orléans go on to the top of the map: the eastern half of the city laid again behind itself, further and further back
    if sys.argv[1:] and K not in sys.argv[1:] and 'roofs' not in sys.argv[1:]:continue
    a=Image.open(out+K+'.webp').convert('RGBA');Z=2.25;w,h=a.size
    if h<1000:
        add=int(240*Z);new=Image.new('RGBA',(w,h+add));band=a.crop((w//2+int(cut*Z),0,w,int((330-52)*Z)));tile=Image.new('RGBA',(band.width*2,band.height));tile.paste(band,(0,0));tile.paste(band.transpose(Image.FLIP_LEFT_RIGHT),(band.width,0))
        for i,up in enumerate((400,270,135)):
            off=(i*731+300)%tile.width
            for x in range(-off,w,tile.width):l=Image.new('RGBA',new.size);l.paste(tile,(x,add-int(up*Z)));new=Image.alpha_composite(new,l)
        l=Image.new('RGBA',new.size);l.paste(a,(0,add));Image.alpha_composite(new,l).save(out+K+'.webp',quality=84,method=6)
if not sys.argv[1:] or 'stakes' in sys.argv[1:]: # all steps of all stakes in one picture: a row for each stake, 108 x 60 units to a cell, 3 pixels to a unit
    Z=Image.new('RGBA',(324*6,180*4))
    for v in range(4):
        for f in range(6):a=Image.open(out+f'stake{v}{f}.webp').convert('RGBA').resize((324,180),Image.LANCZOS);Z.paste(a,(324*f,180*v));os.remove(out+f'stake{v}{f}.webp')
    Z.save(out+'stakes.webp',quality=88,method=6)

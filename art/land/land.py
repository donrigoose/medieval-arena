# Paints the whole battlefield in the view of the castles: 45 degrees from the south. Replaces art/ridge (seen from straight above) and art/camps/ground.py.
# Run from a folder that holds the compiled trees and cliff programs:  land.py clean-map.webp OUTFOLDER
# Writes battlefield.webp, units/camp-ground0.webp and 1 (the ground behind each base) and units/trees.webp (the trees men walk among), and trees.json with their places
import sys,subprocess,json,os,numpy as np,cv2
from PIL import Image
from scipy.spatial import cKDTree
from scipy.interpolate import splprep,splev
HERE=os.path.dirname(os.path.abspath(__file__));SRC,OUT=sys.argv[1:3];sys.path.insert(0,HERE+'/../ridge')
code=open(HERE+'/../ridge/ridge.py').read().split('# ---- crags')[0];sys.argv=['ridge.py',SRC,'-','raised'];exec(code) # clean grass and footpaths -> S
f32=np.float32;TOP=-190;BOT=2590;HC=int((BOT-TOP)*q)
sm_=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
# ---- one field of grass, also where the forest will stand
Y,X=np.mgrid[0:HC,0:WW].astype(f32);xu=X/q-E;yu=Y/q+TOP
mx=np.where(xu<74,148-xu,np.where(xu>1962,3924-xu,xu));my=np.where(yu<56,112-yu,np.where(yu>2346,4692-yu,yu))
C=cv2.remap(S.astype(f32),((mx+E)*q).astype(f32),((my+E)*q).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);C=C.astype(f32)
for side in(0,1): # the strip along the forest: grass from another part of the field, worked in with a ragged edge, so nothing shows twice
    e=(74-xu if side==0 else xu-1962)+6+noise(HC,WW,12)*5;k=sm_(e/16)[...,None];sy=np.where(yu>1900,my-330,my+330);mx2=np.where(side==0,148-xu,3924-xu);D=cv2.remap(S.astype(f32),((mx2+E)*q).astype(f32),((sy+E)*q).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);C=C*(1-k)+D*k
del D,k,e
for a,b in((-190,62),(2338,2590)): # no second dirt patch behind the bases
    i,j=int((a-TOP)*q),int((b-TOP)*q);D=np.roll(C[i:j],int(430*q),1);e=np.abs(xu[i:j]-1000)+noise(j-i,WW,16)*16;v=(62-yu[i:j]) if a<0 else (yu[i:j]-2338);k=(sm_(( 235-e)/60)*sm_((v+noise(j-i,WW,14)*5)/16))[...,None];C[i:j]=C[i:j]*(1-k)+D*k
del mx,my,X,Y
px=lambda x:(x+E)*q
py=lambda y:(y-TOP)*q
sm=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
# ---- the raised ground. Height 0 is the field and the top of the shelf; outside the cliff the ground lies lower and climbs back slowly
def shelf(t):
    res=1/3;x0,x1,y0,y1=(-130,800,620,1640) if not t else (1200,2130,760,1780);w,h=int((x1-x0)/res),int((y1-y0)/res);rg=np.random.default_rng(60+t);yy,xx=np.mgrid[0:h,0:w].astype(f32);X=xx*res+x0;Y=yy*res+y0;u=1/res
    nz=lambda s_:noise(h,w,s_*u/3,rg).astype(f32)
    c=np.array(LAY['edge'],float);tk,_=splprep([c[:,0],c[:,1]],s=0);p=np.stack(splev(np.linspace(0,1,900),tk),1);ln=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];LN=ln[-1];tg=np.gradient(p,axis=0);tg/=np.hypot(*tg.T)[:,None];o=np.stack([tg[:,1],-tg[:,0]],1)
    U,V=(2000-X,2400-Y) if t else (X,Y);d_,i=cKDTree(p).query(np.stack([U.ravel(),V.ravel()],1).astype(f32),workers=2);sg=(U.ravel()-p[i,0])*o[i,0]+(V.ravel()-p[i,1])*o[i,1];d=(np.sign(sg)*d_).reshape(h,w).astype(f32);s=ln[i].reshape(h,w).astype(f32)
    from scipy.ndimage import gaussian_filter1d as G1;sv=G1(o[:,1],55,mode='nearest')*(-1 if t else 1);south=sv[i].reshape(h,w).astype(f32) # 1 where the face looks at us, -1 where it looks away
    a=np.arange(0,LN+1);rr=np.random.default_rng(5);one=lambda g:(lambda n:(n-n.mean())/n.std())(G(rr.standard_normal(len(a)),g));I=lambda v:np.interp(s,a,v).astype(f32)
    r0,r1=[ln[np.where((p[:,1]>v)&(p[:,0]>500))[0][0]] for v in LAY['slope']];soft=(sm((s-r0+40)/60)*sm((r1+40-s)/60)).astype(f32);end=sm((LN-4-s)/150).astype(f32);hard=1-soft
    face=np.clip(south,0,1);back=np.clip(-south,0,1)
    rim=26-13*face+20*back;foot=60-25*face+4*back # how wide the rocky top is, and how far out the cliff ends
    d=d+(I(one(40))*5+I(one(13))*3.5+nz(8)*1.3)*hard
    drop=46*end;tall=(15+17*back+I(one(17))*6+I(one(6))*3)*end*hard;tall=np.clip(tall,0,99)
    n=int(LN*240/130);sp=np.stack([rg.uniform(0,LN,n),rg.uniform(-60,150,n)],1);_,j=cKDTree(sp).query(np.stack([(s+nz(8)*2).ravel(),(d+nz(8)*2).ravel()],1),workers=2);bt=rg.uniform(-1,1,n)[j].reshape(h,w).astype(f32);gs,gd=(rg.normal(0,.28,n)[j]*(s.ravel()-sp[j,0])).reshape(h,w),(rg.normal(0,.28,n)[j]*(d.ravel()-sp[j,1])).reshape(h,w)
    block=(bt*5.5+np.clip(gs+gd,-6,6)).astype(f32)
    up=sm(d/7)*(1-sm((d-rim*.8)/(rim*.35)));down=sm((d-rim*.9)/np.maximum(foot-rim*.9,6));led=np.clip(down,0,1)*2+nz(10)*.10;down=.35*down+.65*(np.floor(led)+sm((led%1-.15)/.5))/2;down=np.clip(down,0,1)*(d>rim*.85)
    slope=sm((d+30)/135);low=down*hard+slope*soft;reach=np.where(d>0,1-sm((d-foot-20)/190),1);H=up*np.maximum(tall+block*.8*end*hard,1.5*hard*end)-low*drop*reach
    band=sm((d+1)/4)*(1-sm((d-foot+2)/10))*hard*sm(end*4);H+=band*(1-up)*block*.55*end
    for _ in range(70): # fallen stones
        ss=rg.uniform(0,LN-40);m=int(np.searchsorted(ln,ss));ff=float(np.interp(ss,ln,np.clip(o[:,1]*(-1 if t else 1),-1,1)));off=rg.uniform(0,20)+(36 if ff>.5 else 60);bx,by=p[m]+o[m]*off;rad=rg.uniform(1.6,6)
        if r0-25<ss<r1+25:continue
        if t:bx,by=2000-bx,2400-by
        a0,a1,b0,b1=[int(v) for v in((bx-9-x0)*u,(bx+9-x0)*u,(by-9-y0)*u,(by+9-y0)*u)]
        if a0<0 or b0<0 or a1>=w or b1>=h:continue
        sl=(slice(b0,b1),slice(a0,a1));dd=rad-np.hypot(X[sl]-bx,(Y[sl]-by)*1.1)+nz(4)[sl]*.6;z=np.sqrt(np.clip(dd,0,9))*2.9;H[sl]+=np.where(dd>0,z,0);band[sl]=np.maximum(band[sl],np.clip(dd*1.6,0,1))
    far=sm((d-foot-6)/22)+sm((-d-6)/22);far=np.where(d>foot,far,far*(d<0));Hs=G(H,9);H=(G(H,.9)*(1-far)+Hs*far).astype(f32);hol=np.clip((G(H,11)-H)/15,0,.8).astype(f32)
    with open('c.in','wb') as f:np.array([w,h,x0,y0,res],f32).tofile(f);[v.astype(f32).tofile(f) for v in(H,band,bt,hol)]
    k=q*2;X0,X1=max(-E,x0),min(2120,x1);W_,H_=int((X1-X0)*k),int((y1-y0-60)*k);subprocess.run(['./cliff','c.in','c.out',*map(str,(X0,y0+30,W_,H_,k))],check=True);r=np.fromfile('c.out',f32).reshape(H_,W_,7)
    worn=(soft*sm((d+28)/20)*(1-sm((d-95)/25))*np.clip(.30+nz(20)*.22,0,.6)).astype(f32);gx,gy=r[...,4],r[...,5];wn=cv2.remap(worn,(gx-x0)*u,(gy-y0)*u,cv2.INTER_LINEAR)[...,None]
    g=cv2.remap(C.astype(f32),px(gx),py(gy),cv2.INTER_LINEAR);g=g*(1-wn)+np.array([150,131,98],f32)*wn;al=r[...,3:4];out=np.clip(g*r[...,6:7]*(1-al)+r[...,:3]*al,0,255);out=cv2.resize(out,(W_//2,H_//2),interpolation=cv2.INTER_AREA)
    a,b=int(round(px(X0))),int(round(py(y0+30)));hh,ww=out.shape[:2];yy,xx=np.mgrid[0:hh,0:ww];k=np.clip(np.minimum.reduce([yy,hh-1-yy,xx+(0 if t else 999),ww-1-xx+(999 if t else 0)])/36,0,1)[...,None];C[b:b+hh,a:a+ww]=C[b:b+hh,a:a+ww]*(1-k)+out*k
for t in(0,1):shelf(t)
# ---- more land past both camps, for phones with a camera in the screen and for the strip behind the squad buttons
PAD=180;C=np.pad(C,((int(PAD*q),int(PAD*q)),(0,0),(0,0)),mode='reflect');TOP-=PAD;BOT+=PAD;HC=C.shape[0]
# ---- trees
KIND=[('oak1',1,0,96,62,0),('oak2',2,0,104,58,.35),('oak3',3,0,90,64,-.2),('oak4',4,0,110,60,.15),('oak5',5,0,80,52,.45),('oak6',6,0,98,66,-.35),('oak7',7,0,92,54,.1),('oak8',21,0,100,60,-.1),('spruce1',8,1,118,45,0),('spruce2',9,1,98,39,.3),('spruce3',31,1,84,36,.1),('bush1',11,2,18,27,.2),('bush2',12,2,14,23,-.2),('bush3',13,2,22,32,.4)]
T={}
for k in KIND:
    subprocess.run(['./trees',*map(str,k),'4'],check=True);d=open(k[0]+'.rgba','rb').read();w,h,ax,ay=np.frombuffer(d[:16],f32);w,h=int(w),int(h);T[k[0]]=(np.frombuffer(d[16:],np.uint8).reshape(h,w,4).astype(f32),np.frombuffer(open(k[0]+'.sh','rb').read()[16:],np.uint8).reshape(h,w).astype(f32)/255,float(ax),float(ay))
rt=np.random.default_rng(77);oaks=[k[0] for k in KIND if k[2]==0];fir=[k[0] for k in KIND if k[2]==1];bush=[k[0] for k in KIND if k[2]==2];L=[];wav=lambda v,a:9*np.sin(v/61+a)+6*np.sin(v/23+a*2)+4*np.sin(v/11+a*3)
def inside(x,y): # is this forest floor?
    return x<-8+wav(y,1) or x>2006+wav(y,2) or ((x<322+wav(y,3)*.6 or x>1678+wav(y,4)*.6) and (y<4+wav(x,5) or y>2462+wav(x,6)))
pts=[]
for _ in range(60000):
    x,y=rt.uniform(-150,2150),rt.uniform(-195,2700)
    if inside(x,y) and (not pts or min((x-a)**2+((y-b)*.80)**2 for a,b in pts)>35**2):pts.append((x,y))
for x,y in pts:
    edge=not all(inside(x+a,y+b) for a,b in((26,0),(-26,0),(0,26),(0,-26)));kind=rt.choice(fir) if rt.random()<(.10+.22*(np.sin(x/170+1)*np.sin(y/210)>.35)) else rt.choice(oaks);L.append((x,y,kind,rt.uniform(.74,.98) if edge else rt.uniform(.88,1.12)))
    if edge and rt.random()<.55:L.append((x+rt.uniform(-20,20),y+rt.uniform(4,16),rt.choice(bush),rt.uniform(.7,1.1)))
# a wood closes off the view behind each camp
rb=np.random.default_rng(91);far=[]
for _ in range(50000):
    x,y=rb.uniform(-150,2150),rb.uniform(TOP-5,BOT+100);back=y<-132+wav(x,7)*1.4 or y>2648+wav(x,8)*1.4
    if not(back or (inside(x,y) and not -195<y<2700)):continue
    if min((x-a)**2+((y-b)*.80)**2 for a,b in pts+far)>35**2:far.append((x,y));L.append((x,y,rb.choice(fir) if rb.random()<.2 else rb.choice(oaks),rb.uniform(.82,1.08)))
# the wooded climb: these stand in the game itself, so men pass in front of them and behind them
CLIMB=[(560,1004,'oak5',.74),(604,990,'spruce2',.80),(652,1002,'oak7',.72),(688,1030,'spruce3',.86),(574,1046,'spruce3',.90),(628,1040,'oak3',.68),(664,1066,'oak5',.80),(702,1080,'oak8',.66),(560,1088,'oak7',.74),(606,1090,'spruce1',.68),(646,1112,'oak4',.64),(690,1124,'spruce2',.78),(584,1130,'oak5',.70)]
BUSH=[(540,1024,'bush2',.8),(720,1052,'bush1',.9),(622,1134,'bush3',.7),(526,1100,'bush1',.8),(716,1136,'bush2',.9),(200,690,'bush1',1),(226,700,'bush2',.8),(440,735,'bush3',.8),(665,870,'bush1',1),(690,890,'bush2',.8),(712,1230,'bush3',.8),(330,850,'bush2',.9),(352,858,'bush1',.7),(500,950,'bush1',.8),(560,1215,'bush2',.8),(655,1400,'bush3',.8),(540,1520,'bush1',.9),(120,890,'bush2',.9)]
turn=lambda l:[(2000-x,2400-y,k,z) for x,y,k,z in l];CL=CLIMB+turn(CLIMB);ALL=L+BUSH+turn(BUSH)
def patch(k,z,alpha): # size on the map
    w,h=max(2,int(round(alpha.shape[1]*z*q/4))),max(2,int(round(alpha.shape[0]*z*q/4)));return w,h
def put(A,img,x,y): # where it lands on the canvas
    a,b=int(round(x)),int(round(y));h,w=img.shape[:2];x0,y0,x1,y1=max(0,a),max(0,b),min(A.shape[1],a+w),min(A.shape[0],b+h);return None if x1<=x0 or y1<=y0 else ((slice(y0,y1),slice(x0,x1)),(slice(y0-b,y1-b),slice(x0-a,x1-a)))
SH=np.zeros((HC,WW),f32);FL=np.zeros((HC,WW),f32)
for x,y,k,z in ALL+CL:
    I_,s_,ax,ay=T[k];w,h=patch(k,z,s_);s2=cv2.resize(s_,(w,h),interpolation=cv2.INTER_AREA);r=put(SH,s2,px(x+ax*z),py(y+ay*z))
    if r:SH[r[0]]=np.maximum(SH[r[0]],s2[r[1]])
    cv2.circle(FL,(int(px(x)),int(py(y))),int((7 if k.startswith('bush') else 15)*z*q),1,-1)
SH=G(SH,1.5)[...,None];FL=G(FL,6)[...,None];C=C*(1-SH*np.array([.50,.46,.44],f32))*(1-.34*FL)
for x,y,k,z in sorted(ALL,key=lambda v:v[1]):
    I_,s_,ax,ay=T[k];w,h=patch(k,z,s_);a=I_[...,3:4]/255;im=cv2.resize(np.dstack([I_[...,:3]*a,a]),(w,h),interpolation=cv2.INTER_AREA);r=put(C,im,px(x+ax*z),py(y+ay*z))
    if r:v=im[r[1]];tint=.86+.30*((x*7.3+y*3.1)%1);C[r[0]]=C[r[0]]*(1-v[...,3:4])+v[...,:3]*tint
Image.fromarray(np.clip(C[int((-E-TOP)*q):int((-E-TOP)*q)+HH],0,255).astype(np.uint8)).save(OUT+'/battlefield.webp',quality=88,method=6)
# ---- the ground behind the bases, trampled inside the camps
src=open(HERE+'/../camps/ground.py').read();LANES=eval(src.split('LANES=')[1].split('\n')[0]);SPOTS=eval(src.split('SPOTS=')[1].split('\n')[0]);R=np.random.default_rng(4);exec('def worn'+src.split('def worn')[1].split('\ndef ')[0])
h=int((300+PAD)*q)
for t in(0,1):
    Y0=-190-PAD if t else 2290;b=int((Y0-TOP)*q);A=C[b:b+h].copy();Yv,Xv=np.mgrid[0:h,0:WW].astype(f32);yv=Yv/q+Y0;xv=Xv/q-E;back=(42-yv) if t else (yv-2358);m=worn(yv,2000-xv if t else xv,back);n=noise(h,WW,26)*.5+noise(h,WW,9)*.35+noise(h,WW,3)*.25
    m=np.clip(m*1.15+n*.24*np.minimum(1,m*3)-.1,0,1)*np.clip((back+6)/22,0,1)*np.clip((xv-385)/25,0,1)*np.clip((1615-xv)/25,0,1);lum=A.mean(2);m=G(m,2)[...,None];fine=(lum-G(lum,7))[...,None];tone=(G(lum,14)/118)[...,None]
    dirt=np.array([158,131,96],f32)*np.clip(tone,.55,1.12)*(1+.055*noise(h,WW,20)[...,None]+.05*noise(h,WW,2)[...,None])+fine*.55;A=A*(1-m*.86)+dirt*m*.86;st=(noise(h,WW,1.1)>2.2)*(m[...,0]>.5);A[st]=A[st]*.6+np.array([208,184,118])*.4
    al=np.ones((h,WW),f32);f=int(12*q);r=np.linspace(0,1,f)[:,None]
    if t:al[-f:]=r[::-1]
    else:al[:f]=r
    Image.fromarray(np.dstack([np.clip(A,0,255),al*255]).astype(np.uint8),'RGBA').save(OUT+f'/units/camp-ground{t}.webp',quality=82,method=6)
# ---- the trees of the climb, as pictures: 3 pixels to a unit
pos={};im=[];x=0;mh=0
for k in sorted({c[2] for c in CLIMB}):
    I_,_,ax,ay=T[k];a=I_[...,3];yy,xx=np.where(a>5);x0,x1,y0,y1=xx.min(),xx.max()+1,yy.min(),yy.max()+1;p=Image.fromarray(I_[y0:y1,x0:x1].astype(np.uint8),'RGBA');p=p.resize((p.width*3//4,p.height*3//4),Image.LANCZOS);pos[k]=[x,0,p.width,p.height,round((ax+x0/4)*3),round((ay+y0/4)*3)];im.append(p);x+=p.width+2;mh=max(mh,p.height)
Z=Image.new('RGBA',(x,mh));[Z.paste(p,(pos[k][0],0)) for p,k in zip(im,sorted(pos))];Z.save(OUT+'/units/trees.webp',quality=86,method=6);json.dump({'TREE':pos,'CLIMB':CLIMB},open('trees.json','w'));print(Z.size,len(L),'trees')

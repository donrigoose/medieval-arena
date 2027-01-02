# Paints a campaign map: paint.py <level>. Run from the folder with the rendered trees (see art/land). Same light and view as the battlefield
# Writes campaign/<level>-land.webp (1.25 pixels to a unit, from x -120, y -400 to x w+120, y h+300) and prints what the game needs to know
import sys,os,json,numpy as np,cv2
from PIL import Image
from scipy.spatial import cKDTree
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);from levels import LEVELS
name=sys.argv[1];L=LEVELS[name];f32=np.float32;OUT=HERE+'/../../medieval-arena-app/campaign/';q=1.5;E,T,B=120,400,300;W,H=L['w'],L['h'];WW,HH=int((W+2*E)*q),int((H+T+B)*q)
rg=np.random.default_rng(L['seed']);G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def noise(s,h=HH,w=WW):
    k=max(1,int(s/3));a=rg.standard_normal((h//k+3,w//k+3)).astype(f32);a=G(a,s/k);a=cv2.resize(a,(w+2*k,h+2*k),interpolation=cv2.INTER_CUBIC)[k:k+h,k:k+w];return (a-a.mean())/a.std()
sm=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
S=cv2.imread(sys.argv[2] if len(sys.argv)>2 else HERE+'/../../medieval-arena-app/battlefield.webp').astype(f32)[...,::-1]
# ---- grass: clean pieces of the battlefield's meadow laid over one another with ragged edges
src=cv2.imread('/home/claude/work/ridge/map14.webp').astype(f32)[...,::-1];k4=src.shape[1]/840
P=[src[int(a*k4):int(b*k4),int(c*k4):int(d*k4)] for c,a,d,b in((620,62,786,335),(62,62,185,320),(610,735,786,922),(62,700,215,922))];mean=np.mean([p.reshape(-1,3).mean(0) for p in P],0)
P=[p-G(p,90)+mean for p in P];C=np.zeros((HH,WW,3),f32)+mean
step=300
for y in range(-200,HH+step,step):
    for x in range(-200,WW+step,step):
        p=P[rg.integers(4)];h=w=min(520,p.shape[0]-2,p.shape[1]-2);a,b=rg.integers(0,p.shape[0]-h),rg.integers(0,p.shape[1]-w);t=p[a:a+h,b:b+w];yy,xx=np.mgrid[0:h,0:w].astype(f32);m=sm((np.minimum.reduce([yy,h-1-yy,xx,w-1-xx])+noise(14,h,w)*16-20)/60)[...,None]
        x0,y0=x+int(rg.integers(-50,50)),y+int(rg.integers(-50,50));a0,b0,a1,b1=max(0,x0),max(0,y0),min(WW,x0+w),min(HH,y0+h)
        if a1<=a0 or b1<=b0:continue
        s=(slice(b0-y0,b1-y0),slice(a0-x0,a1-x0));C[b0:b1,a0:a1]=C[b0:b1,a0:a1]*(1-m[s])+t[s]*m[s]
C*=(1+.055*noise(190)+.03*noise(60))[...,None];C*=1+np.clip(noise(120),-2,2)[...,None]*np.array([.03,.005,-.02],f32)
Y,X=np.mgrid[0:HH,0:WW].astype(f32);X=X/q-E;Y=Y/q-T
def line(pts,n=900):
    p=np.array(pts,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];from scipy.interpolate import PchipInterpolator as I
    u=np.linspace(0,t[-1],n);return np.stack([I(t,p[:,0])(u),I(t,p[:,1])(u)],1),u
def near(pts,lim): # distance to a line, worked out only close to it
    p,u=line(pts);small=4;h,w=HH//small+1,WW//small+1;yy,xx=np.mgrid[0:h,0:w].astype(f32);d,i=cKDTree(p).query(np.stack([(xx*small/q-E).ravel(),(yy*small/q-T).ravel()],1),workers=2);d=cv2.resize(d.reshape(h,w).astype(f32),(w*small,h*small),interpolation=cv2.INTER_LINEAR)[:HH,:WW];i=cv2.resize(u[i].reshape(h,w).astype(f32),(w*small,h*small),interpolation=cv2.INTER_LINEAR)[:HH,:WW];return d,i,p
# ---- roads
n1,n2=noise(9),noise(26);fine=C.mean(2);fine=(fine-G(fine,6))[...,None]
for pts,wd in L['roads']:
    d,_,_=near(pts,wd);m=sm((wd*(1+.16*n2)-d+n1*4)/(wd*.55))*np.clip(.86+.10*n1,0,1);m=G(m,1)[...,None]
    rut=1-.10*np.exp(-((d-wd*.42)/3.2)**2)[...,None];dirt=np.array([163,136,101],f32)*(1+.05*n2[...,None]+.05*noise(2)[...,None])*rut+fine*.6;C=C*(1-m*.88)+dirt*m*.88
polys=[] # trodden earth and cobbles inside the walls, and a worn strip in front of them
nY=len([L['city']] if 'city' in L else [])
for iY,pts in enumerate(([L['city']] if 'city' in L else [])+L.get('yards',[])):
    poly=np.array([((x+E)*q,(y+T)*q) for x,y in pts],np.int32);polys.append(poly.astype(f32));M_=np.zeros((HH,WW),f32);cv2.fillPoly(M_,[poly],1.);near_=G(cv2.dilate(M_,np.ones((27,27))),9)*(.55+.18*n2+.12*n1);M_=G(M_,2.)
    e_=(np.array([150,134,108],f32)*(1+.07*n2+.08*noise(2.4)+.05*n1)[...,None]+fine*.5)
    if iY>=nY:e_=np.array([152,133,103],f32)*(1+.03*n2+.045*noise(2.4)+.06*noise(70))[...,None]+fine*.8;M_=M_*np.clip(.86+.16*noise(46)+.07*n1,0,1) # a trampled yard, with grass still showing here and there
    k_=np.clip(np.maximum(M_*.96,near_*.8),0,1)[...,None];C=C*(1-k_)+e_*k_
town=lambda x,y,m:any(cv2.pointPolygonTest(p,((x+E)*q,(y+T)*q),True)>-m*q for p in polys)
# ---- rivers. The far bank faces us, so its earth shows; the near bank hides the water's edge
boxes=[];wat=np.zeros((HH,WW),f32)
for R in L['rivers']:
    d,u,p=near(R['line'],R['half']+60);half=R['half'];yc=np.interp(X[0],p[:,0],p[:,1]).astype(f32);side=Y-yc[None]; # + is our side
    e=d+n2*3.2+n1*1.6;w=sm((half-e)/3.5);bank=sm((half+13-e)/5)*(side<0);C=C*(1-bank[...,None]*.9)+(np.array([118,92,62],f32)*(1+.10*n1+.10*noise(3))[...,None]+fine*.5)*bank[...,None]*.9 # earth of the far bank
    lip=sm((half+9-e)/8)*(side>0);C*=1-.20*lip[...,None]
    ford=np.zeros_like(w)
    for fx in R['ford']:ford=np.maximum(ford,sm((78-np.abs(X-fx)+n2*7)/30))
    deep=sm((half-e)/(half*.8));flow=cv2.GaussianBlur(rg.standard_normal((HH,WW)).astype(f32),(0,0),sigmaX=26,sigmaY=1.6);flow/=flow.std();big=cv2.GaussianBlur(rg.standard_normal((HH,WW)).astype(f32),(0,0),sigmaX=60,sigmaY=9);big/=big.std()
    water=np.array([92,122,116],f32)*(1-deep[...,None])+np.array([50,84,97],f32)*deep[...,None];water*=(1+.05*flow+.05*big)[...,None];water+=np.clip(flow-1.7,0,1)[...,None]*np.array([70,76,74],f32)*.55
    water*=1-.42*(sm((e-(half-20))/20)*(side<0))[...,None] # shade under the far bank
    bed=np.array([141,126,96],f32)*(1+.10*n1[...,None]+.08*noise(3)[...,None]);rip=np.clip(flow-1.0,0,1)[...,None]*np.array([95,100,96],f32)*.6;shallow=bed*.72+water*.30+rip;water=water*(1-ford[...,None]*.85)+shallow*ford[...,None]*.85
    edge=np.exp(-((e-half+3)/2.2)**2)[...,None]*.35;water=water*(1-edge)+np.array([178,190,178],f32)*edge;C=C*(1-w[...,None])+water*w[...,None];wat=np.maximum(wat,w)
    for fx in R['ford']: # stepping stones and gravel
        for _ in range(70):
            x=fx+rg.normal(0,38);y=float(np.interp(x,p[:,0],p[:,1]))+rg.uniform(-half,half);r=rg.uniform(1.5,4.5);c=(int((x+E)*q),int((y+T)*q));v=rg.uniform(.75,1.1)
            cv2.ellipse(C,(c[0]+1,c[1]+2),(int(r*q*1.1),int(r*q*.8)),0,0,360,(52,60,56),-1,cv2.LINE_AA);cv2.ellipse(C,c,(int(r*q),int(r*q*.72)),0,0,360,tuple(float(k*v) for k in(168,162,146)),-1,cv2.LINE_AA);cv2.ellipse(C,(c[0]-1,c[1]-1),(max(1,int(r*q*.5)),max(1,int(r*q*.3))),0,0,360,tuple(float(k*v) for k in(205,200,184)),-1,cv2.LINE_AA)
    for _ in range(420): # reeds along both banks
        i=rg.integers(20,len(p)-20);s_=rg.choice([-1,1]);x,y=p[i];y+=s_*(half+rg.normal(0,4))
        if any(abs(x-v)<(52 if v in R['bridge'] else 70) for v in R['bridge']+R['ford']):continue
        cx_,cy_=(x+E)*q,(y+T)*q
        for _ in range(rg.integers(3,8)):
            a=rg.uniform(-.5,.5);l=rg.uniform(7,15)*q*.7;v=rg.uniform(.7,1.15);o=rg.uniform(-5,5);cv2.line(C,(int(cx_+o),int(cy_)),(int(cx_+o+np.sin(a)*l),int(cy_-l)),tuple(float(k*v) for k in(104,118,52)),1,cv2.LINE_AA)
    # what the rules know: closed boxes along the water, open at the crossings
    gaps=sorted([(b-27,b+27) for b in R['bridge']]+[(b-62,b+62) for b in R['ford']]);x=-160;st=[]
    for a,b in gaps+[(W+160,0)]:
        while x<a-1:
            e_=min(a,x+150);e_=a if a-e_<50 else e_;st.append((x,e_));x=e_
        x=b
    for a,b in st:
        ys=np.interp(np.linspace(a,b,9),p[:,0],p[:,1]);boxes.append([round(float(v)) for v in(a,ys.min()-half+6,b,ys.max()+half-6)])
# ---- a bridge belongs to the ground: everyone walks over it
def lay(img,x,y,k): # k: pixels to a unit in the picture
    global C
    w,h=int(img.width*q/k),int(img.height*q/k);a=np.asarray(img.resize((w,h),Image.LANCZOS)).astype(f32);x,y=int((x+E)*q),int((y+T)*q);al=a[...,3:]/255;C[y:y+h,x:x+w]=C[y:y+h,x:x+w]*(1-al)+a[...,:3]*al
for R in L['rivers']:
    p,_=line(R['line']);n_,l_,t_=R.get('span',('bridge',-48,-98));BR=Image.open(OUT+n_+'.webp').convert('RGBA')
    for b in R['bridge']:lay(BR,b+l_,float(np.interp(b,p[:,0],p[:,1]))+t_,4)
# ---- trees
KIND=[('oak1',0),('oak2',0),('oak3',0),('oak4',0),('oak5',0),('oak6',0),('oak7',0),('oak8',0),('spruce1',1),('spruce2',1),('spruce3',1),('bush1',2),('bush2',2),('bush3',2)];TR={}
for k,_ in KIND:
    d=open(k+'.rgba','rb').read();w,h,ax,ay=np.frombuffer(d[:16],f32);w,h=int(w),int(h);TR[k]=(np.frombuffer(d[16:],np.uint8).reshape(h,w,4).astype(f32),np.frombuffer(open(k+'.sh','rb').read()[16:],np.uint8).reshape(h,w).astype(f32)/255,float(ax),float(ay))
oaks=[k for k,v in KIND if v==0];fir=[k for k,v in KIND if v==1];bush=[k for k,v in KIND if v==2];pts=[];ALL=[];wav=lambda v,a:12*np.sin(v/61+a)+8*np.sin(v/23+a*2)
river=lambda x,y,m:any(abs(y-np.interp(x,*line(R['line'],200)[0].T))<R['half']+m for R in L['rivers'])
rl=[line(R['line'],300)[0] for R in L['rivers']];river=lambda x,y,m:any(abs(y-np.interp(x,p[:,0],p[:,1]))<R['half']+m for p,R in zip(rl,L['rivers']))
edge=lambda x,y:x<22+wav(y,1) or x>W-22+wav(y,2) or y<40+wav(x,3) or y>H+10+wav(x,4) and abs(x-800)>58+wav(y,5)
for _ in range(70000):
    x,y=rg.uniform(-150,W+150),rg.uniform(-T-10,H+B+110)
    if edge(x,y) and not river(x,y,6) and not town(x,y,26) and (not pts or min((x-a)**2+((y-b)*.8)**2 for a,b in pts)>35**2):pts.append((x,y));ALL.append((x,y,rg.choice(fir) if rg.random()<.2 else rg.choice(oaks),rg.uniform(.78,1.1)))
woods=[];TREES=['oak3','oak4','oak5','oak7','oak8','spruce1','spruce2','spruce3']
for x0,y0,x1,y1 in L['woods']: # these stand in the game, so riders pass between them
    g=[]
    for _ in range(4000):
        x,y=rg.uniform(x0+14,x1-14),rg.uniform(y0+18,y1-4)
        if not river(x,y,14) and (not g or min((x-a)**2+((y-b)*.9)**2 for a,b in g)>46**2):g.append((x,y))
    for x,y in g:woods.append((round(x),round(y),str(rg.choice(TREES,p=[.17,.16,.14,.15,.14,.08,.08,.08])),round(float(rg.uniform(.72,.98)),2)))
    for _ in range(int((x1-x0+y1-y0)/42)):
        s=rg.integers(4);x,y=(rg.uniform(x0,x1),y0) if s==0 else (rg.uniform(x0,x1),y1) if s==1 else (x0,rg.uniform(y0,y1)) if s==2 else (x1,rg.uniform(y0,y1))
        if not river(x,y,10):ALL.append((x,y,rg.choice(bush),rg.uniform(.7,1.1)))
for ln in L.get('hedges',[]): # thick hedges, which nobody gets through
    p_,u_=line(ln,int(np.hypot(ln[-1][0]-ln[0][0],ln[-1][1]-ln[0][1])/9)+2)
    for x,y in p_:
        for dy in(-6,5):ALL.append((x+rg.uniform(-4,4),y+dy+rg.uniform(-3,3),rg.choice(bush),rg.uniform(.85,1.15)))
for _ in range(60): # single bushes in the open
    x,y=rg.uniform(60,W-60),rg.uniform(330,H-170)
    if not river(x,y,20) and not town(x,y,30) and all(np.hypot(*(line(p,120)[0]-[x,y]).T).min()>wd+26 for p,wd in L['roads']):ALL.append((x,y,rg.choice(bush),rg.uniform(.6,1.1)))
px=lambda x:(x+E)*q
py=lambda y:(y+T)*q
def size(k,z,a):return max(2,int(round(a.shape[1]*z*q/4))),max(2,int(round(a.shape[0]*z*q/4)))
def put(A,w,h,x,y):
    a,b=int(round(x)),int(round(y));x0,y0,x1,y1=max(0,a),max(0,b),min(A.shape[1],a+w),min(A.shape[0],b+h);return None if x1<=x0 or y1<=y0 else ((slice(y0,y1),slice(x0,x1)),(slice(y0-b,y1-b),slice(x0-a,x1-a)))
SH=np.zeros((HH,WW),f32);FL=np.zeros((HH,WW),f32)
for x,y,k,z in ALL+woods:
    I_,s_,ax,ay=TR[k];w,h=size(k,z,s_);r=put(SH,w,h,px(x+ax*z),py(y+ay*z))
    if r:SH[r[0]]=np.maximum(SH[r[0]],cv2.resize(s_,(w,h),interpolation=cv2.INTER_AREA)[r[1]])
    cv2.circle(FL,(int(px(x)),int(py(y))),int((7 if k.startswith('bush') else 17)*z*q),1,-1)
SH=G(SH,1.5)[...,None];FL=G(FL,7)[...,None];C=C*(1-SH*np.array([.50,.46,.44],f32))*(1-.34*FL)
for x,y,k,z in sorted(ALL,key=lambda v:v[1]):
    I_,s_,ax,ay=TR[k];w,h=size(k,z,s_);a=I_[...,3:4]/255;im=cv2.resize(np.dstack([I_[...,:3]*a,a]),(w,h),interpolation=cv2.INTER_AREA);r=put(C,w,h,px(x+ax*z),py(y+ay*z))
    if r:v=im[r[1]];C[r[0]]=C[r[0]]*(1-v[...,3:4])+v[...,:3]*(.86+.30*((x*7.3+y*3.1)%1))
im=Image.fromarray(np.clip(C,0,255).astype(np.uint8));k=1.25/q;im=im.resize((int((W+2*E)*1.25),int((H+T+B)*1.25)),Image.LANCZOS);im.save(OUT+name+'-land.webp',quality=82,method=6)
json.dump(dict(w=W,h=H,water=boxes,woods=L['woods'],trees=woods,rocks=L['rocks']),open(name+'.json','w'),separators=(',',':'));print(im.size,len(boxes),'water boxes',len(woods),'trees in the woods',os.path.getsize(OUT+name+'-land.webp')//1024,'KB');im.resize((im.width//3,im.height//3)).save('see.png')

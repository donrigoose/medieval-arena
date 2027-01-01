# The two ridges that shelter each player's own site: curved lines of crags with groves in the gaps. Takes the old straight cliffs off the painted map and paints these in.
# Usage: ridge.py old-map.webp out.webp layout (see layouts.py). index.html blocks the same ground (RIDGE). Red's ridge is blue's turned half way round, lit from the same side as everything else
import numpy as np,cv2,sys
from layouts import LAYOUT
LAY=LAYOUT[sys.argv[3]]
from PIL import Image
from scipy.ndimage import gaussian_filter as G
from scipy.spatial import cKDTree
q=1.5;E=120;M=np.asarray(Image.open(sys.argv[1]).convert('RGB')).copy();HH,WW=M.shape[:2];R=np.random.default_rng(21);P=lambda v:int(round((v+E)*q));OLD=M.astype(np.float32).copy()
def noise(h,w,s,rg=R):n=G(rg.standard_normal((h,w)),s);return (n-n.mean())/n.std()
# ---- take the old cliffs away: clean grass from elsewhere, joined so no edge shows
def clean(parts): # (x0,y0,x1,y1, where the grass comes from x,y)
    big=np.zeros(M.shape,np.float32);wt=np.zeros(M.shape[:2],np.float32)+1e-6
    for x0,y0,x1,y1,sx,sy in parts:
        a,b,c,d=P(x0),P(y0),P(x1),P(y1);h,w=d-b,c-a;y,x=np.mgrid[0:h,0:w];k=np.clip(np.minimum.reduce([x+1,y+1,w-x,h-y])/30.,0,1)**2+1e-4;big[b:d,a:c]+=M[P(sy):P(sy)+h,P(sx):P(sx)+w]*k[...,None];wt[b:d,a:c]+=k
    big=(big/wt[...,None]).clip(0,255).astype(np.uint8);on=(wt>1e-5).astype(np.uint8);d=cv2.distanceTransform(on,cv2.DIST_L2,5)+noise(HH,WW,8)*3.5;m=((d>7)&(on>0)).astype(np.uint8)*255;x,y,w,h=cv2.boundingRect(m);M[:]=cv2.seamlessClone(big,M,m,(x+w//2,y+h//2),cv2.NORMAL_CLONE)
clean([(6,772,700,915,20,1880),(534,800,700,1545,40,1420)])
clean([(1300,1494,1994,1640,1290,380),(1352,868,1512,1620,1790,300)])
if 'edge' in LAY:clean([(330,875,460,1080,120,930)]);clean([(1540,1320,1670,1525,1750,1265)]);clean([(370,690,478,800,180,480)]);clean([(1522,1600,1630,1710,1712,1810)])
S=M.astype(np.float32)
# ---- the footpaths carry on through the groves
def trail(pts,w):
    global S
    L=np.zeros(S.shape[:2],np.uint8);p=np.array([[P(x),P(y)] for x,y in pts],np.int32);cv2.polylines(L,[p],False,255,int(w*q),cv2.LINE_AA);m=G(L/255.,3.2);m=np.clip(m*1.5+noise(*m.shape,5)*.13*(m>.02)-.1,0,1)[...,None]*.85;lum=S.mean(2);fine=(lum-G(lum,7))[...,None];S=S*(1-m)+(np.array([172,154,120])*np.clip(G(lum,16)/118,.7,1.1)[...,None]+fine*.6)*m
T1=(([(402,905),(394,870),(388,820),(392,770),(402,745)],13),([(528,1030),(570,1012),(625,1008),(672,1012),(700,1020)],14),([(1621,1462),(1614,1496),(1607,1530),(1606,1590),(1602,1650)],13),([(1526,1334),(1496,1355),(1462,1373),(1420,1387),(1372,1392),(1318,1384)],14))
if 'edge' in LAY:N=[(478,702),(545,712),(618,752),(676,830),(712,920),(730,1000)];T1=(T1[1],T1[3]) # the two paths along the foot of the cliffs (N) were taken out again
for l,w in T1:trail(l,w)
# ---- crags: a height map, worked out at double size and seen from the south at the same slant as the towers
RID=LAY.get('rock')
def crag(t):
    global S
    k=2;x0,y0,x1,y1=(-120,560,760,1560) if not t else (1240,840,2120,1840);w,h=int((x1-x0)*q*k),int((y1-y0)*q*k);u=q*k;rg=np.random.default_rng(40+t);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);X=xx/u+x0;Y=yy/u+y0
    wob=noise(h,w,34,rg)*6+noise(h,w,13,rg)*3;D=np.full((h,w),-99.,np.float32) # how far inside the rock, in map units
    for line in RID:
        pts=[(2000-a,2400-b,r) if t else (a,b,r) for a,b,r in line];c=[]
        for (ax,ay,ar),(bx,by,br) in zip(pts,pts[1:]):
            n=max(2,int(np.hypot(bx-ax,by-ay)/3));c+=[(ax+(bx-ax)*i/n,ay+(by-ay)*i/n,ar+(br-ar)*i/n) for i in range(n)]
        c=np.array(c+[pts[-1]]);tr=cKDTree(c[:,:2]);d,i=tr.query(np.stack([X.ravel(),(Y-7).ravel()],1),workers=-1);D=np.maximum(D,(c[i,2]-d).reshape(h,w))
    for _ in range(LAY.get('loose',26)): # loose boulders round the feet
        l=RID[rg.integers(len(RID))];a,b,r=l[rg.integers(len(l))];an=rg.uniform(0,6.28);bx,by,br=a+np.cos(an)*(r+rg.uniform(-4,7)),b+np.sin(an)*(r*.9+rg.uniform(-6,4)),rg.uniform(3,8)
        if t:bx,by=2000-bx,2400-by
        D=np.maximum(D,(br-np.hypot(X-bx,(Y-by-4)*1.2)))
    D=D+wob*np.clip((D+14)/14,0,1)
    # broken blocks: each has its own height and lean
    def blocks(size,lean,jump):
        n=int(w*h/(size*u)**2*1.1);p=np.stack([rg.uniform(0,w,n),rg.uniform(0,h,n)],1);d,i=cKDTree(p).query(np.stack([xx.ravel()+noise(h,w,9,rg).ravel()*5,yy.ravel()+noise(h,w,9,rg).ravel()*5],1),k=2,workers=-1);j=i[:,0];gx,gy,z=rg.normal(0,lean,n),rg.normal(0,lean,n),rg.uniform(-jump,jump,n);o=z[j]+gx[j]*(xx.ravel()-p[j,0])/u+gy[j]*(yy.ravel()-p[j,1])/u;return o.reshape(h,w),((d[:,1]-d[:,0])/u).reshape(h,w),rg.uniform(-1,1,n)[j].reshape(h,w)
    b1,e1,c1=blocks(24,.34,6.5);b2,e2,c2=blocks(9,.42,2.6);b3,e3,c3=blocks(4,.4,.9)
    rise=np.clip(D/7,0,1)**.55*.62+np.clip((D-9)/9,0,1)**.7*.38 # a wall, a ledge, and the top
    H=rise*(27+b1*.9+b2+b3+noise(h,w,40,rg)*3.2)+np.clip(D,0,2)+np.clip(D-16,0,70)*LAY.get('hill',.32);H=np.where(D>0,np.maximum(H,0),0);crack=np.clip(1-e1/.9,0,1)*.8+np.clip(1-e2/.55,0,1)*.45;H-=crack*2.6*rise;H=G(H,.9)
    gy,gx=np.gradient(H*u);L=np.array([-.60,-.50,.62]);L/=np.linalg.norm(L);nl=np.sqrt(gx*gx+gy*gy+1);dif=np.clip((-gx*L[0]-gy*L[1]+L[2])/nl,0,1)
    sh=np.zeros((h,w),np.float32) # shadows fall to the lower right
    for s in range(2,64,2):dx,dy=int(s*.80),int(s*.60);z=np.zeros_like(H);z[dy:,dx:]=H[:h-dy,:w-dx];sh=np.maximum(sh,np.clip((z-s/u*.92-H)/2.2,0,1))
    sh=G(sh,1.6);ao=np.clip((G(H,7)-H)/9,0,.55)
    flat=np.clip((1/nl-.62)/.25,0,1);n1,n2,n3=noise(h,w,24,rg),noise(h,w,5,rg),noise(h,w,1.2,rg);rock=np.array([196,189,174],np.float32)*(1+.10*c1+.08*c2+.05*c3+.05*n2+.045*n3)[...,None]*(1+.045*np.sin(H*1.5+n2)*(1-flat))[...,None]+np.array([6,2,-5])*n1[...,None]
    bx,by=(X+E)*q,(Y+E)*q;gr=cv2.remap(S.astype(np.float32),bx.astype(np.float32),by.astype(np.float32),cv2.INTER_LINEAR);moss=np.clip((flat*1.3+n1*.30+n2*.22-crack*.5-.72+np.clip((D-14)/16,0,.45)+np.clip((D-26)/22,0,LAY.get('turf',0)))*2.2,0,1)[...,None]*.88
    col=rock*(1-moss)+gr*np.array([.90,.95,.84])*moss;lit=(.40+.98*dif*(1-.78*sh))*(1-ao);col=col*lit[...,None]*(1-crack*.42)[...,None]
    # look at it from the south: nearer rock hides what is behind it
    out=np.zeros((h,w,3),np.float32);al=np.zeros((h,w),np.float32);top=np.full(w,h,np.int32);cols=np.arange(w)
    for y in range(h-1,-1,-1):
        r=np.clip(np.round(y-H[y]*u*.62).astype(int),0,h-1);on=(H[y]>.6)
        m=on&(r<top)
        for x in cols[m]:out[r[x]:top[x] if top[x]<h and top[x]-r[x]<70 else r[x]+1,x]=col[y,x];al[r[x]:top[x] if top[x]<h and top[x]-r[x]<70 else r[x]+1,x]=1
        top=np.where(on,np.minimum(top,r),np.minimum(top,y))
    wall=G(noise(h,w,2.2,rg),(.6,0))*.085+noise(h,w,(1.0,7),rg)*.055;out=np.clip(out*(1+wall)[...,None],0,255) # broken stone on the faces
    g=(1-sh*.56)*(1-.30*np.clip(G((H>.6).astype(np.float32),5)*1.5,0,1)) # the ground round it, shaded
    size=(int((x1-x0)*q),int((y1-y0)*q));A=cv2.resize(al,size,interpolation=cv2.INTER_AREA);C=cv2.resize(out*al[...,None],size,interpolation=cv2.INTER_AREA)/np.maximum(A,1e-3)[...,None];g=cv2.resize(g.astype(np.float32),size,interpolation=cv2.INTER_AREA)
    a,b=P(x0),P(y0);a0=max(0,a);s=a0-a;e=min(WW,a+size[0])-a;B=S[b:b+size[1],a0:a+e];base=B*(g[:,s:e,None]*np.array([1,1,1.0])+(1-g[:,s:e,None])*np.array([.10,.12,.10]));S[b:b+size[1],a0:a+e]=base*(1-A[:,s:e,None])+C[:,s:e]*A[:,s:e,None];return None
# ---- raised ground: the site stands on a shelf of land that breaks off in a cliff on the outside. One stretch is a gentle wooded slope
def shelf(t):
    global S
    k=2;x0,y0,x1,y1=(-120,640,800,1700) if not t else (1200,700,2120,1760);w,h=int((x1-x0)*q*k),int((y1-y0)*q*k);u=q*k;rg=np.random.default_rng(60+t);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);X=xx/u+x0;Y=yy/u+y0;f32=np.float32
    nz=lambda s:noise(h,w,s,rg).astype(f32)
    from scipy.interpolate import splprep,splev
    c=np.array(LAY['edge'],float);tk,_=splprep([c[:,0],c[:,1]],s=0);p=np.stack(splev(np.linspace(0,1,900),tk),1);ln=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];LN=ln[-1];tg=np.gradient(p,axis=0);tg/=np.hypot(*tg.T)[:,None];out=np.stack([tg[:,1],-tg[:,0]],1) # to the outside
    U,V=(2000-X,2400-Y) if t else (X,Y)
    d_,i=cKDTree(p).query(np.stack([U.ravel(),V.ravel()],1).astype(f32),workers=1);sgn=((U.ravel()-p[i,0])*out[i,0]+(V.ravel()-p[i,1])*out[i,1]);d=(np.sign(sgn)*d_).reshape(h,w).astype(f32);s=ln[i].reshape(h,w).astype(f32);del d_,i,sgn
    a=np.arange(0,LN+1);rr=np.random.default_rng(5);one=lambda g:(lambda n:(n-n.mean())/n.std())(G(rr.standard_normal(len(a)),g))
    wid=np.interp(s,a,64+9*one(45)+4*one(14)).astype(f32);bay=np.interp(s,a,7*one(48)+4*one(16)).astype(f32);gul=np.interp(s+nz(14)*3.5+nz(4)*.8,a,one(9)+.7*one(4)+.4*one(1.8)).astype(f32)
    r0,r1=[ln[np.where((p[:,1]>yy_)&(p[:,0]>500))[0][0]] for yy_ in LAY['slope']];sm=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1));soft=sm((s-r0+44)/76)*sm((r1+44-s)/76);end=sm((LN-4-s)/190);HT=(64*end*np.where(d<0,1-sm(-d/250),1)).astype(f32) # soft: the climb; end: the cliff dies away into the field
    d=d+bay*(1-soft)+nz(7)*1.6*(1-soft)
    lo=np.zeros_like(d)-46*soft;wd=wid*(.55+.45*end)*(1-soft)+108*soft;v=(d-lo)/wd
    led=np.clip(v,0,1);st=led*2+nz(16)*.14;led2=led*.45+.55*(np.floor(st)+sm((st%1-.15)/.6))/2;prof=1-(sm(v)*soft+np.clip(led2*np.clip(led*6,0,1),0,1)*(1-soft));prof=np.where(v<=0,1,np.where(v>=1,0,prof))
    band=np.clip(v*7,0,1)*np.clip((1-v)*6,0,1)*(1-soft)*sm((end-.12)/.4)
    def blocks(size,tall,lean,jump): # broken faces, taller than they are wide, standing along the cliff
        A=((s+nz(9)*2.2)).ravel();B=((d+nz(9)*3)/tall).ravel();lo_,hi_=-130,150;n=int((LN+40)*(hi_-lo_)/tall/size**2*1.1);pp=np.stack([rg.uniform(-20,LN+20,n),rg.uniform(lo_/tall,hi_/tall,n)],1);dd,j=cKDTree(pp).query(np.stack([A,B],1),k=2,workers=1);j=j[:,0];gx,gy,z=rg.normal(0,lean,n),rg.normal(0,lean*.5,n),rg.uniform(-jump,jump,n);o=np.clip(z[j]+gx[j]*(A-pp[j,0])+gy[j]*(B-pp[j,1])*tall,-14,14);return o.reshape(h,w).astype(f32),(dd[:,1]-dd[:,0]).reshape(h,w).astype(f32),rg.uniform(-1,1,n)[j].reshape(h,w).astype(f32)
    b1,e1,c1=blocks(16,2.3,.42,4.2);b2,e2,c2=blocks(6.5,2.0,.42,1.6);crack=(np.clip(1-e1/.9,0,1)*.8+np.clip(1-e2/.55,0,1)*.45)*band
    H=prof*HT+band*(b1*.75+b2*.7+gul*5.2)-crack*1.8
    for _ in range(46): # fallen stones along the foot
        ss=rg.uniform(0,LN-60);m=int(np.searchsorted(ln,ss));o=rg.uniform(60,84);bx,by=p[m]+out[m]*o;rad=rg.uniform(2.2,6.5)
        if r0-20<ss<r1+20:continue
        if t:bx,by=2000-bx,2400-by
        dd=rad-np.hypot(X-bx,(Y-by)*1.15)+nz(5)*.7;H=np.maximum(H,np.where(dd>0,np.sqrt(np.clip(dd,0,9))*2.6,0));band=np.maximum(band,np.clip(dd*1.5,0,1))
    H=G(H,1.0);gy,gx=np.gradient(H*u);L=np.array([-.60,-.50,.62]);L/=np.linalg.norm(L);nl=np.sqrt(gx*gx+gy*gy+1);dif=np.clip((-gx*L[0]-gy*L[1]+L[2])/nl,0,1)
    sh=np.zeros((h,w),f32)
    for z_ in range(2,100,2):dx,dy=int(z_*.80),int(z_*.60);z=np.zeros_like(H);z[dy:,dx:]=H[:h-dy,:w-dx];sh=np.maximum(sh,np.clip((z-z_/u*1.05-H)/2.2,0,1))
    sh=G(sh,1.8);ao=np.clip((G(H,9)-H)/11,0,.5);flat=np.clip((1/nl-.60)/.28,0,1);n1,n2,n3=nz(24),nz(5),nz(1.2)
    gr=cv2.remap(S.astype(f32),((X+E)*q).astype(f32),((Y+E)*q).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    rock=np.array([202,194,177],f32)*(1+.10*c1+.08*c2+.05*n2+.045*n3)[...,None]*(1+.05*np.sin(H*1.6+n2)*(1-flat))[...,None]+np.array([6,2,-5],f32)*n1[...,None]
    moss=np.clip((flat*1.3+n1*.28+n2*.22-crack*.5-.86)*2.2,0,1)*.85;bare=np.clip(band*1.5-np.clip(n2*.35+.1,0,1)*(band<.8),0,1)*(1-moss)
    rl=(.47+.95*dif*(1-.74*sh))*(1-ao)*(1-crack*.42);gl=(.34+.66*(dif/L[2])**1.15)*(1-.50*sh)*(1-ao*.8)*(1+.07*np.exp(-np.clip(-d,0,999)/26)*(d<4)*end*(1-soft)) # sunlit lip along the top
    gl=gl*(1+.10*np.exp(-np.clip(-d,0,999)/120)*(d<2)*end)*(1-.20*end*np.exp(-np.clip(d-wd*.9,0,999)/75)*sm((d-wd*.5)/30)) # high ground catches the light, the ground under the cliff lies dull
    gl=np.where(d<0,1+(gl-1)*(.72+.28*np.clip(1+d/14,0,1)),gl)
    worn=(soft*np.clip(v*4,0,1)*np.clip((1-v)*4,0,1)*np.clip(.34+n1*.22+n2*.12,0,.7))[...,None] # the climb is trodden earth and thin grass
    gr=gr*(1-worn)+np.array([158,138,104],f32)*(1+.05*n3+.05*n2)[...,None]*worn
    col=np.clip(gr*gl[...,None]*(1-bare[...,None])+rock*rl[...,None]*bare[...,None],0,255)
    size=(int((x1-x0)*q),int((y1-y0)*q));C=cv2.resize(col.astype(f32),size,interpolation=cv2.INTER_AREA);yy,xx=np.mgrid[0:size[1],0:size[0]];k=np.clip(np.minimum.reduce([yy,size[1]-1-yy,xx+(999 if not t else 0),size[0]-1-xx+(999 if t else 0)])/40,0,1)[...,None]
    a_,b_=P(x0),P(y0);a0=max(0,a_);z=a0-a_;e=min(WW,a_+size[0])-a_;S[b_:b_+size[1],a0:a_+e]=S[b_:b_+size[1],a0:a_+e]*(1-k[:,z:e])+C[:,z:e]*k[:,z:e]
for t in(0,1):(shelf if 'edge' in LAY else crag)(t)
# ---- groves: whole trees lifted from the painted forest
def lift(cx,cy,r):
    A=OLD[cy-r-16:cy+r+17,cx-r-16:cx+r+17].copy();n=A.shape[0];c=r+16;lum=G(A.mean(2),.8);ang=np.linspace(0,2*np.pi,180,endpoint=False);rad=np.arange(r*.78,r*1.2,.5)
    v=np.array([[lum[int(round(c+np.sin(a)*k)),int(round(c+np.cos(a)*k))] for k in rad] for a in ang])+np.abs(rad-r)[None]*.9;e=rad[v.argmin(1)];e=np.median(np.stack([np.roll(e,k) for k in(-2,-1,0,1,2)]),0);e=G(np.r_[e,e,e],1.1)[180:360]
    y,x=np.mgrid[0:n,0:n];a=(np.arctan2(y-c,x-c)%(2*np.pi))/(2*np.pi)*180;k=np.hypot(x-c,y-c);edge=np.interp(a,np.arange(181),np.r_[e,e[0]])+G(R.standard_normal((n,n)),.9)*1.6;return A,np.clip((edge-k)/1.3+.5,0,1)
def plant(tr,x,y,sz,tint):
    A,m=tr;n=int(A.shape[0]*sz);A=np.asarray(Image.fromarray(np.clip(A*tint,0,255).astype(np.uint8)).resize((n,n),3)).astype(np.float32);m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((n,n),3)).astype(np.float32)/255
    def put(dx,dy,f):
        a,b=int(y+dy-n//2),int(x+dx-n//2);x0,x1=max(0,b),min(WW,b+n)
        if x1>x0:S[a:a+n,x0:x1]=f(S[a:a+n,x0:x1],(slice(0,n),slice(x0-b,x1-b)))
    sh=G(m,2.2)
    for k in range(5,26,5):put(k,k*.95,lambda o,z:o*(1-sh[z][...,None]*np.array([.215,.19,.2])))
    put(0,0,lambda o,z:o*(1-m[z][...,None])+A[z]*m[z][...,None])
TREES=[lift(*t) for t in((292,130,32),(378,148,43),(493,144,33),(1485,191,39),(1700,136,37),(1620,144,28),(1208,164,46))]
def wood(pts,gap,rg): # fills a patch with trees the way the edge forest grows: dense, uneven, ragged at the rim
    p=np.array(pts,float)
    for _ in range(3):n=np.roll(p,-1,0);p=np.stack([p*.75+n*.25,p*.25+n*.75],1).reshape(-1,2)
    lo,hi=p.min(0)-20,p.max(0)+20;out=[]
    for _ in range(int((hi-lo).prod()/gap**2*40)):
        c=rg.uniform(lo,hi);d=cv2.pointPolygonTest(p.astype(np.float32).reshape(-1,1,2),(float(c[0]),float(c[1])),True)+rg.normal(0,5);s=rg.choice([.62,.78,.9,1.02,1.12],p=[.2,.22,.25,.2,.13])*(.84 if d<14 else 1)
        if d>0 and all((c[0]-x)**2+(c[1]-y)**2>(gap*.5*(s+z))**2 for x,y,z in out):out.append((c[0],c[1],s))
    return out
rw=np.random.default_rng(9);GROVE=sum([wood(p,LAY.get('gap',33),rw) for p in LAY['wood']],[])+LAY.get('bush',[])
for t in(0,1): # the floor of the wood is dark and bare
    F=np.zeros(S.shape[:2],np.uint8)
    for x,y,z in GROVE:
        if z>.58:cv2.circle(F,(P(2000-x if t else x),P(2400-y if t else y)),int(24*z*q),255,-1)
    m=G(F/255.,7)[...,None]*.5;S=S*(1-m)+S*np.array([.55,.60,.50])*m
for t in(0,1):
    rg=np.random.default_rng(70+t);L=sorted([(2400-y if t else y,2000-x if t else x,s) for x,y,s in GROVE]);last=-1
    for y,x,s in L:
        i=int(rg.integers(7))
        while i==last:i=int(rg.integers(7))
        last=i;big=TREES[i][0].shape[0]>112;plant(TREES[i],(x+rg.uniform(-4,4)+E)*q,(y+rg.uniform(-4,4)+E)*q,s*(.78 if big else 1),rg.uniform(.94,1.04)*np.array([rg.uniform(.975,1.015),1,rg.uniform(.975,1.02)]))
Image.fromarray(np.clip(S,0,255).astype(np.uint8)).save(sys.argv[2],quality=88,method=6);print('saved')

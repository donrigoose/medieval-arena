# Camp ground behind the walls. The forest keeps both corners; between the camp's side walls a copy of the last stretch of field goes in.
# Writes units/camp-ground0.webp (blue's end, from y 2290) and camp-ground1.webp (red's end, from y -190), 300 units high, 1.5 pixels to a unit
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
U='/home/claude/repo/medieval-arena-app/';q=1.5;E=120;CD=230;UP=36;HI=300
M=np.asarray(Image.open(U+'battlefield.webp').convert('RGB')).astype(np.float32);W=M.shape[1];R=np.random.default_rng(4)
def noise(h,w,s):n=G(R.standard_normal((h,w)),s);return (n-n.mean())/n.std()
def seam(A,B,guide=0):# the line across the band where the two pictures differ least, so no tree is cut in half. Returns a row for each column
    c=G(np.abs(A-B).sum(2),1.5)+guide;h,w=c.shape;D=c.copy();P=np.zeros((h,w),int)
    for x in range(1,w):
        o=D[:,x-1];p=np.full((5,h),np.inf)
        for i,k in enumerate((-2,-1,0,1,2)):
            if k<0:p[i,-k:]=o[:k]
            elif k>0:p[i,:-k]=o[k:]
            else:p[i]=o
        b=p.argmin(0);D[:,x]+=p.min(0);P[:,x]=np.arange(h)+b-2
    y=np.zeros(w,int);y[-1]=D[:,-1].argmin()
    for x in range(w-1,0,-1):y[x-1]=np.clip(P[y[x],x],0,h-1)
    return y
def rows(A,B,r0,r1): # A above the seam, B below it; the seam lies between rows r0 and r1
    ln=seam(A[r0:r1],B[r0:r1])+r0;k=np.arange(A.shape[0])[:,None];return A+(B-A)*np.clip((k-ln[None])/8+.5,0,1)[...,None]
LANES=[((666,0),(700,135),24),((1334,0),(1300,135),24),((470,88),(1530,88),16),((1000,10),(1000,150),36)]
SPOTS=[(1000,80,170,62),(600,100,90,38),(1400,100,90,38),(470,70,50,32),(1530,70,50,32)]
def worn(Y,X,back): # how trampled the ground is, 0 to 1. Feet don't walk in straight lines
    h,w=X.shape;X=X+noise(h,w,55)*13+noise(h,w,18)*6;b=back+noise(h,w,48)*9+noise(h,w,16)*5;m=np.zeros(X.shape,np.float32)
    for (ax,ay),(bx,by),wd in LANES:
        vx,vy=bx-ax,by-ay;t=np.clip(((X-ax)*vx+(b-ay)*vy)/(vx*vx+vy*vy),0,1);r=np.hypot(X-ax-t*vx,(b-ay-t*vy)*1.15);m=np.maximum(m,np.clip(1.25-r/(wd*1.5),0,1)*.9)
    for cx,cy,rx,ry in SPOTS:r=np.hypot((X-cx)/rx,(b-cy)/ry);m=np.maximum(m,np.clip(1.35-1.05*r,0,1)*(.95 if cx==1000 else .75))
    return m
def side(A,B,a,b,r=0): # A to the left of the seam, B to the right; the seam lies between columns a and b, below row r
    i,j=int((a+E)*q),int((b+E)*q);ln=seam(np.swapaxes(A[r:,i:j],0,1),np.swapaxes(B[r:,i:j],0,1))+i;ln=np.r_[np.full(r,ln[0]),ln];t=np.clip((np.arange(A.shape[1])[None]-ln[:,None])/6+.5,0,1)[...,None];return A*(1-t)+B*t
def end(M): # blue's end, worked out on a map that runs downward; y is the unit row of each line
    h=int(HI*q);y0=2290;row=lambda y:int(round((y-y0)*q));src=lambda off:M[np.clip(np.arange(h)+int(round((y0+E+off)*q)),0,M.shape[0]-1)]
    here=src(0);field=rows(here,src(-CD),row(2322),row(2356));field=rows(field,src(-CD),row(2356)-1,row(2358)) if 0 else field
    wood=rows(here,src(UP),row(2312),row(2344));wood=rows(wood,src(-CD+150),row(2466),row(2483)) # the corners: trees a little nearer than before
    S=field
    S=side(wood,S,262,364,row(2318));S=side(S,wood,1636,1738,row(2318)) # from the forest into the camp, going round the trees
    return S,y0
# whole trees, lifted out of the painted forest, to finish its left edge. Each is cut along its own dark outline
def lift(cx,cy,r):
    A=M[cy-r-16:cy+r+17,cx-r-16:cx+r+17].copy();n=A.shape[0];c=r+16;lum=G(A.mean(2),.8);ang=np.linspace(0,2*np.pi,180,endpoint=False);rad=np.arange(r*.78,r*1.2,.5)
    v=np.array([[lum[int(round(c+np.sin(a)*k)),int(round(c+np.cos(a)*k))] for k in rad] for a in ang])+np.abs(rad-r)[None]*.9;e=rad[v.argmin(1)];e=np.median(np.stack([np.roll(e,k) for k in(-2,-1,0,1,2)]),0);e=G(np.r_[e,e,e],1.1)[180:360]
    y,x=np.mgrid[0:n,0:n];t=(np.arctan2(y-c,x-c)%(2*np.pi))/(2*np.pi)*180;k=np.hypot(x-c,y-c);edge=np.interp(t,np.arange(181),np.r_[e,e[0]])+G(R.standard_normal((n,n)),.9)*1.6;return A,np.clip((edge-k)/1.3+.5,0,1)
def plant(S,tr,x,y,sz,tint):
    A,m=tr;n=int(A.shape[0]*sz);A=np.asarray(Image.fromarray(np.clip(A*tint,0,255).astype(np.uint8)).resize((n,n),3)).astype(np.float32);m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((n,n),3)).astype(np.float32)/255
    def put(dx,dy,f):
        a,b=int(y+dy-n//2),int(x+dx-n//2);y0,y1=max(0,a),min(S.shape[0],a+n)
        if y1>y0:S[y0:y1,b:b+n]=f(S[y0:y1,b:b+n],(slice(y0-a,y1-a),slice(0,n)))
    sh=G(m,2.2)
    for k in range(5,26,5):put(k,k*.95,lambda o,q_:o*(1-sh[q_][...,None]*np.array([.215,.19,.2]))) # the long shadow to the lower right
    put(0,0,lambda o,q_:o*(1-m[q_][...,None])+A[q_]*m[q_][...,None])
def grove(S,team,Y0):
    sy=0 if team==0 else 0;rw=np.random.default_rng(12+team);T=[lift(*t) for t in TREES];L=[]
    for col,(x0,x1) in enumerate(((326,344),(292,312),(262,280))):
        y=(2362+col*5 if team==0 else -196+col*9)+rw.uniform(-3,3);end_=2600 if team==0 else 66-col*5
        while y<end_:L.append((y,rw.uniform(x0,x1)));y+=rw.uniform(30,41)
    L.sort();last=-1
    for y,x in L:
        i=int(rw.integers(len(T)))
        while i==last:i=int(rw.integers(len(T)))
        last=i;plant(S,T[i],(x+E)*q,(y-Y0)*q,rw.uniform(.82,1.08),rw.uniform(.92,1.03)*np.array([rw.uniform(.975,1.015),1,rw.uniform(.975,1.02)]))
TREES=[(292,130,32),(378,148,43),(493,144,33),(1485,191,39),(1700,136,37),(1620,144,28),(1208,164,46)] # centre and radius of each, in pixels of battlefield.webp
for team in(0,1):
    if team==0:S,y0=end(M);Y0=y0
    else:S,y0=end(M[::-1]);S=S[::-1];Y0=-190
    grove(S,team,Y0);h=S.shape[0];Y,X=np.mgrid[0:h,0:W].astype(np.float32);yu=Y/q+Y0;xu=X/q-E;back=(yu-2358) if team==0 else (42-yu)
    m=worn(yu,xu if team==0 else 2000-xu,back);n=noise(h,W,26)*.5+noise(h,W,9)*.35+noise(h,W,3)*.25;m=np.clip(m*1.15+n*.24*np.minimum(1,m*3)-.1,0,1)*np.clip((back+6)/22,0,1)*np.clip((xu-385)/25,0,1)*np.clip((1615-xu)/25,0,1)
    lum=S.mean(2);tree=np.clip((92-G(lum,5))/22,0,1);m=G(m*(1-tree),2)[...,None]
    fine=(lum-G(lum,7))[...,None];tone=(G(lum,14)/118)[...,None]
    dirt=np.array([158,131,96],np.float32)*np.clip(tone,.55,1.12)*(1+.055*noise(h,W,20)[...,None]+.05*noise(h,W,2)[...,None])+fine*.55
    S=S*(1-m*.86)+dirt*m*.86;st=(noise(h,W,1.1)>2.2)*(m[...,0]>.5);S[st]=S[st]*.6+np.array([208,184,118])*.4
    al=np.ones((h,W),np.float32);f=int(12*q);r=np.linspace(0,1,f)[:,None]
    if team==0:al[:f]=r
    else:al[-f:]=r[::-1]
    Image.fromarray(np.dstack([np.clip(S,0,255),al*255]).astype(np.uint8),'RGBA').save(U+f'units/camp-ground{team}.webp',quality=80,method=6);print(team,h,W,Y0)

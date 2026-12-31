from synth import *
import re
N={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def hz(n):m=re.match(r'([a-g])([#b]?)(\d)',n);return 440*2**((N[m[1]]+(m[2]=='#')-(m[2]=='b')+12*(int(m[3])+1)-69)/12)
def pluck(f,d=2.6,bright=.55,damp=.996,pos=.21):
    N0=SR/f-.5;n=int(N0);fr=N0-n;x=np.zeros(int(d*SR));b=R.uniform(-1,1,n);b=lp(np.tile(b,3),900+7000*bright)[n:2*n];k=max(1,int(n*pos));b=b-np.roll(b,k);x[:n]=b-b.mean()
    g=damp;h=[.5*(1-fr),.5,.5*fr];a=np.zeros(n+3);a[0]=1;a[n]-=g*h[0];a[n+1]-=g*h[1];a[n+2]-=g*h[2]
    y=lfilter([1],a,x);y=y*np.minimum(1,np.arange(len(y))/40);y[-3000:]*=np.linspace(1,0,3000);return y/np.max(np.abs(y))
_c={}
def lute(f,v=1):
    k=round(f,2)
    if k not in _c:y=pluck(f,2.4,.45,.994)+.6*pluck(f*1.0025,2.4,.4,.993);y=y+.5*bp(y,180,420);_c[k]=y/np.max(np.abs(y))
    return _c[k]*v
_h={}
def harp(f,v=1):
    k=round(f,2)
    if k not in _h:y=pluck(f,3.4,.28,.9975,.4);y=lp(y,3800)+.25*np.sin(2*np.pi*f*T(3.4))*np.exp(-T(3.4)*2.2);_h[k]=y/np.max(np.abs(y))
    return _h[k]*v
def pipe(f,d,v=1,breath=.035,soft=1.):
    L=d+.12;t=T(L);e=np.minimum(1,t/.045)*np.where(t<d-.03,1,np.exp(-(t-d+.03)*32));e*=.88+.12*np.sin(np.pi*np.minimum(1,t/d));vib=np.clip((t-.28)/.4,0,1)
    p=2*np.pi*np.cumsum(f*(1-.012*np.exp(-t*60)+.0045*vib*np.sin(2*np.pi*4.9*t)))/SR
    y=np.sin(p)+soft*.16*np.sin(2*p)+soft*.12*np.sin(3*p)+soft*.03*np.sin(4*p)+soft*.03*np.sin(5*p);y*=e*(1+.05*vib*np.sin(2*np.pi*4.9*t))
    n=bp(nz(L)[:len(t)],max(200,f*.8),min(9000,f*3));return (y+n*breath*e*3+n*.18*np.exp(-t*55))*v*.7
def reed(f,d):
    t=T(d);y=sum(np.sin(2*np.pi*f*h*t+h*h*.7+.004*np.sin(2*np.pi*.23*t)*h)/h**1.25 for h in range(1,14));return lp(y,1500)*(1+.1*np.sin(2*np.pi*.31*t)+.07*np.sin(2*np.pi*3.1*t))
tabor=norm(drum(98,.6,9,.35));tabor2=norm(drum(150,.3,18,.6))
def jingle(d=.22):t=T(d);return norm(sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*(20+i*3)) for i,f in enumerate([5200,6100,7350,8300,9700]))+.8*hp(nz(d),6000)*np.exp(-t*30))
class Song:
    def __init__(s,L):s.L=L;s.n=int(L*SR);s.b={}
    def add(s,bus,at,x,g=1):
        b=s.b.setdefault(bus,np.zeros(s.n));i=int(at*SR)%s.n # everything that rings past the end comes back at the start, so the loop has no seam
        while len(x):k=min(len(x),s.n-i);b[i:i+k]+=x[:k]*g;x=x[k:];i=0
    def done(s,name,pans,wet=.3,sec=1.8,level=.11):
        l=r=0
        for k,(pan,g) in pans.items():
            b=s.b[k]/max(1e-9,np.sqrt(np.mean(s.b[k]**2)))*g;a=(pan+1)*np.pi/4;l=l+b*np.cos(a);r=r+b*np.sin(a)
        n=int(sec*1.4*SR);out=[]
        for c,o in((l,r),(r,l)):
            ir=lp(R.standard_normal(n)*np.exp(-6.9*np.arange(n)/(sec*SR)),4200);ir/=np.sqrt(np.sum(ir**2));m=c*.8+o*.2
            w=np.fft.irfft(np.fft.rfft(m)*np.fft.rfft(np.pad(ir,(0,s.n-n))),s.n);out.append(hp(np.tile(c+w*wet,2),45)[s.n:])
        y=np.stack(out,1);y*=level/np.sqrt(np.mean(y**2));y=np.tanh(y*1.1)/1.1;y=y/max(1,np.max(np.abs(y))/.92)
        k=int(.25*SR);e=int(.5*SR);save(name,np.concatenate([y[-k:],y,y[:e]]),'96k');print(name,'loop',round(s.n/SR,4),'peak',round(np.max(np.abs(y)),2))
def tune(txt):return [[(a.split(':')[0],float(a.split(':')[1])) for a in b.split()] for b in txt.split('|')]
def sing(S,bus,bars,at,u,barlen,fn,tr=1,g=1,leg=.96):
    for i,b in enumerate(bars):
        t=0
        for n,d in b:
            if n!='r':S.add(bus,at+(i*barlen+t)*u+R.normal(0,.006),fn(hz(n)*tr,d*u*leg),g*(1.08 if t==0 else R.uniform(.88,1)))
            t+=d
        assert abs(t-barlen)<1e-6,(i,b,t)
CH={'Dm':'d3 a3 d4 f4 a4','C':'c3 g3 c4 e4 g4','Am':'a2 e3 a3 c4 e4','F':'f2 c3 a3 c4 f4','G':'g2 d3 b3 d4 g4','Em':'e3 b3 e4 g4 b4','D':'d3 a3 d4 f#4 a4','Bm':'b2 f#3 b3 d4 f#4','Dmod':'d3 a3 d4 a4 d5'}
ch=lambda c:[hz(n) for n in CH[c].split()]
def hall(): # 1. a warm dance in six-eight: lute, recorder and a soft hand drum
    A=tune('d5:2 f5:1 a5:2 f5:1|g5:1 f5:1 e5:1 d5:3|c5:2 e5:1 g5:2 e5:1|e5:1 d5:1 c5:1 a4:3|d5:2 f5:1 a5:2 b5:1|b5:1 a5:1 g5:1 g5:3|a5:1 g5:1 e5:1 c5:2 e5:1|d5:5 r:1');Ac='Dm Dm C Am Dm G C Dm'.split()
    B=tune('a5:3 c6:2 a5:1|g5:2 a5:1 g5:1 e5:1 c5:1|f5:3 a5:2 f5:1|e5:2 d5:1 e5:3|a5:3 c6:2 a5:1|b5:2 a5:1 g5:2 f5:1|e5:1 d5:1 c5:1 a4:2 c5:1|d5:5 r:1');Bc='F C Dm Am F G Am Dm'.split()
    u=60/76/3;form=[(A,Ac,0),(A,Ac,1),(B,Bc,1),(B,Bc,2)];S=Song(32*6*u);tr=2**(-5/12)
    for s,(m,c,k) in enumerate(form):
        t0=s*48*u
        if k==0:sing(S,'mel',m,t0,u,6,lambda f,d:lute(f),tr,.9)
        else:sing(S,'pipe',m,t0,u,6,lambda f,d:pipe(f,d),tr)
        if k==2:sing(S,'pipe2',[[(n,d) for n,d in b] for b in m],t0,u,6,lambda f,d:pipe(f*.5,d,.8,.03,.8),tr,.6)
        for i,x in enumerate(c):
            f=[q*tr for q in ch(x)];f=[q*2 if q<75 else q for q in f]
            for j,q in enumerate([0,2,3,1,4,3]):S.add('lute',t0+(i*6+j)*u+R.normal(0,.005),lute(f[q]),[1,.55,.6,.8,.55,.55][j]*R.uniform(.9,1))
            if s:
                for j,g in((0,1),(2,.35),(3,.65),(5,.35)):S.add('drum',t0+(i*6+j)*u,tabor if j in(0,3) else tabor2,g)
    S.done('music1',{'mel':(-.15,.55),'pipe':(.18,.8),'pipe2':(.4,.35),'lute':(-.3,.6),'drum':(0,.32)},.32)
def garden(): # 2. slow and quiet, in three: harp, then a low flute
    A=tune('d5:2 b4:1|c5:1 d5:1 e5:1|d5:2 b4:1|a4:3|g4:1 b4:1 d5:1|e5:2 d5:1|c5:1 b4:1 a4:1|g4:3');Ac='G C G D Em C D G'.split()
    B=tune('e5:2 f#5:1|d5:2 b4:1|c5:1 e5:1 d5:1|b4:3|c5:2 b4:1|b4:1 g4:1 e4:1|f#4:1 a4:1 c5:1|b4:3');Bc='Em Bm C G Am Em D G'.split()
    u=60/82;form=[(A,Ac,0),(A,Ac,1),(B,Bc,1),(A,Ac,2)];S=Song(32*3*u)
    for s,(m,c,k) in enumerate(form):
        t0=s*24*u
        if k in(0,2):sing(S,'mel',m,t0,u,3,lambda f,d:harp(f),1,1)
        if k in(1,2):sing(S,'pipe',m,t0,u,3,lambda f,d:pipe(f,d,1,.045,.7),1 if k==1 else .5)
        for i,x in enumerate(c):
            f=ch(x)
            for j,q in enumerate([0,1,2,3,2,1]):S.add('harp',t0+(i*3+j/2)*u+R.normal(0,.008),harp(f[q]),[1,.5,.55,.6,.5,.45][j]*R.uniform(.88,1))
    S.done('music2',{'mel':(-.1,.75),'pipe':(.15,.75),'harp':(-.2,.6)},.45,2.6,.1)
def market(): # 3. a cheerful fair: two recorders over a drone, with drum and tambourine
    A=tune('f#5:1 g5:1 a5:2|d5:1 e5:1 f#5:2|g5:1 f#5:1 e5:1 d5:1|e5:4|f#5:1 g5:1 a5:2|g5:1 e5:1 c5:2|c5:1 d5:1 e5:1 c5:1|d5:4')
    A2=tune('d5:1 e5:1 f#5:2|a4:1 c5:1 d5:2|e5:1 d5:1 c5:1 b4:1|c5:4|d5:1 e5:1 f#5:2|e5:1 c5:1 g4:2|g4:1 b4:1 c5:1 g4:1|a4:4');Ac='D D G C D C C D'.split()
    B=tune('a5:2 b5:1 a5:1|g5:1 b5:1 a5:1 g5:1|f#5:1 a5:1 g5:1 f#5:1|e5:4|g5:1 a5:1 b5:2|a5:1 f#5:1 d5:2|e5:1 d5:1 c5:1 e5:1|d5:4')
    B2=tune('f#5:2 g5:1 f#5:1|d5:1 g5:1 f#5:1 d5:1|d5:1 f#5:1 e5:1 d5:1|b4:4|d5:1 f#5:1 g5:2|f#5:1 d5:1 a4:2|c5:1 b4:1 g4:1 c5:1|a4:4');Bc='D G D Em G D C D'.split()
    u=60/100/2;form=[(A,A2,Ac,0),(A,A2,Ac,1),(B,B2,Bc,1),(B,B2,Bc,2),(A,A2,Ac,3),(A,A2,Ac,2),(B,B2,Bc,2),(B,B2,Bc,2)];S=Song(64*4*u);L=S.L
    k=lambda f:round(f*L)/L
    for f,g in((hz('d3'),1),(hz('a3'),.6),(hz('d2'),.5)):S.add('drone',0,reed(k(f),L)[:S.n],g)
    for s,(m,m2,c,k_) in enumerate(form):
        t0=s*32*u
        if k_==3:sing(S,'mel',m,t0,u,4,lambda f,d:lute(f),1,1)
        else:sing(S,'pipe',m,t0,u,4,lambda f,d:pipe(f,d,1,.04,1.1),1,1,.9)
        if k_==2:sing(S,'pipe2',m2,t0,u,4,lambda f,d:pipe(f,d,1,.04,.9),1,1,.9)
        for i,x in enumerate(c):
            f=ch(x)
            for j,q in enumerate([0,3,1,4]):S.add('lute',t0+(i*4+j)*u+R.normal(0,.004),lute(f[q]),[1,.55,.75,.55][j]*R.uniform(.9,1))
            if k_:
                for j,g in((0,1),(2,.6),(3,.4)):S.add('drum',t0+(i*4+j)*u,tabor if j==0 else tabor2,g)
                for j,g in((1,.6),(2,1),(3,.5)):S.add('tamb',t0+(i*4+j)*u,jingle(),g*R.uniform(.8,1))
    S.done('music3',{'mel':(-.1,.6),'pipe':(.2,.75),'pipe2':(-.35,.45),'lute':(-.3,.5),'drum':(0,.32),'tamb':(.35,.1),'drone':(0,.2)},.3,1.5,.1)
def hearth(): # 4. evening by the fire: a lone lute, two voices, unhurried
    A=tune('a4:3 c5:1|d5:2 e5:2|f5:1 e5:1 d5:2|c5:2 a4:2|b4:3 c5:1|d5:2 b4:2|c5:1 b4:1 a4:1 g4:1|a4:4');Ac='Am Dm Dm Am G G C Am'.split()
    B=tune('e5:3 f5:1|g5:2 e5:2|f5:1 e5:1 d5:1 c5:1|d5:4|e5:2 c5:2|d5:1 c5:1 b4:2|a4:1 b4:1 c5:1 b4:1|a4:4');Bc='C C Dm G Am G Em Am'.split()
    u=60/88;form=[(A,Ac,0),(B,Bc,0),(A,Ac,1),(B,Bc,1)];S=Song(32*4*u)
    for s,(m,c,k) in enumerate(form):
        t0=s*32*u;sing(S,'mel',m,t0,u,4,lambda f,d:lute(f),1,1)
        if k:sing(S,'pipe',m,t0,u,4,lambda f,d:pipe(f,d,1,.05,.6),.5,1)
        for i,x in enumerate(c):
            f=ch(x)
            for j,q in enumerate([0,2,1,3,2,3,1,2] if k else [0,None,2,None,1,3,2,None]):
                if q is not None:S.add('lute',t0+(i*4+j/2)*u+R.normal(0,.009),lute(f[q]),(1 if j==0 else .55)*R.uniform(.88,1))
    S.done('music4',{'mel':(.12,.85),'pipe':(.3,.35),'lute':(-.2,.6)},.38,2.0,.1)
if __name__=="__main__":hall();garden();market();hearth()

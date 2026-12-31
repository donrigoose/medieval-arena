# Victory and defeat: recorded brass, timpani and bells (VCSL and VSCO 2 CE, CC0), and two finished recordings
from real import *
MU=D+'conquest/client/music/';mid=lambda m:440*2**((m-69)/12)
def bank(n):
    b={}
    for f in sorted(glob.glob(MU+n+'-*.mp3')):
        x=dec(f);k=np.where(np.abs(x)>.02*np.max(np.abs(x)))[0][0];b[int(re.search(r'-(\d+)\.',f)[1])]=norm(x[max(0,k-200):],1)
    return b
H,TB_,TI,BE=(bank(n) for n in('horn','trombone','timpani','bells'))
for n,b in(('horn',H),('trombone',TB_)):# are the notes what their names say?
    o=[]
    for k,x in b.items():s=np.abs(np.fft.rfft(x[8000:60000]*np.hanning(52000),1<<18));f=np.arange(len(s))*SR/(1<<18);m=(f>mid(k)*.94)&(f<mid(k)*1.06);o.append(round(1200*np.log2(f[m][np.argmax(s[m])]/mid(k))))
    print(n,'cents off',o)
def note(b,k,d,g=1,rel=.22):
    c=min(b,key=lambda q:abs(q-k));x=pit(b[c],2**((k-c)/12))
    if d is None:return x*g
    n=int((d+rel)*SR)
    if n>len(x)-2000:# hold the note by crossing its middle over itself
        a,z=int(.7*SR),int(len(x)*.8);z=max(z,a+int(.5*SR));f=int(.2*SR);y=x[:z].copy()
        while len(y)<n+f:s=x[a:z].copy();t=np.linspace(0,1,f);y[-f:]=y[-f:]*(1-t)+s[:f]*t;y=np.concatenate([y,s[f:]])
        x=y
    x=x[:n].copy();r=int(rel*SR);x[-r:]*=np.linspace(1,0,r)**1.5;return x*g
class St: # a small stage: every player has a place
    def __init__(s,L):s.y=np.zeros((int(L*SR),2))
    def put(s,at,x,pan=0,g=1):
        a=(pan+1)*np.pi/4;i=int(max(0,at)*SR);n=min(len(x),len(s.y)-i)
        if n>0:s.y[i:i+n]+=np.outer(x[:n]*g,[np.cos(a)*1.3,np.sin(a)*1.3])
    def done(s,name,wet,sec,level,out_=1.):
        n=int(sec*1.3*SR);o=[]
        for c in(0,1):ir=lp(R.standard_normal(n)*np.exp(-6.9*np.arange(n)/(sec*SR)),4000);ir/=np.sqrt(np.sum(ir**2));o.append(hp(s.y[:,c]+fftconvolve(s.y[:,c],ir)[:len(s.y)]*wet,40))
        y=np.stack(o,1);f=int(out_*SR);y[-f:]*=np.linspace(1,0,f)[:,None]**1.4;w=int(.4*SR);r=np.sqrt(np.convolve((y**2).mean(1),np.ones(w)/w,'same')).max();y*=level/r;y=np.tanh(y*1.15)/1.15;save(name,y,'112k');print(name,round(len(y)/SR,2),'s peak',round(np.abs(y).max(),2))
crowd=norm(dec(WS+'battle/army-shout.mp3'),1)
def cheer(st,at,dur,g):
    for r,p,o in((1.0,-.6,1.),(1.08,.6,9.),(.92,0,15.)):
        x=pit(crowd[int(o*SR):],r)[:int(dur*SR)].copy();t=np.linspace(0,1,len(x));x*=np.minimum(1,t/.16)*np.minimum(1,(1-t)/.55);st.put(at,x,p,g)
    for i in range(12):st.put(at+u(.05,dur*.5),cry(.95,1.12),u(-.8,.8),g*u(.5,.9))
def roll(st,k,at,d,g):
    for i in range(int(d*13)):st.put(at+i/13,note(TI,k,None),.1,g*(.35+.65*i/(d*13))*u(.85,1))
def victory():
    x=dec(PP+'jingle_win.ogg',2);s=St(7.2);s.y[:len(x)]+=norm(x,.9);cheer(s,2.6,4.4,.42);s.done('victory1',.1,1.2,.22,1.4)
    s=St(7.);T=[(0,.17,55),(.2,.17,55),(.4,.17,55),(.6,.42,59),(1.05,.42,62),(1.5,.2,60),(1.72,.2,62),(1.95,.45,64),(2.42,2.7,67)]
    for t,d,k in T:
        s.put(t+u(0,.012),note(H,k,d),-.3,.75);s.put(t+u(0,.012),note(H,k,d),.05,.4);s.put(t+u(0,.014),note(TB_,k-12,d),.3,.6)
        if t>=.6 and t<2.4:s.put(t+.01,note(H,k-(4 if k in(59,) else 5 if k in(60,64) else 3),d),-.05,.4)
    for k,b,p in((62,H,-.4),(59,H,-.1),(55,H,.1),(50,TB_,.35),(43,TB_,.45)):s.put(2.42+u(0,.012),note(b,k,2.7),p,.5)
    for t,k in((0,43),(.6,43),(1.05,50),(1.5,43),(1.95,50)):s.put(t,note(TI,k,None),.1,.6)
    roll(s,43,2.42,1.5,.5);s.put(2.42,note(TI,43,None),0,1);cheer(s,2.5,4.2,.4);s.done('victory2',.3,1.8,.22,1.5)
    s=St(7.4)
    for j in range(3):
        for i,k in enumerate((79,78,76,74,72,71,69,67)):s.put((j*8+i)*.235+u(-.012,.012),note(BE,k-5,None),(-.6,-.4,-.2,0,.1,.3,.45,.6)[i],.42*u(.85,1.05))
    s.put(5.64,note(BE,62,None),0,.8);cheer(s,.7,6.,.5);s.done('victory3',.25,2.4,.2,1.8)
def defeat():
    x=dec(PP+'jingle_lose.ogg',2);s=St(5.4);s.y[:len(x)]+=norm(x,.9);s.done('defeat1',.3,2.2,.2,1.2)
    s=St(8.4);q=[(0,1.35,(43,50),(58,)),(1.45,1.35,(39,46),(55,)),(2.9,1.35,(41,48),(53,)),(4.35,2.9,(43,50),(50,55))]
    for t,d,lo,hi in q:
        for k,p in zip(lo,(.45,.25)):s.put(t+u(0,.02),note(TB_,k,d,rel=.5),p,.5)
        for k in hi:s.put(t+u(0,.02),note(H,k,d,rel=.5),-.3,.7);s.put(t+.02,note(H,k,d,rel=.5),-.05,.35)
        s.put(t,note(TI,lo[0],None),.1,.85);s.put(t+.36,note(TI,lo[0],None),.1,.4)
    s.done('defeat2',.45,2.8,.19,2.4)
    s=St(8.6)
    for i in range(3):s.put(i*2.25,note(BE,52,None),0,1);s.put(i*2.25+.01,note(BE,40,None),0,.5)
    s.put(.2,lp(note(TB_,40,6.,rel=1.5),500),.3,.3);s.put(4.5,note(TI,40,None),.1,.8);s.done('defeat3',.5,3.2,.19,2.6)
if __name__=="__main__":victory();defeat()

# Battle sounds built from public-domain (CC0) recordings. Sources: art/sound/CREDITS.md
from synth import *
from music import Song
import glob,re
D='/home/claude/work/dl/';CQ=D+'conquest/client/sounds/';PP=D+'paytoplayapp/Assets/ThemePack/fantasy_kingdom_a/audio/';SK=D+'sidekick-sounds/sword/';HO=D+'ari_horse_game/unity/Assets/Sound/Resources/Sound/';WS=D+'war-scrolls/public/sounds/';KA=D+'free-sfx-library/sounds/stargate-sample-pack/karoryfer/'
def dec(f,ch=1):
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac',str(ch),'-ar',str(SR),'-'],capture_output=True,check=True).stdout,'<f4').astype(float);return x if ch==1 else x.reshape(-1,2)
def group(p):
    o=[]
    for f in sorted(glob.glob(p)):
        try:x=dec(f)
        except subprocess.CalledProcessError:continue # one published file is damaged
        if len(x)<200:continue
        x=x/np.max(np.abs(x));k=np.where(np.abs(x)>.02)[0];x=x[max(0,k[0]-60):k[-1]+200].copy();n=min(300,len(x)//3);x[-n:]*=np.linspace(1,0,n);o.append(x)
    assert o,p;return o
def pit(x,r):n=int(len(x)/r);return np.interp(np.arange(n)*r,np.arange(len(x)),x)
def top(x):return int(np.argmax(np.convolve(np.abs(x),np.ones(200)/200,'same')))/SR
u=R.uniform
class Pick: # never the same take twice running
    def __init__(s,l):s.l=l;s.k=-1
    def __call__(s,lo=.95,hi=1.05):
        i=int(R.integers(len(s.l)));i=(i+1)%len(s.l) if i==s.k and len(s.l)>1 else i;s.k=i;return pit(s.l[i],u(lo,hi))
P=lambda p:Pick(group(p))
spsw=P(SK+'chop/spear-swing*');spcl=P(SK+'clash/spear-katana*');leath=P(CQ+'hit-leather*');mail=P(CQ+'hit-mail*');plate=P(CQ+'hit-plate*');wood_=P(PP+'sfx_imp_spear*');swsw=P(CQ+'swing-sword*');impsw=P(PP+'sfx_imp_sword*');blade=Pick(group(SK+'clash/seax-norse*')+group(SK+'clash/norse-sword*')+group(CQ+'clash*'))
hoofs=P(HO+'Hoof/Grass/gallop*');whin=P(HO+'Horse/Voice/whinny*');bow=P(CQ+'arrow-[0-9]*');bow2=P(PP+'sfx_atk_rowan*');arrow=P(PP+'sfx_imp_arrow*');fly=Pick(group(SK+'flyby/*heavy-arrow-pass-*')+group(SK+'flyby/crossbow-bolt-passby*'))
cry=Pick(group(CQ+'human-attack*')+group(CQ+'human-rough-attack*'));die=Pick(group(CQ+'human-death*')+group(CQ+'human-rough-death*')+group(CQ+'human-hurt*'));fall=P(CQ+'fall-armoured*')
def beat():
    h=hoofs(.7,.9);t=thud(.12,u(85,110),.5);n=max(len(h),len(t));return norm(np.pad(h,(0,n-len(h)))+.55*np.pad(t,(0,n-len(t))))
def hit(sw,at,*parts):# the swing peaks just before the blow lands
    s=sw;return [(max(0,at-top(s)-.02),s,.45)]+[(at+d,x,g) for d,x,g in parts]
def out(name,L,parts,wet=.07):
    x=mix(L,*parts);x=room(hp(x,55),.35,wet,3500);x=norm(x,1);x=np.tanh(1.6*x);save('hit-'+name,fin(x),'80k')
def attacks():
    for v in 'abcde':
        out('spear1'+v,.8,hit(spsw(),.1,(0,leath(.85,1),.9),(0,wood_(.95,1.12),.7)))
        out('spear2'+v,.8,hit(spsw(),.09,(0,spcl(.9,1.05),1),(.01,mail(.85,1),.45),(0,plate(.85,1),.5)))
        out('spear3'+v,.9,hit(spsw(),.13,(0,leath(.85,1),.8),(.01,mail(.85,1),.4),(0,wood_(.9,1.1),.5))+[(.0,cry(.86,1.),.85)])
        out('knight1'+v,.95,hit(swsw(),.13,(0,impsw(.9,1.05),1),(0,plate(.75,.9),.7),(.02,mail(.8,.95),.35)))
        out('knight2'+v,.9,hit(swsw(),.11,(0,blade(.84,1),1),(.0,plate(.8,.95),.35),(u(.16,.24),blade(.9,1.1),.4)))
        g=u(.95,1.05);out('knight3'+v,1.2,[(t*g,beat(),a) for t,a in((0,.7),(.075,.6),(.16,.9),(.36,.75),(.435,.65),(.52,1))]+hit(swsw(),.3,(0,blade(.82,.96),.9),(0,plate(.75,.9),.6),(.02,mail(.8,.95),.5)))
        out('archer1'+v,.8,[(0,bow(.85,1),1),(.0,bow2(.95,1.05),.4),(.06,fly(.95,1.15),.3)])
        out('archer2'+v,1.1,[(u(0,.2),bow(.82,1.08),u(.5,.95)) for _ in range(6)]+[(.05+u(0,.25),fly(.85,1.15),u(.3,.5)) for _ in range(4)],.12)
        out('archer3'+v,1.,[(0,bow(.85,1),.75),(0,bow2(.95,1.05),.3),(.05,fly(1,1.15),.2),(.27+u(-.02,.03),arrow(.95,1.1),.95)])
def falls():
    for v in 'abcde':x=die(.86,1.);out('fall'+v,1.7,[(0,x,.75),(min(.5,len(x)/SR*.7),fall(.85,1),.7)],.12)
class Field(Song): # like a song, but every sound has its own place left to right
    def put(s,at,x,g,pan):a=(pan+1)*np.pi/4;s.add('l',at,x,g*np.cos(a));s.add('r',at,x,g*np.sin(a))
    def end(s,name,level,wet,sec,bright,br='96k'):
        n=int(sec*1.4*SR);o=[]
        for b in('l','r'):
            ir=lp(R.standard_normal(n)*np.exp(-6.9*np.arange(n)/(sec*SR)),2600);ir/=np.sqrt(np.sum(ir**2));w=np.fft.irfft(np.fft.rfft(s.b[b])*np.fft.rfft(np.pad(ir,(0,s.n-n))),s.n);o.append(lp(hp(np.tile(s.b[b]*(1-wet*.5)+w*wet,2),70),bright)[s.n:])
        y=np.stack(o,1);y*=level/np.sqrt(np.mean(y**2));y=np.tanh(y*1.25)/1.25;k=int(.25*SR);save(name,np.concatenate([y[-k:],y,y[:int(.5*SR)]]),br);print(name,s.n/SR,'peak',round(np.abs(y).max(),2))
def ride(F,t0,dur,g,pan0,pan1): # a rider crossing the field
    t=0
    while t<dur:
        for d in(0,.085,.18):p=(t+d)/dur;F.put(t0+t+d+u(-.008,.008),beat(),g*np.sin(np.pi*min(1,max(0,p)))**.7*u(.8,1),pan0+(pan1-pan0)*p)
        t+=.44
def field():
    crowd=norm(dec(WS+'battle/army-shout.mp3'));crowd=crowd[4000:-4000].copy();f=int(1.2*SR);crowd[:f]*=np.linspace(0,1,f)**.5;crowd[-f:]*=np.linspace(1,0,f)**.5
    def mob(F,rates,g):
        for r,pan in rates:
            x=pit(crowd,r);step=(len(x)-f)/SR;t=u(0,8)
            for k in range(int(np.ceil(F.L/step))):F.put(t+k*F.L/np.ceil(F.L/step),x,g,pan)
    # far: the armies across the field. near: the press of the fight itself, louder the harder the fighting
    F=Field(36.);mob(F,((.78,-.7),(.84,.6)),.5)
    for _ in range(26):F.put(u(0,36),lp(blade(.75,.95),2600),u(.1,.35),u(-.9,.9))
    for _ in range(9):F.put(u(0,36),lp(cry(.72,.9),1800),u(.25,.5),u(-.9,.9))
    F.put(9.,lp(whin.l[0],2500),.35,-.6);F.put(26.,lp(pit(whin.l[1],.93),2300),.3,.7);ride(F,14.,5.,.3,-.8,.6)
    F.end('field',.085,.65,2.2,5200)
    F=Field(31.);mob(F,((.86,-.6),(.93,.7),(.8,0)),.42)
    for i in range(31*5):F.put(i/5+u(0,.2),(blade if u(0,1)<.7 else spcl)(.8,1.08),u(.12,.5)**1.2,u(-.95,.95))
    for i in range(31*3):F.put(i/3+u(0,.3),(plate if u(0,1)<.5 else mail if u(0,1)<.6 else wood_)(.75,1),u(.15,.5),u(-.95,.95))
    for i in range(52):F.put(u(0,31),cry(.78,1.02),u(.25,.65),u(-.9,.9))
    for i in range(15):F.put(i*2.07+u(0,1),die(.8,.98),u(.25,.5),u(-.8,.8));F.put(i*2.07+u(.3,1.4),fall(.85,1),u(.3,.5),u(-.8,.8))
    ride(F,2.,4.5,.5,.9,-.7);ride(F,13.,4.,.45,-.9,.5);ride(F,22.,5.5,.5,.6,-.9);F.put(6.2,whin.l[1],.4,-.5);F.put(17.5,whin.l[0],.4,.5)
    F.end('melee',.13,.3,1.1,9000)
def drums(): # war drums, played on recorded medieval drums, with low horns
    big=norm(dec(KA+'percussion/medieval_drum_24.wav'));mid=norm(dec(KA+'percussion/medieval_drum_20.wav'));kick=norm(dec(KA+'kicks/kick_marching_20_old.wav'));q=60/100;S=Field(24*4*q)
    big=small(big,1.8,.55);mid=small(mid,1.6,.5)
    A=[(0,big,1),(.75,mid,.45),(1,mid,.6),(1.5,big,.75),(2,big,.95),(2.75,mid,.45),(3,mid,.7),(3.5,mid,.5)];B=[(0,big,1),(.5,mid,.5),(1,big,.8),(1.5,mid,.55),(1.75,mid,.45),(2,big,1),(2.5,mid,.6),(3,big,.8),(3.25,mid,.5),(3.5,mid,.6),(3.75,mid,.7)];C=[(0,big,1),(2,big,.8),(3,mid,.5),(3.5,mid,.45)]
    for b in range(24):
        for t,x,g in(C if b%12<2 else A if b%4<3 else B):S.put((b*4+t)*q+u(-.006,.006),pit(x,u(.985,1.015)),g*u(.88,1),0 if x is big else (.35 if int(t*4)%2 else -.35))
        if b%12>=4:
            for t in np.arange(0,4,.5):S.put((b*4+t)*q,pit(kick,1.5),.16+.1*(t%1==0),.15)
    for b,f in((4,110),(8,110),(10,146.8),(16,110),(20,98),(22,110)):
        x=horn([(0,4.4*q if b!=20 else 6*q,f,1),(0,4.4*q if b!=20 else 6*q,f*1.4983,.45)],3.2,.004,.03);S.put(b*4*q,x,.38,-.25);S.put(b*4*q+.03,pit(x,.5015)[:len(x)],.25,.3)
    S.end('battle1',.125,.28,1.6,9000)
def loop_exact(f,name,L,level):# already seamless: only repeat its ends
    x=dec(f,2);n=len(x) if L is None else int(L*SR);x=x[:n];x=x*level/np.sqrt(np.mean(x**2));x=np.tanh(x*1.1)/1.1;save(name,np.concatenate([x[-int(.25*SR):],x,x[:int(.5*SR)]]),'112k');print(name,n/SR,'peak',round(np.abs(x).max(),2))
def loop_find(f,name,lo,hi,level):# find two places that sound alike and join them there
    x=dec(f,2);m=x.mean(1);h=1024;w=np.array([np.abs(np.fft.rfft(m[i:i+4096]*np.hanning(4096)))[4:400] for i in range(0,len(m)-4096,h)]);w=np.log1p(w*3);w=w-w.mean(1,keepdims=True);w/=np.linalg.norm(w,axis=1,keepdims=True)+1e-9;K=int(3*SR/h);best=(-1,)
    for a in range(int(1*SR/h),int(14*SR/h)):
        for b in range(a+int(lo*SR/h),min(a+int(hi*SR/h),len(w)-K-1)):
            if b>=len(w)-K:break
            if (w[a]*w[b]).sum()<.82:continue
            c=(w[a:a+K]*w[b:b+K]).sum()/K
            if c>best[0]:best=(c,a,b)
    c,a,b=best;a*=h;b*=h;q=int(.6*SR);ref=m[a:a+q];r=[np.dot(ref,m[b+d:b+d+q])/(np.linalg.norm(m[b+d:b+d+q])+1e-9) for d in range(-900,900,2)];b+=-900+2*int(np.argmax(r))
    n=b-a;y=x[a:b].copy();F=int(.5*SR);t=np.linspace(0,1,F)[:,None];y[:F]=x[b:b+F]*(1-t)+y[:F]*t;y*=level/np.sqrt(np.mean(y**2));y=np.tanh(y*1.1)/1.1;save(name,np.concatenate([y[-int(.25*SR):],y,y[:int(.5*SR)]]),'112k');print(name,round(n/SR,4),'match',round(c,3),'peak',round(np.abs(y).max(),2))
if __name__=='__main__':
    for f in glob.glob(OUT+'/*.mp3'):
        if re.search(r'/(spear|knight|archer|hit-|count[23]|start[23])',f):os.remove(f)
    attacks();falls();field();drums()
    loop_exact(PP+'mus_battle_loop.ogg','battle2',None,.12);loop_exact(PP+'mus_runner_march_loop.ogg','battle3',None,.12);loop_exact(WS+'battle/war-drums-rec.mp3','sudden2',None,.13)
    loop_find(WS+'music/music-feast.mp3','music5',50,85,.1);loop_find(WS+'music/music-bard.mp3','music6',50,85,.1);loop_find(WS+'music/music-inn.mp3','music7',50,85,.1)

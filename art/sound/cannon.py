# Cannon sounds for Yuan Chonghuan's barrage, five ways, from public-domain (CC0) recordings. Sources: art/sound/CREDITS.md
# gun<set><take>: one gun firing. ball<set><take>: one ball landing. Run in an empty folder; also writes a whole barrage of each set to listen to
from synth import *
D='/home/claude/work/dl/';B=D+'CC0-Public-Domain-Sounds/';u=R.uniform
def dec(f):x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'<f4').astype(float);x=x/np.max(np.abs(x));k=np.where(np.abs(x)>.05)[0][0];return x[max(0,k-90):] # starts right on the blow
def pit(x,r):n=int(len(x)/r);return np.interp(np.arange(n)*r,np.arange(len(x)),x)
def end(x,L,f=.5):x=x[:int(L*SR)].copy();n=int(min(f,L)*SR);n=min(n,len(x));x[-n:]*=np.linspace(1,0,n)**1.5;return x
bang=lambda *n:[dec(f'{B}25-CC0-bang-sfx/{k}.ogg') for k in n];rock=lambda *n:[dec(f'{B}75-cc0-breaking-falling-hit-sfx/bfh1_rock_{k}.ogg') for k in n]
gun=dec(D+'streamerbot-raidbeacon/assets/audio/cannon_fire.ogg');boom=dec(D+'war-scrolls/public/sounds/battle/explosion.mp3');deep=dec(B+'50-cc0-sci-fi-sfx/explosion_01.ogg');dull=dec(B+'50-cc0-sci-fi-sfx/explosion_02.ogg');roll=dec(B+'100-cc0-sfx-2/sfx100v2_thunder_01.ogg')
can=bang('cannon_01','cannon_02','cannon_03','cannon_04','cannon_05');low=bang('bang_03','bang_09','bang_10');snap=bang('bang_01','bang_02','bang_06');fire=bang('fw_01','fw_03','fw_05');spark=bang('fw_02','fw_04')
rub=rock('falling_01','falling_03','breaking_01');clod=rock('falling_02','falling_08','falling_09')
def hum(x,drive=2.6):return small(x,drive,.8) # overtones, so the deep part is heard on a phone speaker
def level(x): # every set equally loud to the ear: the band a phone plays, over the loudest third of a second
    e=np.convolve(bp(x,180,4500)**2,np.ones(int(.3*SR))/int(.3*SR),'same')**.5;return x/e.max()
def out(name,L,parts,wet,sec,bright,top=.22):
    x=mix(L,*parts);x=room(hp(x,42),sec,wet,bright);x=level(x)*top;x=np.tanh(x*1.5)/1.5;x=end(x,min(L+.25,len(x)/SR),.6);x=x/max(1,np.abs(x).max()/.97);save(name,x);return x
def earth(k,g=1.):return [(.03,pit(clod[k],u(.6,.75)),.35*g),(.09,lp(pit(rub[k],u(.65,.8)),3500),.4*g)] # soil and stones coming down
def fall(d=.55): # a ball coming in: a falling whistle of air
    t=T(d);q=t/d;p=2*np.pi*np.cumsum(1250-650*q)/SR;n=nz(d);return norm((bp(n,500,1900)*.8+np.sin(p+1.5*np.sin(2*np.pi*31*t))*.22)*q**2.2*np.minimum(1,(1-q)*30))
fast=lambda x,k=1.6:x*np.exp(-k*np.arange(len(x))/SR) # dies away sooner, so ten in a row stay ten
SETS={}
def make(i,name,g,b):SETS[i]=(name,[g(k) for k in range(3)],[b(k) for k in range(3)])
if __name__=='__main__':
    make(1,'Field gun',lambda k:out(f'gun1{"abc"[k]}',1.9,[(0,hum(pit(gun,u(.95,1.1))),1),(0,pit(can[(0,3,1)[k]],u(.85,.95)),.5)],.1,.8,3000),
        lambda k:out(f'ball1{"abc"[k]}',1.2,[(0,hum(pit(low[k],u(.6,.7))),1),(0,thud(.3,75,.3),.6)]+earth(k),.06,.4,3000))
    make(2,'Bronze gun',lambda k:out(f'gun2{"abc"[k]}',1.5,[(0,pit(can[(0,3,0)[k]],u(.72,.86)),1),(0,thud(.3,82,.5),.6),(.005,modes(1.1,[196,331,522,790],[4,5,7,10],[1,.7,.4,.2]),.05)],.1,.6,4500),
        lambda k:out(f'ball2{"abc"[k]}',1.1,[(0,pit(snap[k],u(.62,.75)),1),(0,thud(.25,90,.4),.5),(.02,pit(rub[2],u(.8,1)),.45)]+earth(k,.6),.06,.4,4000))
    make(3,'Great bombard',lambda k:out(f'gun3{"abc"[k]}',2.6,[(0,fast(hum(pit(boom,u(.68,.8)))),1),(0,fast(hum(pit(deep,u(.6,.72)))),.8),(0,pit(can[(0,3,0)[k]],.7),.8),(.25,pit(roll[int(.75*SR):],u(.85,1)),.28)],.12,1.3,2400),
        lambda k:out(f'ball3{"abc"[k]}',1.9,[(0,hum(pit(dull,u(.55,.68))),1),(0,hum(pit(deep,u(.8,.95))),.6),(0,pit(snap[k],.6),.75)]+earth(k,1.3)+[(.3,lp(pit(rub[(k+1)%3],.6),2600),.3)],.1,.8,2600))
    make(4,'Thunder and whistle',lambda k:out(f'gun4{"abc"[k]}',2.2,[(0,lp(hum(pit(gun,u(.8,.92))),1500),1),(.12,lp(pit(can[1],.55),1100),.5),(.2,pit(roll[int(.75*SR):],u(.9,1.1)),.5),(1.5-.58,fall(),u(.14,.2))],.2,1.6,1800),
        lambda k:out(f'ball4{"abc"[k]}',1.2,[(0,pit(low[k],u(.7,.8)),1),(0,pit(snap[k],u(.8,.9)),.6),(0,thud(.3,80,.4),.6)]+earth(k),.07,.5,3500))
    make(5,'Powder and sparks',lambda k:out(f'gun5{"abc"[k]}',1.5,[(0,pit(can[(4,2,4)[k]],u(.85,1)),1),(0,pit(fire[k],u(.8,.95)),.7),(0,thud(.2,105,.5),.45),(.1,end(pit(spark[0],u(.9,1.1)),.8),.22)],.08,.5,6000),
        lambda k:out(f'ball5{"abc"[k]}',1.2,[(0,pit(fire[(k+1)%3],u(.68,.8)),1),(0,thud(.25,95,.4),.5),(.05,end(pit(spark[1][int(.3*SR):],u(.9,1.1)),.9),.3)]+earth(k,.7),.06,.4,5000))
    for i,(name,g,b) in SETS.items(): # as in a battle: ten guns .35 s apart, each ball 1.5 s in the air
        y=[]
        for n in range(10):
            for at,l,v in((n*.35,g,.62),(1.5+n*.35,b,.8)):y.append((at,pit(l[int(R.integers(3))],u(.94,1.06)),v))
        x=mix(7.2,*y);x=np.tanh(x*1.1)/1.1;x=end(x/np.abs(x).max()*.93,7.2,.8);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','128k',f'Cannon {i} - {name}.mp3'],input=x.astype('<f4').tobytes(),check=True)
        rm=lambda x:20*np.log10(np.sqrt(np.mean(bp(x,180,4500)**2)));print(i,name,'gun',[round(len(q)/SR,2) for q in g],'peak',[round(np.abs(q).max(),2) for q in g+b],'barrage level',round(rm(x),1))

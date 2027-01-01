# "Your hero card is ready", five ways. Our own, no recordings. Notes come from the key of the battle music (E minor / G major).
# Run in an empty folder. ready<n>.npy is the sound; the mp3s play it alone, then over the battle
from synth import *
import importlib.util,sys
exec(open(__file__.replace('ready.py','music.py')).read().split('\ndef hall()')[0]) # lute, harp, pipe, jingle
_mix=mix
def ease(x,n=4400):x=np.array(x,float);n=min(n,len(x)//3);x[-n:]*=np.cos(np.linspace(0,np.pi/2,n))**2;return x # no note may end with a click
def mix(L,*parts):return ease(_mix(L,*[(at,ease(x[:max(1,int((L-at)*SR))]),g) for at,x,g in parts]),13000)
u=R.uniform;A='/home/claude/repo/medieval-arena-app/sounds/'
def soft(f,d=1.1,k=5.,air=.12): # a small bell with a round start
    t=T(d);return norm((np.sin(2*np.pi*f*t)+.34*np.sin(2*np.pi*2*f*t)*np.exp(-t*4)+.16*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*9)+air*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*22))*np.exp(-t*k)*np.minimum(1,t/.006))
def glow(f,d=.8):t=T(d);e=np.sin(np.pi*np.minimum(1,t/d))**1.6;return norm(sum(np.sin(2*np.pi*f*r*(1+.002*i)*t+i)/(1+i) for i,r in enumerate((1,1.004,2)))*e) # a warm swell underneath
def sparkle(d=.7,g=1):return mix(d+.3,*[(u(0,d)**1.2,np.sin(2*np.pi*u(4200,7600)*T(.16))*np.exp(-T(.16)*34),g*u(.4,1)) for _ in range(9)])
def done(x,wet=.2,sec=.9,bright=6000):x=room(hp(x,140),sec,wet,bright);x=x[:int(1.9*SR)];x[-9000:]*=np.linspace(1,0,9000)**1.5;x[:66]*=np.linspace(0,1,66);return norm(x,.8)
G4,B4,D5,E5,G5,B5,D6,G6=[hz(n) for n in('g4','b4','d5','e5','g5','b5','d6','g6')]
# the card turning over, which the user picked; every option starts with it and the reward lands as the card snaps face up at .15 s
FLIP=[(0,norm(swish(.16,900,5200,.6)),.34),(.12,norm(bp(nz(.03),1200,5000)*np.exp(-T(.03)*160)),.3)]
flip=lambda k:[(at,x,g*k) for at,x,g in FLIP] # k evens the flip out between the options
coin=[(.15,norm(modes(.3,[B5,B5*2.76,B5*4.1],[16,26,40],[1,.35,.18],.001)),.6),(.235,norm(modes(1.1,[G6,G6*2.02,G6*2.76],[6.5,14,24],[1,.22,.14],.001)),.68),(.235,soft(G5,.9,6),.42)]
S={
 1:('Two chimes',done(mix(1.6,*flip(2.4),(.17,soft(G5,1.2,4.6),.85),(.25,soft(D6,1.2,5),.6)),.16)), # the one from the first round
 2:('Gold coin',done(mix(1.4,*flip(1.4),*coin),.14,.6)),
 3:('Harp',done(mix(1.7,*flip(1.85),*[(.15+i*.055,norm(harp(f)),.5+.16*i) for i,f in enumerate((B4,D5,G5))],(.33,norm(harp(B5)),.5)),.2)),
 4:('Golden bells',done(mix(1.7,*flip(2.2),(.15,soft(D5),.7),(.27,soft(G5,1.4,3.8),1),(.27,soft(B5,1.1,5),.3),(.3,sparkle(.4),.05)),.2)),
 5:('One soft note',done(mix(1.6,*flip(2.25),(.15,soft(G5,1.3,4.2,.05),.9),(.15,glow(G4,.8),.25)),.24,1.1,4500)),
}
CHOSEN=3 # the user picked Harp
if __name__=='__main__':
    dec=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',A+f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'<f4').astype(float)
    L=int(8.2*SR);rms=lambda x:np.sqrt(np.mean(x**2));m=dec('music1.mp3')[int(12*SR):][:L];b=dec('battle3.mp3')[int(8*SR):][:L];bed=m/rms(m)*.055+b/rms(b)*.06
    for i,(name,x) in S.items():
        pk=np.abs(x).max();e=np.convolve(bp(x,250,7000)**2,np.ones(8820)/8820,'same')**.5;x=x*(.115/e.max());np.save(f'ready{i}.npy',x.astype('f4')) # all equally loud to the ear
        y=np.zeros(int(13.5*SR));
        for at in(.3,2.6):k=int(at*SR);y[k:k+len(x)]+=x*1.25
        s=int(4.9*SR);f=np.ones(L);f[:SR//2]=np.linspace(0,1,SR//2);f[-SR:]=np.linspace(1,0,SR);y[s:s+L]+=bed*f
        for at in(7.2,10.2):k=int(at*SR);y[k:k+len(x)]+=x
        y=np.tanh(y);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','160k',f'Card flip {i} - {name}.mp3'],input=y.astype('<f4').tobytes(),check=True)
        print(i,name,'length',round(len(x)/SR,2),'peak',round(np.abs(x).max(),2),'above battle dB',round(20*np.log10(e.max()*(.115/e.max())/rms(bp(bed,250,7000))),1),'mix peak',round(np.abs(y).max(),2))
        if i==CHOSEN:save('ready1',x)

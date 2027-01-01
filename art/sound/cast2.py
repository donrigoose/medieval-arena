# Not in the game: none of these were chosen, kept in case hero sounds come back
# Using a hero card, and the quiet sound while its power lasts: five choices made only from recordings (CC0, see CREDITS.md).
# Run in an empty folder: makes a demo of each. "save N" also writes choice N to sounds/cast1.mp3 and sounds/glow1.mp3
from synth import *
import glob,re,sys
DL='/home/claude/work/dl/';V=DL+'v/VCSL/';Z=V+'Chordophones/Zithers/Psaltery, Bowed and Plucked/';O=DL+'VSCO/';A='/home/claude/repo/medieval-arena-app/sounds/'
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'<f4').astype(float)
def one(g):p=sorted(glob.glob(g));assert p,g;return dec(p[0])
def onset(x,a=.12):e=np.convolve(np.abs(x),np.ones(100)/100,'same');return x[max(0,np.where(e>a*e.max())[0][0]-60):].copy()
def pit(x,r):n=int(len(x)/r);return np.interp(np.arange(n)*r,np.arange(len(x)),x)
PC=dict(zip(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'],range(12)));hz=lambda m:440*2**((m-69)/12)
def pitch(x,pc): # the true pitch of a recording whose note name is known but not its octave
    m=x[len(x)//6:len(x)//6+2**16];N=2**19;s=np.abs(np.fft.rfft(m*np.hanning(len(m)),N));best=(0,0)
    top=lambda f,w=.04:s[int(f*(1-w)*N/SR):int(f*(1+w)*N/SR)+1]
    for o in range(3,8):
        f=hz(pc+12*o);h=top(f).max()+.5*top(2*f).max()+.3*top(3*f).max()-.6*top(f*1.5).max()
        if h>best[0]:best=(h,f)
    f=best[1];i=int(f*.96*N/SR);return (i+np.argmax(top(f)))*SR/N
def bank(g,rx=r'_([A-G]#?)\d'):
    b=[]
    for p in sorted(glob.glob(g)):x=dec(p);b.append((pitch(x,PC[re.search(rx,p)[1]]),x/np.max(np.abs(x))))
    return b
def note(b,f):q,x=min(b,key=lambda y:abs(np.log(y[0]/f)));return pit(x,f/q)
G3,D4,G4,B4,D5,G5,B5,D6=[hz(m) for m in(55,62,67,71,74,79,83,86)]
def fades(x,a,b):x=x.copy();a,b=int(a*SR),int(b*SR);x[:a]*=np.sin(np.linspace(0,np.pi/2,a));x[-b:]*=np.cos(np.linspace(0,np.pi/2,b));return x
card=fades(onset(dec(DL+'free-sfx-library/sounds/jinglescript-sfx/card-place-1.wav'))[:int(.3*SR)],.001,.1);card=hp(card/np.abs(card).max(),120)
def first(*parts,L=1.9):
    x=mix(L,(0,card,.75),*[(at,fades(p[:int((L-at)*SR)],.001,min(.5,len(p)/SR/3)),g) for at,p,g in parts]);return fades(x,.001,.5)
LN=8.;n=int(LN*SR)
def ring(*parts): # lays recordings round a loop; whatever passes the end comes back at the start, so there is no seam
    y=np.zeros(n)
    for at,x,g in parts:np.add.at(y,(int(at*SR)+np.arange(len(x)))%n,x*g)
    return y
def even(x,win=.35,k=.7):e=np.sqrt(np.convolve(np.r_[x,x,x]**2,np.ones(int(win*SR))/int(win*SR),'same'))[len(x):2*len(x)];return x/(e+1e-3*e.max())**k # levels out the loud and quiet moments of a player
def bed_of(x,start=1.):X=1.;seg=even(x[int(start*SR):int((start+LN+X)*SR)]);seg=seg/np.sqrt(np.mean(seg**2));return ring((0,fades(seg,X,X),1))
harp=bank(V+'Chordophones/Composite Chordophones/Folk Harp/*_v2_*');pluck=bank(Z+'Pluck/*');bow=bank(Z+'LongBow/*')
glass=bank(V+'Idiophones/Friction Idiophones/Wine Glasses/Sustains/Fast/*',r'_([A-G]#?)\d_Fast')
vt=bank(O+'Strings/Violin Section/Trem/*_v1.wav',r'Trem_([A-G]#?)\d');vs=bank(O+'Strings/Violin Section/susVib/*_v2.wav',r'susVib_([A-G]#?)\d')
vt=[(hz(round(69+12*np.log2(f/440))),x) for f,x in vt] # a section trembling is hard to measure; the players were in tune
M=V+'Idiophones/Struck Idiophones/Mark Trees/Legacy/windchimes_'
print('glass',[round(f) for f,_ in glass],'bow',[round(f) for f,_ in bow],'violins',[round(f) for f,_ in vt],'harp',[round(f) for f,_ in harp][::3])
g1=sum(g*bed_of(note(glass,f),s) for f,g,s in((D5,.7,2),(G5,.9,3),(B5,.5,2),(D6,.35,1)))
chimes=dec(M+'random.wav');cw=lp(hp(chimes[int(5*SR):int(14*SR)],1200),9000)
bows=[(i*2.,f,g) for i,(f,g) in enumerate(((D5,1),(G4,.9),(B4,.9),(G4,.8)))]
g3=ring(*[(at,fades(note(bow,f)[:int(3.6*SR)],.9,1.3),g) for at,f,g in bows],*[(at+1.,fades(note(bow,f)[:int(3.4*SR)],1.,1.2),.5) for at,f in((0,G4),(2,D5),(4,G5),(6,D5))]);g3=lp(np.r_[g3,g3],4200,1)[n:] # takes the edge off the bow
fire=dec(glob.glob(DL+'conquest/client/sounds/campfire-loop-1*')[0]);fw=hp(fire[int(9*SR):int(18*SR)],180);fw=fw/np.abs(fw).max();fw=np.tanh(fw*5)/5
flame=onset(dec(DL+'CC0-Public-Domain-Sounds/80-CC0-RPG-SFX/spell_fire_04.ogg'),.05);flame/=np.abs(flame).max()
g5=sum(g*bed_of(note(vt,f),.6) for f,g in((G4,.8),(B4,.7),(D5,.8),(G5,.5)))
up=dec(M+'fastAsc1.wav');up=up/np.abs(up).max()
strum=lambda b,ns,gap,g=.5:[(.06+i*gap,onset(note(b,f)),g*(.8+.06*i)) for i,f in enumerate(ns)]
S={1:('Harp and glass',first(*strum(harp,(G3,D4,G4,B4,D5,G5),.028)),g1),
 2:('Wind chimes',first((.05,onset(up,.04),.6),*strum(harp,(G4,D5),.03,.3)),ring((0,fades(cw/np.abs(cw).max(),1,1),1))),
 3:('Bowed psaltery',first(*strum(pluck,(G4,D5,G5),.04,.6)),g3),
 4:('Flame',first((.04,flame,.8)),ring((0,fades(fw,1,1),1))),
 5:('Strings',first(*[(.05,fades(note(vs,f)[int(.05*SR):int(1.5*SR)],.07,.9),.4) for f in(G4,B4,D5,G5)],(.1,onset(up,.04),.12)),g5)}
if __name__=='__main__':
    pick=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[1]=='save' else 0
    rms=lambda x:np.sqrt(np.mean(x**2));band=lambda x:bp(x,250,9000);db=lambda a,b:float(round(20*np.log10(a/b),1))
    L=int(13*SR);m=dec(A+'music1.mp3')[int(12*SR):][:L];b=dec(A+'battle3.mp3')[int(8*SR):][:L];bed=m/rms(m)*.055+b/rms(b)*.06
    for k,(name,c,y) in S.items():
        e=np.convolve(band(c)**2,np.ones(8820)/8820,'same')**.5;c=c*.14/e.max();c=np.tanh(c/.8)*.8;y=y*.03/rms(band(y));y=np.tanh(y/.3)*.3
        if k==pick:p=int(.25*SR);save('cast1',c);save('glow1',np.concatenate([y[-p:],y,y[:int(.5*SR)]]),'96k')
        def use(out,at,d):
            i=int(at*SR);out[i:i+len(c)]+=c;a=int((at+.15)*SR);z=int((d+1.5)*SR);tt=np.arange(z)/SR;v=(1-np.exp(-tt/.3))*np.where(tt<d,1,np.exp(-(tt-d)/.35));v[-4410:]*=np.linspace(1,0,4410);out[a:a+z]+=np.resize(y,z)*v
        o=np.zeros(int(20*SR));f=np.ones(L);f[:SR//2]=np.linspace(0,1,SR//2);s=int(8.3*SR);f=f[:len(o)-s];f[-SR:]*=np.linspace(1,0,SR);o[s:]+=bed[:len(f)]*f;use(o,.3,6);use(o,10.8,6)
        o=np.tanh(o);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','160k',f'Hero card {k} - {name}.mp3'],input=o.astype('<f4').tobytes(),check=True)
        w=np.sqrt((y[:n//4410*4410].reshape(-1,4410)**2).mean(1));print(k,name,'| card peak',round(abs(c).max(),2),'| glow peak',round(abs(y).max(),2),'swing dB',db(np.percentile(w,95),np.percentile(w,5)),'seam',round(abs(y[0]-y[-1]),4),'of',round(abs(np.diff(y)).max(),4),'vs battle 350-1200, 1200-6000',[db(rms(bp(y,*r)),rms(bp(bed,*r))) for r in((350,1200),(1200,6000))])

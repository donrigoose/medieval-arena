# Not in the game: none of these were chosen, kept in case hero sounds come back
# Using a hero card, and the quiet glow while its power lasts. Our own, no recordings; in the key of the battle music, like ready.py.
# Run in an empty folder. Makes a demo of each choice; with the word save, also writes the chosen one to sounds/cast1.mp3 and glow1.mp3
import sys
exec(open(__file__.replace('cast.py','ready.py')).read().split('\n# the card turning over')[0].replace('__file__',repr(__file__.replace('cast.py','ready.py'))))
G3,D4=hz('g3'),hz('d4')
# the card is put down on the table, then warm light opens from it
snap=norm(wood(.12,420)*.5+np.pad(bp(nz(.05),1500,6500)*np.exp(-T(.05)*90),(0,int(.12*SR)-int(.05*SR)))*.9)
def bloom(f,d,a=.16):t=T(d);return norm(sum(np.sin(2*np.pi*f*r*t+i)/(1+i*.8) for i,r in enumerate((1,1.003,2,3)))*np.minimum(1,t/a)**1.5*np.exp(-np.maximum(0,t-a)*3.2))
air=swish(.5,700,4200,.55)
cast=mix(1.6,(0,swish(.1,1200,4200,.7),.3),(.07,snap,.8),(.07,small(thud(.25,120,.3)),.55),(.1,air,.16),*[(.1,bloom(f,1.3),g) for f,g in((G4,.5),(D5,.42),(G5,.34))],(.2,soft(B5,1.2,4.5),.2))
cast=hp(room(cast,.9,.16,6000),110)[:int(1.6*SR)];cast[-9000:]*=np.linspace(1,0,9000)**1.5;cast[:60]*=np.linspace(0,1,60);cast=norm(cast,.7)
# the glow: a soft chord that breathes, a little air, a few sparks. Everything repeats exactly after LN seconds, so the loop has no seam
LN=8.;n=int(LN*SR);t=np.arange(n)/SR;q=lambda f:round(f*LN)/LN
w=lambda k,p,lo=.35:lo+(1-lo)*(.5+.5*np.sin(2*np.pi*k*t/LN+p))
y=np.zeros(n)
for i,(f,g) in enumerate(((G4,.5),(D5,.55),(G5,.5),(B5,.3),(D6,.2))):
    for det,k,v in((0,1,.85),(.5,2,.15)):y+=g*v*np.sin(2*np.pi*q(f+det)*t+i*1.7+det)*w(k+i%2,i*1.9+det,.5) # the second voice is faint, so it shimmers and doesn't throb
F=np.fft.rfftfreq(n,1/SR);wind=np.fft.irfft(np.fft.rfft(R.standard_normal(n))*np.exp(-(np.log2(np.maximum(F,1)/3200)/.7)**2),n);y=norm(y)+.1*norm(wind)*w(2,.5,.3)
for k in range(13):
    f=[G6,hz('b6'),hz('d7'),hz('g7')][k%4];s=soft(f,.9,6)*R.uniform(.04,.085);i=int((k+R.uniform(.1,.8))/13*n);np.add.at(y,(i+np.arange(len(s)))%n,s)
# ---- the other choices. Each is a card tap plus its own opening, and its own glow
def opening(*parts,wet=.16,sec=.9,L=1.6):
    x=mix(L,(0,swish(.1,1200,4200,.7),.3),(.07,snap,.8),(.07,small(thud(.25,120,.3)),.5),*parts);x=hp(room(x,sec,wet,6000),110)[:int(L*SR)];x[-9000:]*=np.linspace(1,0,9000)**1.5;x[:60]*=np.linspace(0,1,60);return norm(x,.7)
def halo(tones,air,centre,sparks,many,over=(0,),beat=.5,slow=(1,2),lo=.35,ring=6,sg=(.04,.085)): # a loop of LN seconds with no seam
    y=np.zeros(n)
    for i,(f,g) in enumerate(tones):
        for det,k,v in((0,slow[0],.85),(beat,slow[1],.15)):
            for h in over:y+=g*v/(1+h)**1.6*np.sin(2*np.pi*q((f+det)*(1+h))*t+i*1.7+det+h)*w(k+i%2,i*1.9+det+h*.8,max(lo,.4))
    a=np.fft.irfft(np.fft.rfft(R.standard_normal(n))*np.exp(-(np.log2(np.maximum(F,1)/centre)/.6)**2),n);y=norm(y)+air*norm(a)*w(2,.5,.3)
    for k in range(many):
        s=soft(sparks[int(R.integers(len(sparks)))],.9,ring)*R.uniform(*sg);j=int((k+R.uniform(.1,.9))/many*n);np.add.at(y,(j+np.arange(len(s)))%n,s)
    return y
E4,G2,D3,A5,E6,B6,D7,G7,E7=[hz(x) for x in('e4','g2','d3','a5','e6','b6','d7','g7','e7')]
def choir(f,d,a=.25):t=T(d);v=2*np.pi*f*t+.5*np.sin(2*np.pi*5*t);return norm(sum(np.sin(v*h)*np.exp(-((f*h-650)/420)**2)+.35*np.sin(v*h)*np.exp(-((f*h-1100)/300)**2) for h in range(1,9))*np.minimum(1,t/a)*np.minimum(1,(d-t)/.5)) # an open "ah"
def vowel(tones): # the same "ah" as a loop
    y=np.zeros(n)
    for i,(f,g) in enumerate(tones):
        for det,m in((-.75,.16),(0,.7),(.75,.14)):
            f0=q(f+det);v=2*np.pi*f0*t+.35*np.sin(2*np.pi*q(4.9)*t+i+det*3);y+=g*m*w(1+i%2,i*2+det,.55)*sum(np.sin(v*h+i)*(np.exp(-((f0*h-650)/420)**2)+.3*np.exp(-((f0*h-1100)/300)**2)) for h in range(1,9))
    return norm(y)
S={1:('Warm chime',cast,y),
 2:('Sword drawn',opening((.09,norm(swish(.34,2200,7000,.8)),.3),(.3,norm(steel(1.1,1568,5,.5)),.3),(.3,bloom(G4,1.2),.34),(.3,bloom(D5,1.2),.26)),halo([(G4,.5),(D5,.5),(G5,.4),(A5,.22)],.16,2600,[G6,D7],6,over=(0,1,2),slow=(2,3),lo=.25)),
 3:('Magic rise',opening(*[(.1+i*.045,soft(f,1.1,5),.26+.05*i) for i,f in enumerate((G5,B5,D6,G6,B6))],(.3,sparkle(.6),.07),(.1,bloom(G4,1.2),.3)),halo([(B5,.3),(D6,.28),(G5,.4),(G4,.3)],.07,5200,[G6,B6,D7,G7,E7],30,slow=(2,4),ring=5,sg=(.07,.16))),
 4:('Holy choir',opening(*[(.1,choir(f,1.45,.16),g) for f,g in((G3,.5),(D4,.5),(G4,.5),(B4,.34))],(.1,soft(G5,1.1,5),.22),wet=.26,sec=1.4),vowel([(G3,.5),(D4,.55),(G4,.5),(B4,.34)])+.04*halo([(G5,1)],.2,3000,[G6,D7],5)),
 5:('Deep bell',opening((.09,norm(bell(G4,1.5)),.6),(.09,norm(bell(D5,1.4)),.16),wet=.22,sec=1.2),halo([(G3,.35),(G4,.6),(D5,.34),(G5,.16)],.03,1800,[G5,D6],3,beat=.375,slow=(3,1),lo=.15,ring=3.5)),
}
CHOSEN=1
if __name__=='__main__':
    dec=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',A+f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'<f4').astype(float)
    rms=lambda x:np.sqrt(np.mean(x**2));band=lambda x:bp(x,250,7000);db=lambda a,b:round(20*np.log10(a/b),1)
    L=int(13*SR);m=dec('music1.mp3')[int(12*SR):][:L];b=dec('battle3.mp3')[int(8*SR):][:L];bed=m/rms(m)*.055+b/rms(b)*.06
    for k,(name,c,y) in S.items(): # every choice equally loud
        e=np.convolve(band(c)**2,np.ones(8820)/8820,'same')**.5;c=c*.14/e.max();y=y*.035/rms(band(y))
        if k==CHOSEN and 'save' in sys.argv:p=int(.25*SR);save('cast1',c);save('glow1',np.concatenate([y[-p:],y,y[:int(.5*SR)]]),'96k')
        def use(out,at,d):
            i=int(at*SR);out[i:i+len(c)]+=c;a=int((at+.15)*SR);z=int((d+1.5)*SR);tt=np.arange(z)/SR;v=(1-np.exp(-tt/.3))*np.where(tt<d,1,np.exp(-(tt-d)/.35));v[-4410:]*=np.linspace(1,0,4410);out[a:a+z]+=np.resize(y,z)*v
        o=np.zeros(int(20*SR));f=np.ones(L);f[:SR//2]=np.linspace(0,1,SR//2);f[-SR:]=np.linspace(1,0,SR);s=int(8.3*SR);f=f[:len(o)-s];f[-SR:]*=np.linspace(1,0,SR);o[s:]+=bed[:len(f)]*f;use(o,.3,6);use(o,10.8,6)
        o=np.tanh(o);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','160k',f'Hero card {k} - {name}.mp3'],input=o.astype('<f4').tobytes(),check=True)
        print(k,name,'cast peak',round(abs(c).max(),2),'| glow peak',round(abs(y).max(),2),'seam',round(abs(y[0]-y[-1]),4),'of',round(abs(np.diff(y)).max(),4),'vs battle low/mid/high',[db(rms(bp(y,*r)),rms(bp(bed,*r))) for r in((150,350),(350,1200),(1200,6000))],'mix',round(abs(o).max(),2))

# Using a hero card, and the quiet glow while its power lasts. Our own, no recordings; in the key of the battle music, like ready.py.
# Run in an empty folder. Writes sounds/cast1.mp3 and sounds/glow1.mp3, and one demo over the battle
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
    for det,k in((-.5,1),(.5,2)):y+=g*.5*np.sin(2*np.pi*q(f+det)*t+i*1.7+det)*w(k+i%2,i*1.3+det)
F=np.fft.rfftfreq(n,1/SR);wind=np.fft.irfft(np.fft.rfft(R.standard_normal(n))*np.exp(-(np.log2(np.maximum(F,1)/3200)/.7)**2),n);y=norm(y)+.1*norm(wind)*w(2,.5,.3)
for k in range(13):
    f=[G6,hz('b6'),hz('d7'),hz('g7')][k%4];s=soft(f,.9,6)*R.uniform(.04,.085);i=int((k+R.uniform(.1,.8))/13*n);np.add.at(y,(i+np.arange(len(s)))%n,s)
if __name__=='__main__':
    dec=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',A+f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'<f4').astype(float)
    rms=lambda x:np.sqrt(np.mean(x**2));band=lambda x:bp(x,250,7000)
    L=int(13*SR);m=dec('music1.mp3')[int(12*SR):][:L];b=dec('battle3.mp3')[int(8*SR):][:L];bed=m/rms(m)*.055+b/rms(b)*.06
    e=np.convolve(band(cast)**2,np.ones(8820)/8820,'same')**.5;cast*=.14/e.max();y*=.035/rms(band(y))
    save('cast1',cast);k=int(.25*SR);save('glow1',np.concatenate([y[-k:],y,y[:int(.5*SR)]]),'96k')
    def use(out,at,d):
        c=int(at*SR);out[c:c+len(cast)]+=cast;a=int((at+.15)*SR);z=int((d+1.2)*SR);tt=np.arange(z)/SR;out[a:a+z]+=np.resize(y,z)*(1-np.exp(-tt/.3))*np.where(tt<d,1,np.exp(-(tt-d)/.35))
    o=np.zeros(int(22*SR));f=np.ones(L);f[:SR//2]=np.linspace(0,1,SR//2);f[-SR:]=np.linspace(1,0,SR);s=int(8.6*SR);o[s:s+L]+=(bed*f)[:len(o)-s];use(o,.3,6);use(o,11.5,6)
    o=np.tanh(o);subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','160k','Hero card used and glow.mp3'],input=o.astype('<f4').tobytes(),check=True)
    db=lambda a,b:round(20*np.log10(a/b),1)
    print('cast peak',round(abs(cast).max(),2),'above battle',db(.14,rms(band(bed))),'| glow peak',round(abs(y).max(),2),'vs battle',db(rms(band(y)),rms(band(bed))),'seam step',round(abs(y[0]-y[-1]),4),'normal step',round(abs(np.diff(y)).max(),4),'mix',round(abs(o).max(),2))
    for lo,hi in((350,500),(550,650),(750,850),(950,1050),(1500,6000)):print(lo,hi,'glow vs battle',db(rms(bp(y,lo,hi)),rms(bp(bed,lo,hi))))

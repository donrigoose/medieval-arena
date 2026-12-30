# Every sound and tune in Vanward, made from scratch: plucked strings, blown pipes, struck metal, wood and skin.
import numpy as np, subprocess, os, sys
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
SR=44100; R=np.random.default_rng(7); OUT='/home/claude/repo/medieval-arena-app/sounds'; os.makedirs(OUT,exist_ok=True)
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
nz=lambda d:R.standard_normal(int(d*SR))
def env(d,a,k):t=T(d);return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)*k)
def mix(L,*parts):
    y=np.zeros(int(L*SR))
    for at,x,g in parts:
        i=int(at*SR);n=min(len(x),len(y)-i)
        if n>0:y[i:i+n]+=x[:n]*g
    return y
def modes(d,fs,ks,gs,jit=.012):t=T(d);return sum(g*np.exp(-k*t)*np.sin(2*np.pi*f*(1+R.uniform(-jit,jit))*t+R.uniform(0,6)) for f,k,g in zip(fs,ks,gs))
def norm(x,p=.9):return x/np.max(np.abs(x))*p
def room(x,sec=.5,wet=.18,bright=5000):
    n=int(sec*SR*1.3);ir=lp(R.standard_normal(n)*np.exp(-6.9*np.arange(n)/(sec*SR)),bright);ir/=np.sqrt(np.sum(ir**2));w=fftconvolve(np.concatenate([x,np.zeros(n)]),ir)[:len(x)+n];return np.concatenate([x,np.zeros(n)])+w*wet
def fin(x):
    x=norm(x);e=np.abs(x);k=np.where(e>.006)[0][-1];x=x[:min(len(x),k+400)];f=min(1500,len(x)//4);x[-f:]*=np.linspace(1,0,f);return x
def save(n,x,br='80k'):
    x=np.asarray(x);st=x.ndim==2;p=subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','2' if st else '1','-i','-','-c:a','libmp3lame','-b:a',br,f'{OUT}/{n}.mp3'],input=x.astype('<f4').tobytes(),check=True)
    np.save(f'{n}.npy',x.astype('f4'))
# ---- building blocks
def swish(d,lo,hi,peak=.5):
    t=np.linspace(0,1,int(d*SR));n=nz(d);e=np.exp(-((t-peak)/.2)**2);q=0
    for i in range(5):
        c=lo+(hi-lo)*(i+.5)/5;q=q+bp(n,c*.8,c*1.25)*np.exp(-((t-peak-.05*(i-2))/.13)**2)
    return norm(q*e**.3)
def thud(d=.25,f=95,snap=.4):
    t=T(d);p=2*np.pi*np.cumsum(f*(1+1.3*np.exp(-t*55)))/SR;return small(np.sin(p)*np.exp(-t*20)+snap*lp(nz(d),900)*np.exp(-t*60),2.2,.45)
def small(x,drive=3.2,hi=.75): # adds overtones, so deep drums are still heard on a phone speaker
    x=norm(x,1);y=np.tanh(drive*x+.35)-np.tanh(.35);return norm(.55*norm(y,1)+hi*norm(bp(y+.35*np.abs(y),190,1500),1))
def wood(d=.22,f=310,b=1.):return norm(modes(d,[f,f*1.58,f*2.41,f*3.7],[34,44,60,90],[1,.7,.45*b,.25*b])+.5*b*bp(nz(d),700,3200)*np.exp(-T(d)*130))
def steel(d=.7,f=1150,k=9,b=1.):
    r=np.array([1,1.47,2.09,2.56,3.39,4.08,5.21,6.3]);return norm(modes(d,f*r,k*(1+.45*np.arange(8)),[.8,1,.8,.9*b,.7*b,.6*b,.4*b,.3*b])+.8*b*hp(nz(d),2500)*np.exp(-T(d)*150))
def twang(f=165,d=.4,k=17):
    t=T(d);p=2*np.pi*np.cumsum(f*(1+.35*np.exp(-t*38)))/SR;return norm(sum(np.sin(p*h)*np.exp(-t*k*(.7+.4*h))/h**.8 for h in range(1,8))+.7*bp(nz(d),500,2600)*np.exp(-t*120))
def drum(f=62,d=1.5,k=4.2,skin=.35):
    t=T(d);p=2*np.pi*np.cumsum(f*(1+.55*np.exp(-t*26)))/SR
    return small(np.sin(p)*np.exp(-t*k)+.45*np.sin(p*1.59)*np.exp(-t*k*2)+.25*np.sin(p*2.14)*np.exp(-t*k*3)+skin*lp(nz(d),1400)*np.exp(-t*38)+.2*bp(nz(d),1500,4000)*np.exp(-t*140))
def horn(notes,bright=5.,vib=.004,grit=.02):
    L=max(a+d for a,d,_,_ in notes)+.4;y=np.zeros(int(L*SR))
    for a,d,f,g in notes:
        t=T(d+.25);e=np.minimum(1,t/.07)*np.where(t<d,1-.12*t/d,np.maximum(0,.88*np.exp(-(t-d)*16)));e*=1+.12*np.exp(-((t-.09)/.05)**2)
        p=2*np.pi*np.cumsum(f*(1-.03*np.exp(-t*28)+vib*np.minimum(1,t/.5)*np.sin(2*np.pi*4.7*t)))/SR
        x=sum(np.sin(p*h)*np.exp(-h/(bright*(.25+.75*e)))*(h**.25) for h in range(1,22) if f*h<14000)*e;x+=grit*bp(nz(d+.25)[:len(t)],300,3000)*e*np.max(np.abs(x));i=int(a*SR);y[i:i+len(x)]+=x*g/np.max(np.abs(x))
    return y
def bell(f=392,d=2.6):return norm(modes(d,np.array([.5,1,1.19,1.5,2,2.51,3.01,4.1])*f,[1.1,1.7,2.3,2.7,3.4,5,6.5,10],[.55,.9,.55,.35,.8,.3,.25,.2],.001)+.25*bp(nz(d),1500,6000)*np.exp(-T(d)*110))
def hoof(f=135):return norm(thud(.16,f,.7)*.9+np.pad(bp(nz(.05),400,1500)*np.exp(-T(.05)*90),(0,int(.16*SR)-int(.05*SR)))*.5)
if __name__=='__main__':
    V='abc';u=R.uniform
    for i in range(3):
        k=1+.07*(i-1)
        # spears
        save(f'spear1{V[i]}',fin(room(mix(.45,(0,swish(.2,500,2600,.6),.5),(.13,thud(.25,100*k,.6),.95),(.135,wood(.12,420*k),.25)),.25,.12)))
        save(f'spear2{V[i]}',fin(room(mix(.5,(0,swish(.14,500,2200,.6),.25),(.09,wood(.25,255*k,1.1),1),(.09,thud(.2,130*k),.6),(.17+.02*i,wood(.12,350*k,.6),.22)),.3,.14)))
        save(f'spear3{V[i]}',fin(room(mix(.6,(0,swish(.16,900,3600,.6),.32),(.1,steel(.4,1750*k,17,.8),.62),(.1,thud(.18,150*k,.5),.5),(.13,hp(nz(.12),3500)*np.hanning(int(.12*SR))/4,.35)),.3,.13)))
        # knights
        save(f'knight1{V[i]}',fin(room(mix(1.,(0,swish(.17,700,3000,.6),.3),(.09,steel(.8,980*k,8,1),.9),(.095,steel(.6,1330*k,11,.7),.5),(.09,thud(.15,170,.4),.35)),.45,.16)))
        save(f'knight2{V[i]}',fin(room(mix(.8,(0,swish(.2,300,1500,.65),.4),(.13,thud(.3,78*k,.7),1),(.13,steel(.35,520*k,20,.45),.55),(.21+.02*i,steel(.2,900*k,30,.4),.16)),.4,.16)))
        save(f'knight3{V[i]}',fin(room(mix(1.05,(0,hoof(140*k),.65),(.1,hoof(120*k),.55),(.24,hoof(150*k),.75),(.3,swish(.18,800,3200,.55),.35),(.4,steel(.6,1120*k,10,.9),.75),(.4,thud(.2,110),.6)),.4,.15)))
        # archers
        save(f'archer1{V[i]}',fin(room(mix(.6,(0,wood(.05,600*k,.5),.12),(.02,twang(150*k,.4,17),.9),(.07,swish(.36,1400,4200,.3),.3)),.3,.12)))
        save(f'archer2{V[i]}',fin(room(mix(.8,*[(j*.028+u(0,.018),twang(u(175,240)*k,.18,34),u(.3,.5)) for j in range(5)],(.08,swish(.5,900,3800,.4),.85)),.45,.18)))
        save(f'archer3{V[i]}',fin(room(mix(.75,(0,twang(205*k,.22,28),.55),(.04,swish(.2,1600,4600,.4),.22),(.25,wood(.2,340*k,1.2),.95),(.25,thud(.14,165*k),.5),(.27,modes(.3,[92*k,185*k],[13,17],[1,.5]),.18)),.3,.13)))
    save('count1',fin(room(mix(1.6,(0,drum(58,1.5,4),1)),1.1,.25,2500)),'96k')
    save('count2',fin(room(bell(330,2.4),1.4,.2)),'96k')
    q=[(j*.045,drum(150,.2,24,.9),.25+.06*j) for j in range(5)]+[(.25,drum(96,.8,7,.8),1)];save('count3',fin(room(mix(1.1,*q),.6,.2)),'96k')
    a=110
    h=horn([(0,.62,a,.8),(.62,2.0,a*1.5,1)],5.5)+0; h2=horn([(0,.62,a*1.004,.5),(.62,2.0,a*1.494,.6)],4.);save('start1',fin(room(h+h2,2.0,.4,3500)),'96k')
    b=[(0,1),(.36,.7),(.54,.7),(.72,1),(1.08,.65),(1.2,.7),(1.32,.75),(1.44,1.15)];save('start2',fin(room(mix(3.2,*[(t,drum(56,1.6,3.6,.45),g) for t,g in b],*[(t+.008,drum(83,.8,7,.4),g*.4) for t,g in b]),1.6,.32,2600)),'96k')
    d=293.66;n=[(0,.16,d,.8),(.18,.16,d,.8),(.36,.34,d*1.5,.95),(.74,.16,d*1.25,.85),(.92,.16,d*1.5,.9),(1.1,1.15,d*2,1)];l=[(t,e,f*.75 if f<d*1.9 else f*.75,g*.55) for t,e,f,g in n];x=horn(n,7.5,.005);y=horn(l,6.5,.005);m=max(len(x),len(y));save('start3',fin(room(np.pad(x,(0,m-len(x)))+np.pad(y,(0,m-len(y))),1.7,.36,5000)),'96k')

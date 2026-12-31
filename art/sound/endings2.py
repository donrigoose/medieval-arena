# Victory (short, no voices) and defeat. Every note is a recorded player: VS Chamber Orchestra: Community Edition, CC0
from endings import *
VS=D+'VSCO/';PC=dict(zip(['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'],range(12)))
def f0(x,k):
    x=x[int(.12*SR):int(.12*SR)+40000];s=np.abs(np.fft.rfft(x*np.hanning(len(x)),1<<19));f=np.arange(len(s))*SR/(1<<19);b=(0,0)
    for o in(-12,0,12):# which octave the name means
        h=sum(s[int(mid(k+o)*n*.97*(1<<19)/SR):int(mid(k+o)*n*1.03*(1<<19)/SR)].max()/n**.3 for n in(1,2,3)) # noqa
        if h>b[0]:b=(h,o)
    m=(f>mid(k)*.96)&(f<mid(k)*1.04);p=f[m][np.argmax(s[m])];return 12*np.log2(p/mid(k)),b[1]
def vbank(g,at=.12):
    b={};rep=[]
    for p in sorted(glob.glob(VS+g)):
        q=re.search(r'_([A-G]#?)(\d)_v',p);k=PC[q[1]]+12*(int(q[2])+2);x=dec(p);x=x/np.max(np.abs(x));e=np.convolve(np.abs(x),np.ones(200)/200,'same');x=x[max(0,np.where(e>at*e.max())[0][0]-150):];x[:120]*=np.linspace(0,1,120)
        d,o=f0(x,k) if len(x)>60000 else (0,0);rep.append((k,round(d*100),o));b[k]=pit(x,2**(-d/12)) if abs(d)<.45 else x
    print(g.split('/')[1],rep);return b
TS=vbank('Brass/Trumpet/sus/*_v3_*');TT=vbank('Brass/Trumpet/stac/*_v3_rr1*');BN=vbank('Brass/Tenor Trombone/sus/*_v3_*');BM=vbank('Brass/Tenor Trombone/sus/*_v2_*');TU=vbank('Brass/Tuba/sus/*_v2_*');HL=vbank('Brass/F Horn/sus/*_v3_*');HS=vbank('Brass/F Horn/sus/*_v2_*');CE=vbank('Strings/Cello Section/susvib/*_v1_*',.05)
one=lambda p:norm(dec(sorted(glob.glob(VS+'Percussion/'+p))[0]),1)
def onset(x,a=.15):e=np.convolve(np.abs(x),np.ones(100)/100,'same');return x[max(0,np.where(e>a*e.max())[0][0]-80):]
SN=[onset(one(f'Snare2-HitSN_v9_rr{i}*')) for i in(1,2)];SR_=one('Snare2-rollSN_v5*');CR=onset(one('cymbal-crash1_ff_rr1*'));CM=onset(one('cymbal-crash1_mf_rr1*'));BD=onset(one('BDrumNewhit_v6_rr1*'));BS=onset(one('BDrumNewhit_v4_rr1*'))
def tp(s,t,k,d,g=.7,pans=(-.35,-.05)):# two trumpets a hair apart; short notes are tongued
    for i,p in enumerate(pans):
        b=TT if d<.2 else TS;s.put(t+.006*i+u(0,.005),pit(note(b,k,d,rel=.09),2**((i*7-3)/1200)),p,g)
def chord(s,t,d,tb=(),hn=(),tu=(),g=.55,rel=.2):
    for i,k in enumerate(tb):s.put(t+u(0,.008),note(BN,k,d,rel=rel),.25+.15*i,g)
    for i,k in enumerate(hn):s.put(t+u(0,.008),note(HL,k,d,rel=rel),-.5+.15*i,g*.9)
    for k in tu:s.put(t+u(0,.008),note(TU,k,d,rel=rel),.35,g)
def snroll(s,t,d,g,a=.15):
    x=SR_[int(.3*SR):int((.3+d)*SR)].copy();q=np.linspace(0,1,len(x));s.put(t,x*(a+(1-a)*q**1.8),-.1,g)
def wins():
    s=St(3.1) # the herald: ta-ta-ta taa, ta taaa
    for t,d,k in((0,.1,67),(.13,.1,67),(.26,.1,67),(.39,.36,72),(.8,.1,72),(.93,.1,74),(1.06,1.15,76)):tp(s,t,k,d,.75);tp(s,t,k-(5 if k in(67,72) else 4 if k==76 else 3),d,.5,(.15,.35))
    chord(s,.39,.34,(48,55),(60,64),(36,));chord(s,1.06,1.15,(48,55,60),(64,67),(36,),.6)
    for t,g in((0,.35),(.13,.35),(.26,.4),(.39,.6),(.8,.35),(.93,.4)):s.put(t,SN[int(t*10)%2],-.1,g*.7)
    s.put(.39,note(TI,48,None),.1,.7);s.put(1.06,note(TI,48,None),.1,.9);s.put(1.06,BD,0,.7);s.put(1.06,CR,.1,.3);s.done('win1',.2,1.3,.27,.8)
    s=St(3.3) # three great chords climbing home
    snroll(s,0,.62,.5)
    for t,d,tb,hn,tr,b in((.0,.36,(44,51),(56,60),(72,68),44),(.45,.36,(46,53),(58,62),(74,70),46),(.92,1.4,(48,55,60),(64,67),(79,76,72),36)):
        chord(s,t,d,tb,hn,(b if b<44 else b-12,),.62)
        for i,k in enumerate(tr):tp(s,t,k,d,.62,((-.4,-.15),(.1,.3),(-.25,.2))[i])
        s.put(t,note(TI,b if b>40 else 48,None),.1,.85);s.put(t,BD,0,.6)
    s.put(.92,CR,.1,.38);s.done('win2',.22,1.4,.27,.9)
    s=St(2.7) # drums and one bright call: up, and up again
    for i,t in enumerate((0,.11,.22,.44,.55,.66)):s.put(t,SN[i%2],-.1,.4+.05*i);s.put(t,note(TI,48,None),.15,.3+.06*i)
    for t,d,k in((.22,.18,67),(.44,.18,72),(.66,.18,76),(.88,1.05,79)):tp(s,t,k,d,.8)
    chord(s,.88,1.05,(48,55,60),(64,67),(36,),.62);tp(s,.88,72,1.05,.5,(.15,.35));s.put(.88,note(TI,48,None),.1,1);s.put(.88,BD,0,.8);s.put(.88,CR,.1,.32);s.done('win3',.18,1.2,.27,.7)
def losses():
    subprocess.run(['cp',OUT+'/defeat2.mp3',OUT+'/loss1.mp3'],check=True) # Lament, exactly as it was
    s=St(8.2) # a lone horn over cellos
    for t,d,ks in((0,1.75,(38,45,53)),(1.8,1.75,(34,46,53)),(3.6,1.6,(31,43,50,58)),(5.25,2.1,(33,45,49,52)) ,):
        pass
    for t,d,ks in((0,1.8,(38,45,53)),(1.8,1.8,(34,41,50)),(3.6,1.2,(31,43,50)),(4.8,.9,(33,45,49)),(5.75,1.9,(38,45,50))):
        for i,k in enumerate(ks):s.put(t+u(0,.02),note(CE,k if k>=36 else k+12,d,rel=.6),-.4+.35*i,.38)
    for t,d,k in((.15,.85,57),(1.05,.35,62),(1.45,.75,60),(2.25,.6,58),(2.9,.65,57),(3.65,.55,55),(4.25,.5,53),(4.8,.85,52),(5.75,1.7,50)):s.put(t+u(0,.02),note(HS,k,d,rel=.3),-.1,.95)
    s.put(0,BS,.1,.35);s.put(5.75,note(TI,38,None),.1,.55);s.done('loss2',.45,2.6,.2,2.2)
    s=St(8.2) # the slow march from the field
    for t,d,tb,hn,b in((0,1.5,(48,51),(55,60),36),(1.65,1.5,(46,50),(55,58),34),(3.3,1.5,(44,51),(56,60),32),(4.95,2.5,(43,50),(55,59 if 0 else 58),31)):
        for i,k in enumerate(tb):s.put(t+u(0,.02),note(BM,k,d,rel=.5),.2+.2*i,.62)
        for i,k in enumerate(hn):s.put(t+u(0,.02),note(HS,k,d,rel=.5),-.45+.2*i,.5)
        s.put(t,note(TU,b,d,rel=.5),.4,.5)
        for q,g in((0,.8),(.825,.45),(1.24,.35)):
            if t<4.9 or q==0:s.put(t+q,BS,0,g)
        if t<4.9:
            for q in(1.24,1.38,1.52):s.put(t+q,SN[0]*.5,-.2,.16)
    s.done('loss3',.42,2.6,.2,2.2)
wins();losses()

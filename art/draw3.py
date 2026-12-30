import draw as D, cv2, numpy as np, math, random, sys
from draw import P,INK,DEFS,sym,lion,rampant,initial,frame
from playwright.sync_api import sync_playwright
out='/home/claude/repo/medieval-arena-app/units/'
rnd=random.Random(5)
def host(side):
    """A crowd of soldiers in the manner of a chronicle miniature: rows of helmets, shields and spears"""
    o=''; m=1 if side=='l' else -1
    X=lambda x: x if side=='l' else 900-x
    col,col2,ch=('#214f9f','#17387a','lily') if side=='l' else ('#b52a22','#7c1b15','lion')
    # spears and banners behind the heads
    for i in range(15):
        x=18+i*25+rnd.uniform(-5,5); t=300+rnd.uniform(-26,26); lean=m*rnd.uniform(16,40)
        o+=P(f'M{X(x)} 640L{X(x)+lean} {t}','none',INK,9)+P(f'M{X(x)} 640L{X(x)+lean} {t}','none','#9a6a36',5)+P(f'M{X(x)+lean} {t-34}l9 26l-9 14l-9 -14Z','url(#steel)',INK,3)
    for x,t in((70,150),(235,205)):
        x0=X(x); o+=P(f'M{x0} 640V{t}','none',INK,11)+P(f'M{x0} 640V{t}','none','#8a5a2b',6)+f'<circle cx="{x0}" cy="{t-6}" r="9" fill="url(#metal)" stroke="{INK}" stroke-width="3"/>'
        w=132*m; bn=f'M{x0} {t+8}q{w*.3} -18 {w*.6} 0t{w*.5} -4l{-w*.2} 42l{w*.2} 44q{-w*.25} 14 {-w*.5} 2t{-w*.6} 6Z'
        o+=P(bn,col,INK,4.5)
        o+= (sym('lily',x0+38,t+50,.7,'#f0c04a','#0f2a5e',2)+sym('lily',x0+84,t+48,.7,'#f0c04a','#0f2a5e',2)) if ch=='lily' else lion(x0-52,t+52,.42)
    # ranks, back to front
    for r in range(4):
        y=520+r*62; n=9-r%2
        for i in range(n):
            x=22+i*46+(r%2)*23+rnd.uniform(-3,3); cx=X(x); c=col if (i+r)%2 else col2
            o+=P(f'M{cx-30} {y+92}Q{cx-32} {y+34} {cx} {y+30}Q{cx+32} {y+34} {cx+30} {y+92}Z',c)
            o+=P(f'M{cx-17} {y+6}Q{cx-17} {y+36} {cx+2*m} {y+38}Q{cx+18} {y+34} {cx+17} {y+6}Z','url(#skin)',INK,3.4)+P(f'M{cx-19} {y+18}Q{cx-24} {y+42} {cx} {y+46}Q{cx+24} {y+42} {cx+19} {y+18}L{cx+14} {y+34}Q{cx} {y+42} {cx-14} {y+34}Z','url(#mail)',INK,3)
            o+=f'<circle cx="{cx+m*2-6}" cy="{y+18}" r="2.600" fill="{INK}"/><circle cx="{cx+m*2+7}" cy="{y+18}" r="2.600" fill="{INK}"/>'+P(f'M{cx+m*3} {y+18}l{m*3} 9l{-m*4} 1M{cx-4+m*2} {y+33}h9','none','#6b3a20',2.2)
            k=(i*3+r)%3
            if k==0: o+=P(f'M{cx-22} {y+9}Q{cx-20} {y-22} {cx} {y-28}Q{cx+20} {y-22} {cx+22} {y+9}Q{cx} {y+3} {cx-22} {y+9}Z','url(#steel)',INK,3.6)+P(f'M{cx} {y-27}V{y+4}','none','#4f6373',2.4)
            elif k==1: o+=P(f'M{cx-32} {y+10}Q{cx} {y-2} {cx+32} {y+10}Q{cx} {y+16} {cx-32} {y+10}Z','url(#steel)',INK,3.4)+P(f'M{cx-19} {y+6}Q{cx-15} {y-20} {cx} {y-20}Q{cx+15} {y-20} {cx+19} {y+6}Z','url(#steel)',INK,3.4)
            else: o+=P(f'M{cx-21} {y+10}L{cx-14} {y-14}Q{cx} {y-38} {cx+14} {y-14}L{cx+21} {y+10}Q{cx} {y+2} {cx-21} {y+10}Z','url(#steel)',INK,3.6)
    for i in range(6): # front rank shields
        x=36+i*68; cx=X(x); y=726
        o+=P(f'M{cx-31} {y}Q{cx} {y-9} {cx+31} {y}Q{cx+33} {y+56} {cx} {y+90}Q{cx-33} {y+56} {cx-31} {y}Z',col if i%2==0 else '#f3ead2')
        o+= sym('lily',cx,y+36,.8,'#f0c04a' if i%2==0 else '#214f9f',INK,2) if ch=='lily' else (P(f'M{cx-5} {y-2}V{y+82}M{cx-29} {y+30}H{cx+29}','none','#f3ead2' if i%2==0 else '#b52a22',11))
    return o
def castle():
    S='#e8d9b6'; o=P('M250 520Q300 392 450 380Q600 392 650 520Z','#5d8a4c')+P('M300 470Q360 420 450 420M520 430Q590 450 610 500','none','#3c6334',5)
    o+=P('M372 400V286H528V400Z',S)
    for x,h,w in((352,250,46),(548,250,46),(450,196,62)):
        o+=P(f'M{x-w/2} 402V{h}H{x+w/2}V402Z',S)+P(f'M{x-w/2-8} {h}V{h-20}h{(w+16)/5}v11h{(w+16)/5}v-11h{(w+16)/5}v11h{(w+16)/5}v-11h{(w+16)/5}v20Z',S,INK,4)
        o+=P(f'M{x-w/2+2} {h-20}L{x} {h-78}L{x+w/2-2} {h-20}Z','#214f9f' if x!=450 else '#b02a22')+P(f'M{x-6} {h+48}V{h+26}Q{x} {h+14} {x+6} {h+26}V{h+48}Z',INK,INK,2)
        o+=P(f'M{x} {h-78}V{h-108}l28 9l-28 10','#efbd42',INK,3.4)
    o+=P('M430 402V352Q450 326 470 352V402Z','#4a2a14')+P('M437 402V356M450 402V340M463 402V356','none','#caa25a',2.6)
    for y in(310,334,372): o+=P(f'M384 {y}h16M500 {y}h16M484 {y+12}h14','none','#a88e5c',3)
    return o
def battle():
    g='<rect width="900" height="820" fill="url(#gold)"/><rect width="900" height="820" fill="url(#diaper)"/>'+P('M-10 560Q220 470 450 520Q690 470 910 560V830H-10Z','#6f9a55')
    o=g+castle()+host('l')+host('r')
    # the champions meeting in the middle
    grass=P('M-10 790Q200 770 450 792Q700 770 910 790V830H-10Z','#4c7a3e')+''.join(P(f'M{x} 812q-4 -16 -10 -24M{x} 812q2 -18 8 -28','none','#8fbd6d',3.4) for x in range(20,900,36))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 820" width="900" height="820">{DEFS}{o}{grass}</svg>'
def coverframe():
    G='url(#metal)'; o=''
    for d,w in((26,7),(44,3),(92,3),(104,7)): o+=f'<rect x="{d}" y="{d}" width="{600-2*d}" height="{600-2*d}" rx="6" fill="none" stroke="#2a0d07" stroke-width="{w+4}"/><rect x="{d}" y="{d}" width="{600-2*d}" height="{600-2*d}" rx="6" fill="none" stroke="{G}" stroke-width="{w}"/>'
    for k in range(4):
        o+=f'<g transform="rotate({k*90} 300 300)">'+''.join(sym('lily',170+i*52,68,.5,'#e2b23c','#2a0d07',3,rot=180 if i%2 else 0) for i in range(6))+P('M8 8H150Q142 60 104 74Q90 92 74 104Q60 142 8 150Z',G,'#2a0d07',6)+P('M22 22H122Q112 52 88 60Q74 74 60 88Q52 112 22 122Z','none','#8a5a14',4)+'<circle cx="54" cy="54" r="24" fill="#7a4c10" opacity=".55"/>'+f'<circle cx="50" cy="50" r="21" fill="{G}" stroke="#2a0d07" stroke-width="5"/><circle cx="44" cy="43" r="6" fill="#fff3c4"/></g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600">{DEFS}{o}</svg>'
def medal():
    G='url(#metal)'; o=f'<circle cx="250" cy="250" r="236" fill="#3a120a" opacity=".55"/><circle cx="250" cy="250" r="226" fill="none" stroke="#2a0d07" stroke-width="20"/><circle cx="250" cy="250" r="226" fill="none" stroke="{G}" stroke-width="12"/><circle cx="250" cy="250" r="196" fill="none" stroke="{G}" stroke-width="4"/>'
    o+=''.join(f'<circle cx="{250+211*math.cos(a*math.pi/14):.1f}" cy="{250+211*math.sin(a*math.pi/14):.1f}" r="5" fill="#f3cf62"/>' for a in range(28))
    sword=lambda a:f'<g transform="rotate({a} 250 262)">'+P('M238 330V104L250 74L262 104V330Z','url(#steel)','#2a0d07',5)+P('M250 100V324','none','#6d818e',4)+P('M204 334Q250 322 296 334','none','#2a0d07',24)+P('M204 334Q250 322 296 334','none','#e6b03a',14)+P('M250 340V400','none','#2a0d07',21)+P('M250 340V400','none','#7a2119',12)+f'<circle cx="250" cy="412" r="17" fill="{G}" stroke="#2a0d07" stroke-width="5"/></g>'
    o+=sword(38)+sword(-38)+P('M168 158Q250 138 332 158Q340 290 250 362Q160 290 168 158Z','#b52a22','#2a0d07',7)+P('M250 146Q292 148 332 158Q340 290 250 362Z','#214f9f','none',0)+P('M168 158Q250 138 332 158Q340 290 250 362Q160 290 168 158Z','none',G,7)
    o+=P('M196 184L222 184L250 286L278 184L304 184L262 326H238Z',G,'#2a0d07',6)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="500" height="500">{DEFS}{o}</svg>'
def vinebar():
    o=P('M0 30H1200','none',INK,7)+P('M0 30H1200','none','#d9a532',4)
    for i in range(24):
        x=25+i*50; s=1 if i%2 else -1; c=['#79b26a','#4f86c9','#d8604a'][i%3]
        o+=P(f'M{x-22} 30Q{x-6} {30+s*24} {x+10} {30+s*17}Q{x+18} {30+s*8} {x+6} {30+s*8}','none',INK,6)+P(f'M{x-22} 30Q{x-6} {30+s*24} {x+10} {30+s*17}Q{x+18} {30+s*8} {x+6} {30+s*8}','none',c,3)+f'<ellipse cx="{x-9}" cy="{30-s*12}" rx="8" ry="4.500" transform="rotate({-s*35} {x-9} {30-s*12})" fill="{c}" stroke="{INK}" stroke-width="1.800"/><circle cx="{x+4}" cy="{30+s*9}" r="4" fill="#e2b23c" stroke="{INK}" stroke-width="1.600"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 60" width="1200" height="60">{DEFS}{o}</svg>'
D.L['blank']=[]
def ini(a,b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-25 -25 250 250" width="260" height="260">{DEFS}{initial("blank",a,b)}</svg>'
jobs=[('battle',battle(),900,820,900),('cover-frame',coverframe(),600,600,600),('cover-medal',medal(),500,500,420),('vinebar',vinebar(),1200,60,900),('init-blue',ini('#1f4a97','#b02a22'),260,260,200),('init-red',ini('#b02a22','#1f4a97'),260,260,200)]
only=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k,s,w,h,ow in jobs:
        if only and k not in only: continue
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2); pg.set_content(f'<body style="margin:0;background:transparent">{s}'); pg.screenshot(path=k+'-raw.png',omit_background=True); pg.close()
        im=cv2.imread(k+'-raw.png',cv2.IMREAD_UNCHANGED).astype(np.float32); hh,ww=im.shape[:2]; rg=np.random.default_rng(sum(map(ord,k)))
        n=lambda sg:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sg))
        amp=0 if k=='vinebar' else 1.2 if 'init' in k or 'cover' in k else 2; gx,gy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
        if amp: im=cv2.remap(im,gx+n(14)*amp+n(4)*.6,gy+n(14)*amp+n(4)*.6,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        al=im[...,3:]; c=im[...,:3]; br=cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=11); br/=br.std()
        c=c*(1+.05*n(26)+.045*br+.035*n(1.2))[...,None]; wear=np.clip((n(2.2)+.8*n(40)-3.1)*1.2,0,1)[...,None]; c=c*(1-wear*.5)+np.array([130,170,195],np.float32)*wear*.5
        im=np.clip(np.concatenate([np.clip(c,0,255)*np.array([.94,.985,1.0],np.float32)+4,al],2),0,255).astype(np.uint8)
        im=cv2.resize(im,(ow,round(h*ow/w)),interpolation=cv2.INTER_AREA); im=im if k in('cover-frame','cover-medal','vinebar') else im[...,:3]
        cv2.imwrite(out+k+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,84]); cv2.imwrite(k+'.png',im)
# seamless textures: noise blurred with wrap-around edges
def tile(name,base,parts,size=512,q=80):
    rg=np.random.default_rng(7); a=np.zeros((size,size),np.float32)
    for sg,k in parts:
        x=np.tile(rg.standard_normal((size,size)).astype(np.float32),(3,3)); x=cv2.GaussianBlur(x,(0,0),sg)[size:2*size,size:2*size]; a+=k*(x-x.mean())/x.std()
    cv2.imwrite(out+name+'.webp',np.clip(np.array(base,np.float32)*(1+a)[...,None],0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,q])
if not only:
    tile('parchment',(196,226,240),[(60,.018),(18,.010),(3,.008),(.8,.012)]); tile('leather',(28,42,104),[(50,.09),(9,.05),(2.2,.11),(.9,.07)])

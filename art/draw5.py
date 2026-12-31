# The Aztec card back and the waving Aztec flag (a fourth row in units/flags.webp)
import draw as D, cv2, numpy as np, math
from draw import P,INK,DEFS
from draw6 import aframe
from playwright.sync_api import sync_playwright
out='/home/claude/repo/medieval-arena-app/units/'
def back():
    o='<rect x="50" y="50" width="500" height="800" fill="#1f6b43"/><g opacity=".5"><rect x="50" y="50" width="500" height="800" fill="url(#diaper)"/></g>'
    fret='M-54 30H54V-34H-22V6H22V-12H4' # stepped frets above and below the sun
    for y,s in((178,1),(722,-1)):
        for x in(140,300,460): o+=f'<g transform="translate({x} {y}) scale({s if x!=300 else -s} {s})">'+P(fret,'none',INK,25)+P(fret,'none','#e6b03a',14)+'</g>'
    ray=lambda a,r0,r1,w,f,sw=5: f'<g transform="translate(300 450) rotate({a})">'+P(f'M{-w} {-r0}L0 {-r1}L{w} {-r0}Z',f,INK,sw)+'</g>'
    for i in range(16): o+=f'<g transform="translate(300 450) rotate({i*22.5+11.25})">'+P('M-17 -150C-24 -190 -14 -212 0 -222C14 -212 24 -190 17 -150Z',['#2f9a5e','#b52a22'][i%2],INK,5)+P('M0 -156V-212','none','#efe0b0',3)+'</g>'
    o+=f'<circle cx="300" cy="450" r="166" fill="#b52a22" stroke="{INK}" stroke-width="7"/>'
    for i in range(8): o+=ray(i*45,104,176,30,'url(#metal)')
    for i in range(8): o+=ray(i*45+22.5,100,150,15,'#2a8f92',4)
    o+=f'<circle cx="300" cy="450" r="110" fill="#2a8f92" stroke="{INK}" stroke-width="6"/>'
    for i in range(20): a=i*math.pi/10; o+=f'<circle cx="{300+math.cos(a)*95:.1f}" cy="{450+math.sin(a)*95:.1f}" r="7.500" fill="#f3e6c4" stroke="{INK}" stroke-width="3"/>'
    o+=f'<circle cx="300" cy="450" r="78" fill="url(#metal)" stroke="{INK}" stroke-width="6"/>'
    for i in range(4): o+=f'<g transform="translate(300 450) rotate({i*90})">'+P('M-24 -30V-62H-8V-46H8V-62H24V-30Z','#b52a22',INK,4)+'</g>'
    o+=f'<circle cx="300" cy="450" r="26" fill="#1f6b43" stroke="{INK}" stroke-width="5"/>'+P('M300 432L318 450L300 468L282 450Z','#f3e6c4',INK,3.5)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 900" width="600" height="900">{DEFS}{o}{aframe("#2c6a45","#8c1f3a")}</svg>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':600,'height':900},device_scale_factor=2);pg.set_content(f'<body style="margin:0">{back()}');pg.screenshot(path='back-aztec-raw.png')
im=cv2.imread('back-aztec-raw.png').astype(np.float32);hh,ww=im.shape[:2];rg=np.random.default_rng(77)
n=lambda sg:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sg))
gx,gy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32));c=cv2.remap(im,gx+n(14)*2.2+n(4)*.7,gy+n(14)*2.2+n(4)*.7,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
br=cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=11);br/=br.std();c=c*(1+.05*n(26)+.05*br+.035*n(1.2))[...,None];wear=np.clip((n(2.2)+.8*n(40)-3.1)*1.2,0,1)[...,None];c=c*(1-wear*.6)+np.array([150,190,215],np.float32)*wear*.6
c=np.clip(c,0,255)*np.array([.94,.985,1.0],np.float32)+np.array([4,5,6],np.float32);cv2.imwrite(out+'back-aztec.webp',cv2.resize(np.clip(c,0,255).astype(np.uint8),(280,420),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])
# flag: the cloth takes its shape and shading from the English one
F=cv2.imread(out+'flags.webp',cv2.IMREAD_UNCHANGED)[:372];T=cv2.imread(out+'flag-aztec.webp').astype(np.float32);T=cv2.GaussianBlur(T,(0,0),3);row=np.zeros((124,992,4),np.uint8)
for k in range(8):
    cell=F[124:248,k*124:k*124+124].copy();o=cell.copy();x0,x1=9,103
    for x in range(x0,x1+1):
        col=cell[:,x];ys=np.where(col[:70,3]>120)[0]
        if len(ys)<8:continue
        y0,y1=ys.min(),ys.max();px=col[y0+3:y1-2,:3].astype(np.float32);wh=px[px.min(1)>95];sh=(wh.mean()/205 if len(wh)>3 else sh)
        for y in range(y0,y1+1):
            v=(y-y0+.5)/(y1-y0+1)*T.shape[0];u=(x-x0+.5)/(x1-x0+1)*T.shape[1];c=T[int(v),int(min(u,T.shape[1]-1))]
            o[y,x,:3]=np.clip(c*np.array([1,1.15,1.05])*sh*1.12+6,0,255)
    row[:,k*124:k*124+124]=o
cv2.imwrite(out+'flags.webp',np.vstack([F,row]),[cv2.IMWRITE_WEBP_QUALITY,95])

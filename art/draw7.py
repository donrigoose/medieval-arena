# The Ming flag as a true triangle, its waving pennant (fifth row of units/flags.webp) and the Ming card back
import draw as D, cv2, numpy as np, math
from draw import P,INK,DEFS
from draw6 import aframe
from playwright.sync_api import sync_playwright
here='/home/claude/repo/art/';out='/home/claude/repo/medieval-arena-app/units/'
src=cv2.imread(here+'flag-ming-source.webp')
# --- still flag: the drawing's lower-left triangle on nothing, with a gold and dark edge that follows it
S=3;w,h=720*S,480*S;m=16*S;big=cv2.resize(src,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32)
yel=np.array([3,205,255],np.float32) # BGR of the cloth
yy,xx=np.mgrid[0:h,0:w].astype(np.float32);top=yy-(xx*h/w) # above 0 inside the drawn triangle
near=(top<14*S);big[near]=yel
tri=lambda k:np.minimum.reduce([xx-k,h-k-yy,(top-k*math.hypot(1,h/w))/math.hypot(1,h/w)]) # distance to the edge of a triangle set in by k
aa=lambda d:np.clip(d/1.5+.5,0,1)[...,None]
sx=(xx*1.0-m)/(1-2.6*m/w);im=cv2.remap(big,((xx-m*.9)/(1-2.9*m/w)).astype(np.float32),(h-(h-m*.9-yy)/(1-2.9*m/w)).astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
ink=np.array([15,22,35],np.float32);gold=np.array([50,165,217],np.float32)
c=ink*np.ones_like(im);a1=aa(tri(2*S));c=c*(1-aa(tri(5*S)))+gold*aa(tri(5*S));c=c*(1-aa(tri(11*S)))+ink*aa(tri(11*S));c=c*(1-aa(tri(13.5*S)))+im*aa(tri(13.5*S))
rgba=np.dstack([c,a1*255]);pre=rgba.copy();pre[...,:3]*=a1;sm=cv2.resize(pre,(720,480),interpolation=cv2.INTER_AREA);al=np.maximum(sm[...,3:]/255,1e-3);sm[...,:3]/=al
cv2.imwrite(out+'flag-ming.webp',np.clip(sm,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92])
# --- waving pennant: takes its folds and light from the English flag
F=cv2.imread(out+'flags.webp',cv2.IMREAD_UNCHANGED)[:496];T=cv2.GaussianBlur(src.astype(np.float32),(0,0),2.5);t2=np.mgrid[0:480,0:720].astype(np.float32);T[(t2[0]-t2[1]*480/720)<12]=yel;row=np.zeros((124,992,4),np.uint8)
for k in range(8):
    cell=F[124:248,k*124:k*124+124].copy();o=cell.copy();x0,x1=9,103;o[:80,x0:]=0;sh=1
    for x in range(x0,x1+1):
        ys=np.where(cell[:70,x,3]>120)[0]
        if len(ys)<8:continue
        y0,y1=ys.min(),ys.max();px=cell[y0+3:y1-2,x,:3].astype(np.float32);wh=px[px.min(1)>95];sh=wh.mean()/205 if len(wh)>3 else sh;u=(x-x0+.5)/(x1-x0+1);ed=y0+(y1-y0+1)*u # the slanting edge
        for y in range(y0,y1+1):
            cov=np.clip(y+1-ed,0,1)
            if cov<=0:continue
            v=(y-y0+.5)/(y1-y0+1);cc=T[int(min(479,v*480)),int(min(719,u*720))]*sh*1.05
            if y-ed<1.6:cc=cc*.55
            o[y,x,:3]=np.clip(cc,0,255);o[y,x,3]=int(255*cov)
    row[:,k*124:k*124+124]=o
cv2.imwrite(out+'flags.webp',np.vstack([F,row]),[cv2.IMWRITE_WEBP_QUALITY,95])
# --- card back: imperial yellow, clouds, and a blue and white porcelain lotus
def back():
    o='<rect x="50" y="50" width="500" height="800" fill="#e8b21c"/><g opacity=".45"><rect x="50" y="50" width="500" height="800" fill="url(#diaper)"/></g>'
    def cloud(x,y,s,f): return f'<g transform="translate({x} {y}) scale({s*f} {s})">'+P('M-74 30H70C96 30 100 -4 74 -8C78 -38 40 -48 26 -26C12 -58 -36 -52 -36 -18C-62 -30 -92 -4 -74 30Z','#b52a22',INK,6)+P('M-52 16C-66 2 -46 -10 -36 4M-14 14C-34 -16 6 -40 14 -10C16 2 0 8 -4 -4M42 16C28 0 50 -20 60 -2C62 8 50 10 48 2','none','#f3e6c4',5)+'</g>'
    for x,y,s,f in((190,150,.9,1),(410,232,.9,-1),(190,742,.9,1),(410,660,.9,-1)): o+=cloud(x,y,s,f)
    o+=f'<circle cx="300" cy="450" r="170" fill="#f4ecd8" stroke="{INK}" stroke-width="7"/><circle cx="300" cy="450" r="156" fill="none" stroke="#1f4a97" stroke-width="7"/>'
    for i in range(24): o+=f'<g transform="translate(300 450) rotate({i*15})">'+P('M-9 -138Q0 -152 9 -138Q0 -128 -9 -138Z','#1f4a97','none',0)+'</g>'
    for n,r0,r1,w,c in((12,50,122,27,'#5f86c9'),(12,44,104,22,'#f4ecd8'),(8,26,76,22,'#1f4a97'),(8,16,52,14,'#f4ecd8')):
        for i in range(n): o+=f'<g transform="translate(300 450) rotate({(i+(.5 if c=="#f4ecd8" else 0))*360/n})">'+P(f'M0 {-r0}C{-w} {-r0-12} {-w} {-r1+22} 0 {-r1}C{w} {-r1+22} {w} {-r0-12} 0 {-r0}Z',c,INK,4)+'</g>'
    o+=f'<circle cx="300" cy="450" r="22" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+''.join(f'<circle cx="{300+math.cos(i*math.pi/3)*11:.1f}" cy="{450+math.sin(i*math.pi/3)*11:.1f}" r="3" fill="{INK}"/>' for i in range(6))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 900" width="600" height="900">{DEFS}{o}{aframe("#b02a22","#1f4a97")}</svg>'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':600,'height':900},device_scale_factor=2);pg.set_content(f'<body style="margin:0">{back()}');pg.screenshot(path='back-ming-raw.png')
im=cv2.imread('back-ming-raw.png').astype(np.float32);hh,ww=im.shape[:2];rg=np.random.default_rng(52)
n=lambda sg:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sg))
gx,gy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32));c=cv2.remap(im,gx+n(14)*2.2+n(4)*.7,gy+n(14)*2.2+n(4)*.7,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
br=cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=11);br/=br.std();c=c*(1+.05*n(26)+.05*br+.035*n(1.2))[...,None];wear=np.clip((n(2.2)+.8*n(40)-3.1)*1.2,0,1)[...,None];c=c*(1-wear*.6)+np.array([150,190,215],np.float32)*wear*.6
c=np.clip(c,0,255)*np.array([.94,.985,1.0],np.float32)+np.array([4,5,6],np.float32);cv2.imwrite(out+'back-ming.webp',cv2.resize(np.clip(c,0,255).astype(np.uint8),(280,420),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])

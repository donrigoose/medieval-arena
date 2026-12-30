import draw as D, cv2, numpy as np, math
from draw import P,INK,DEFS,sym,ground,frame,lion,rampant
from playwright.sync_api import sync_playwright
out='/home/claude/repo/medieval-arena-app/units/'
def tall(f):
    s=f(); body=s[len(ground()):s.index('<path fill-rule="evenodd" d="M0 0H600V900H0ZM62')]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="62 -562 476 1400" width="476" height="1400">{DEFS}<rect x="50" y="-600" width="500" height="1450" fill="url(#gold)"/><rect x="50" y="-600" width="500" height="1450" fill="url(#diaper)"/>{body}</svg>'
def canopy():
    ST,SH='#efe4c8','#b9a273'; o=''
    # tiled roofs with gables and turrets
    o+=P('M-10 64L20 26H456L486 64Z','#2a56a3')+''.join(P(f'M{x} 28v34','none','#122c5e',2.6) for x in range(24,470,16))+P('M-10 46H486','none','#7fa6de',2.4)
    for x in(79,238,397):
        big=x==238; h=6 if big else 20; w=62 if big else 50
        o+=P(f'M{x-w} 92L{x} {h}L{x+w} 92Z','#b02a22',INK,5)+P(f'M{x-w+18} 86L{x} {h+20}L{x+w-18} 86Z','url(#metal)',INK,3.5)+f'<circle cx="{x}" cy="68" r="11" fill="#1f4a97" stroke="{INK}" stroke-width="3.500"/><path d="M{x-7} 68h14M{x} 61v14" stroke="#f6ecd2" stroke-width="2.600"/><circle cx="{x}" cy="{h-1}" r="6" fill="url(#metal)" stroke="{INK}" stroke-width="3"/>'
    for x in(159,317): o+=P(f'M{x-15} 96V34H{x+15}V96Z',ST)+P(f'M{x-19} 36L{x} 4L{x+19} 36Z','#2c6a45')+P(f'M{x-5} 78V60Q{x} 48 {x+5} 60V78Z',INK,INK,2)
    # stone wall resting on three pointed arches
    d='M-10 88H486V214H474'
    for c in(397,238,79): d+=f'C{c+72} 176 {c+34} 164 {c} 136C{c-34} 164 {c-72} 176 {c-70 if c!=79 else c-77} 214'+(f'H{c-89}' if c!=79 else '')
    d+='H-10Z'; o+=P(d,ST)
    o+=P('M-10 102H486','none',INK,11)+P('M-10 102H486','none','#e6b03a',5)
    for c in(397,238,79): o+=P(f'M{c-60} 206C{c-60} 182 {c-28} 170 {c} 150C{c+28} 170 {c+60} 182 {c+60} 206','none',SH,3.2)
    for x in(159,317): o+=f'<circle cx="{x}" cy="138" r="13" fill="#b02a22" stroke="{INK}" stroke-width="4"/>'+sym('lily',x,138,.26,'#efbd42','#efbd42',.5)+P(f'M{x-13} 210H{x+13}L{x+8} 226H{x-8}Z','url(#metal)')
    for x in(24,116,196,280,360,452): o+=f'<circle cx="{x}" cy="124" r="4.500" fill="{SH}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 476 232" width="476" height="232">{DEFS}{o}</svg>'
def back(civ):
    base,a,b={'french':('#1f4a97','#b02a22','#1f4a97'),'english':('#a8281f','#1f4a97','#b02a22'),'scottish':('#e3b13a','#2c6a45','#b02a22')}[civ]
    o=f'<rect x="50" y="50" width="500" height="800" fill="{base}"/><g opacity=".5"><rect x="50" y="50" width="500" height="800" fill="url(#diaper)"/></g>'
    med='<ellipse cx="300" cy="450" rx="196" ry="230" fill="#15100c" opacity=".35"/>'
    if civ=='french': o+=''.join(sym('lily',x,y,1.5,'#f0c04a','#0f2a5e',4) for x,y in((150,160),(300,160),(450,160),(150,740),(300,740),(450,740),(120,300),(480,300),(120,600),(480,600)))+sym('lily',300,450,4.6,'url(#metal)',INK,8)
    if civ=='english': o+=lion(312,250,1.75)+lion(312,455,1.75)+lion(312,660,1.75)
    if civ=='scottish': o+=rampant(314,442,2.25)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 900" width="600" height="900">{DEFS}{o}{frame(a,b)}</svg>'
jobs=[('tall-'+k,tall(f),476,1400,476) for k,f in(('charles',D.charles),('joan',D.joan),('edward',D.edward),('bruce',D.bruce))]+[('canopy',canopy(),476,232,476)]+[('back-'+c,back(c),600,900,280) for c in('french','english','scottish')]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k,s,w,h,ow in jobs:
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2); pg.set_content(f'<body style="margin:0;background:transparent">{s}'); pg.screenshot(path=k+'-raw.png',omit_background=True); pg.close()
        im=cv2.imread(k+'-raw.png',cv2.IMREAD_UNCHANGED).astype(np.float32); hh,ww=im.shape[:2]; rg=np.random.default_rng(sum(map(ord,k)))
        n=lambda sg:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sg))
        gx,gy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32)); im=cv2.remap(im,gx+n(14)*2.2+n(4)*.7,gy+n(14)*2.2+n(4)*.7,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        al=im[...,3:]; c=im[...,:3]; br=cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=11); br/=br.std()
        c=c*(1+.05*n(26)+.05*br+.035*n(1.2))[...,None]; wear=np.clip((n(2.2)+.8*n(40)-3.1)*1.2,0,1)[...,None]; c=c*(1-wear*.6)+np.array([150,190,215],np.float32)*wear*.6
        c=np.clip(c,0,255)*np.array([.94,.985,1.0],np.float32)+np.array([4,5,6],np.float32); im=np.clip(np.concatenate([c,al],2),0,255).astype(np.uint8)
        im=cv2.resize(im,(ow,round(h*ow/w)),interpolation=cv2.INTER_AREA); im=im if k=='canopy' else im[...,:3]; cv2.imwrite(out+k+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,84]); cv2.imwrite(k+'.png',im)

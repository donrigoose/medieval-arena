# App icons: the book's leather cover, its gold corners and the shield
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import cv2, numpy as np
from playwright.sync_api import sync_playwright
import re
A='/home/claude/work/art/'; R='/home/claude/repo/medieval-arena-app/'
import draw as D
from draw import P,DEFS
G='url(#metal)'
def shield(ring):
    sw=lambda a:f'<g transform="rotate({a} 250 262)">'+P('M232 330V30L250 -12L268 30V330Z','url(#steel)','#2a0d07',8)+P('M250 26V324','none','#6d818e',6)+P('M190 336Q250 320 310 336','none','#2a0d07',36)+P('M190 336Q250 320 310 336','none','#e6b03a',21)+P('M250 344V424','none','#2a0d07',31)+P('M250 344V424','none','#7a2119',18)+f'<circle cx="250" cy="444" r="25" fill="{G}" stroke="#2a0d07" stroke-width="8"/></g>'
    S='M120 112Q250 80 380 112Q392 318 250 430Q108 318 120 112Z'
    o=(f'<circle cx="250" cy="250" r="240" fill="#2f0d06" opacity=".55"/><circle cx="250" cy="250" r="236" fill="none" stroke="#2a0d07" stroke-width="26"/><circle cx="250" cy="250" r="236" fill="none" stroke="{G}" stroke-width="15"/>' if ring else '')
    o+=sw(44)+sw(-44)+P(S,'#b52a22','#2a0d07',11)+P('M250 96Q316 98 380 112Q392 318 250 430Z','#214f9f','none',0)+P(S,'none','#2a0d07',22)+P(S,'none',G,12)
    o+=P('M164 154H212L250 324L288 154H336L270 384H230Z',G,'#2a0d07',10)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="500" height="500">{DEFS}{o}</svg>'
def render(svg):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=b.new_page(viewport={'width':500,'height':500},device_scale_factor=2);pg.set_content(f'<body style="margin:0;background:transparent">{svg}');pg.screenshot(path=A+'ic.png',omit_background=True);b.close()
    return Image.open(A+'ic.png').convert('RGBA')
L=Image.open(R+'units/leather.webp').convert('RGB').resize((1024,1024),Image.LANCZOS)
def base():
    v=np.linspace(-1,1,1024);x,y=np.meshgrid(v,v);k=1.18-.42*np.clip(np.hypot(x,y),0,1.4)[...,None]
    return Image.fromarray(np.clip(np.asarray(L)*k,0,255).astype('uint8')).convert('RGBA')
def put(bg,im,size,cy=512):
    im=im.resize((size,size),Image.LANCZOS);x,y=512-size//2,cy-size//2;sh=Image.new('RGBA',bg.size,(0,0,0,0));sh.paste((18,4,0,190),(x,y+14),im.getchannel('A'));bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)));bg.alpha_composite(im,(x,y))
plain,ring=render(shield(False)),render(shield(True))
full=base();fr=Image.open(A+'cover-frame.png').convert('RGBA').resize((1024,1024),Image.LANCZOS)
c=300;fw=Image.new('RGBA',(1024,1024),(0,0,0,0)) # gold line and the four corner plates only: small lilies would turn to mush on a phone
d=ImageDraw.Draw(fw);d.rounded_rectangle((44,44,980,980),18,outline=(42,13,7,255),width=26);d.rounded_rectangle((49,49,975,975),16,outline=(226,172,56,255),width=15)
q=fr.crop((0,0,262,262));m=Image.new('L',(262,262),0);ImageDraw.Draw(m).polygon([(0,0),(262,0),(262,30),(140,200),(200,140),(30,262),(0,262)],fill=255)
q.putalpha(Image.fromarray(np.minimum(np.asarray(q.getchannel('A')),np.asarray(Image.fromarray(((np.add.outer(np.arange(262),np.arange(262))<285)*255).astype('uint8'))))))
q=q.resize((330,330),Image.LANCZOS)
for a in range(4): fw.alpha_composite(q.rotate(0) if a==0 else q.transpose([None,Image.FLIP_LEFT_RIGHT,Image.FLIP_TOP_BOTTOM,Image.ROTATE_180][a]),[(0,0),(694,0),(0,694),(694,694)][a])
full.alpha_composite(fw);put(full,plain,790)
mask=base();put(mask,ring,760)
full.convert('RGB').resize((512,512),Image.LANCZOS).save(R+'book-512.png',optimize=True);full.convert('RGB').resize((192,192),Image.LANCZOS).save(R+'book-192.png',optimize=True);mask.convert('RGB').resize((512,512),Image.LANCZOS).save(R+'book-maskable.png',optimize=True)
S=Image.new('RGB',(1500,530),'#8899aa');S.paste(full.convert('RGB').resize((512,512)),(5,5))
def cut(im,s,r): 
    im=im.convert('RGB').resize((s,s),Image.LANCZOS);k=Image.new('L',(s*4,s*4),0);ImageDraw.Draw(k).rounded_rectangle((0,0,s*4,s*4),int(s*4*r),fill=255);return im,k.resize((s,s),Image.LANCZOS)
x=530
for im,s,r in((mask,300,.5),(mask,300,.28),(full,120,.22),(mask,72,.28),(mask,48,.5)):
    i,k=cut(im,s,r);S.paste(i,(x,20),k);x+=s+15
S.save(A+'icons.png')

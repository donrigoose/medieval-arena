# smooth the ground shadows of the rendered sheets, then save them for the game; also the cards and icons
from PIL import Image
import numpy as np,cv2
from look import r
O='/home/claude/repo/medieval-arena-app/units/'
for u,n in(('spear',140),('archer',96),('knight',148)):
    a=np.asarray(Image.open(u+'.png')).astype(np.float32);H,W=a.shape[:2];body=(a[...,:3].sum(2)>0);al=a[...,3];sh=np.where(body,0,al);out=al.copy()
    for y in range(0,H,n):
        for x in range(0,W,n):
            s=sh[y:y+n,x:x+n];b=body[y:y+n,x:x+n].astype(np.float32);g=lambda q:cv2.GaussianBlur(q,(0,0),1.5,borderType=cv2.BORDER_CONSTANT);v=g(s)/np.maximum(g(1-b),.25);o=out[y:y+n,x:x+n];o[b==0]=v[b==0]
    a[...,3]=np.clip(out,0,255);Image.fromarray(a.astype(np.uint8)).save(O+f'aztec-{u}.webp',quality=88,method=6)
cards=Image.new('RGBA',(780,260))
for i,(u,f,d,px,ox,oy) in enumerate((('archer',6,1,6.7,.56,.90),('spear',0,3,7.7,.52,.90),('knight',0,2,5.5,.40,.86))):cards.alpha_composite(r(u,260,px,f,d,ox,oy,0,3),(i*260,0))
cards.save(O+'aztec-cards.webp',quality=90,method=6)
ic=Image.new('RGBA',(720,240));ic.alpha_composite(r('icon-atlatl',240,12.6,0,0,.54,.54,0,3),(0,0));ic.alpha_composite(r('icon-spear',240,8.6,0,0,.5,.5,0,3),(240,0));ic.alpha_composite(Image.open(O+'icons.webp').convert('RGBA').crop((480,0,720,240)),(480,0));ic.save(O+'aztec-icons.webp',quality=90,method=6)
S=Image.new('RGBA',(1500,1500),(110,140,80,255));S.alpha_composite(cards,(0,0));S.alpha_composite(ic,(780,0));S.alpha_composite(Image.open(O+'flags.webp').convert('RGBA'),(0,260));S.paste(Image.open(O+'back-aztec.webp').convert('RGB'),(1000,250));p=Image.open(O+'props.webp').convert('RGBA');print(p.size);S.alpha_composite(p,(0,770));S.convert('RGB').save('../w1.png')

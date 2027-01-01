# Emotes and notification badges, painted in the same hand as the hero cards (draw.py). Scribes really did draw armoured snails and hens in the margins.
# Writes units/emotes.webp (4 across, 2 down, 200 each) and units/badges.webp (8 across, 100 each)
import math,numpy as np,cv2,sys
from draw import P,INK,DEFS,head,crown,sym
from playwright.sync_api import sync_playwright
R,B,G,Y,SK='#b02a22','#1f4a97','#2c6a45','#efbf3e','#f5d5b2'
def disc(f,body,rim='url(#metal)',dots=True):
    d=''.join(f'<circle cx="{150+126*math.cos(i*math.pi/12):.1f}" cy="{150+126*math.sin(i*math.pi/12):.1f}" r="3.200" fill="#fff0b0"/>' for i in range(24)) if dots else ''
    return f'<clipPath id="ring"><circle cx="150" cy="150" r="118"/></clipPath><circle cx="150" cy="150" r="140" fill="{rim}" stroke="{INK}" stroke-width="7"/><circle cx="150" cy="150" r="118" fill="{f}"/><circle cx="150" cy="150" r="118" fill="url(#diaper)" opacity=".75"/><g clip-path="url(#ring)">{body}</g><circle cx="150" cy="150" r="118" fill="none" stroke="{INK}" stroke-width="6"/>{d}'
eyes=lambda l,r:f'<ellipse cx="-25" cy="-3" rx="23" ry="17" fill="{SK}"/><ellipse cx="27" cy="-3" rx="23" ry="17" fill="{SK}"/>'+P(l,'none',INK,6)+P(r,'none',INK,6)
fit=lambda k,b,dy=0:f'<g transform="translate({150-150*k} {150-150*k+dy}) scale({k})">{b}</g>'
mouthless=f'<ellipse cx="1" cy="56" rx="25" ry="15" fill="{SK}"/>'
bell=lambda x,y:f'<circle cx="{x}" cy="{y}" r="13" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+P(f'M{x-7} {y+3}H{x+7}','none',INK,3.5)
def jester():
    hat=P('M-58 -22C-78 -70 -118 -76 -136 -38C-116 -46 -98 -30 -92 6Z',R)+P('M58 -22C78 -70 118 -76 136 -38C116 -46 98 -30 92 6Z',B)+P('M-62 -18C-60 -96 -24 -138 22 -128C6 -112 10 -96 34 -84C54 -70 62 -46 62 -18Q0 -46 -62 -18Z',Y)+P('M0 -38C-10 -80 2 -108 22 -128C6 -112 10 -96 34 -84C54 -70 62 -46 62 -18Q30 -34 0 -38Z',G)+bell(-136,-30)+bell(136,-30)+bell(28,-132)
    face=eyes('M-42 2Q-26 -20 -9 0','M11 0Q28 -20 45 2')+mouthless+P('M-30 42Q1 54 32 42Q30 88 1 88Q-28 88 -30 42Z','#6b1712')+P('M-25 47Q1 57 27 47L24 57Q1 65 -22 57Z','#fffaf0',INK,2.5)+P('M-15 78Q1 64 18 78Q2 90 -15 78Z','#d8604a','none',0)
    col=''.join(P(f'M{x} 232L{x+22} 290L{x+44} 232Z',c) for x,c in((70,R),(106,Y),(142,B),(178,G)))
    return disc('#e7b33a',P('M40 320Q60 246 150 236Q240 246 260 320Z',R)+P('M150 236Q240 246 260 320H150Z',B)+head(150,160,.8,'',None,True,'#6b3a20','#38506b',face+hat)+col)
def king():
    face=f'<ellipse cx="-25" cy="-12" rx="23" ry="10" fill="{SK}"/><ellipse cx="27" cy="-12" rx="23" ry="10" fill="{SK}"/>'+P('M-45 -3Q-25 -8 -6 -1M8 -1Q28 -8 47 -3','none',INK,5)+P('M-46 -24Q-28 -30 -8 -22','none','#5a3a1c',6)+P('M10 -38Q30 -54 50 -38','none','#5a3a1c',6)+mouthless+P('M-16 58Q4 62 28 44','none','#7a2119',5)+P('M30 38Q37 44 33 52','none','#7a2119',3.5)
    beard=P('M-57 -8C-54 24 -46 30 -28 36Q-12 40 0 44Q14 40 30 36C46 30 55 22 57 -8C64 50 50 96 0 112C-50 96 -64 50 -57 -8Z','#8a5a2b')+P('M-34 46Q-28 74 -18 92M34 46Q30 74 20 92M-10 84L-6 102M12 84L8 102','none','#5a3616',3.5)
    return disc(B,P('M40 300Q60 222 150 214Q240 222 260 300Z',R)+P('M92 226Q150 270 208 226L198 210Q150 240 102 210Z','#fffaf0')+''.join(P(f'M{x} {y}v10','none',INK,5) for x,y in((116,236),(138,246),(162,246),(184,236)))+head(150,150,.84,'',None,False,'#5a3a1c','#38506b',beard+face+crown(-58,60)))
def mercy():
    face=P('M-44 -20Q-28 -38 -10 -34M12 -34Q30 -38 46 -20','none','#6b3a20',6)+mouthless+P('M-22 66Q1 40 24 66','none','#7a2119',6)+''.join(P(f'M{x} 12C{x-9} 32 {x-9} 46 {x} 46C{x+9} 46 {x+9} 32 {x} 12Z','#9fd0ea',INK,3) for x in(-38,40))+P('M-30 56C-37 68 -37 78 -30 78C-23 78 -23 68 -30 56Z','#9fd0ea',INK,3)
    hood=P('M-62 20C-70 -60 -46 -96 0 -98C46 -96 70 -60 62 20C60 -30 40 -56 0 -58C-40 -56 -60 -30 -62 20Z','#8a5a2b')
    flag=P('M236 270L214 62','none',INK,15)+P('M236 270L214 62','none','#8a5a2b',8)+P('M216 66C180 42 150 88 104 60L112 122C152 148 184 102 224 128Z','#fffaf0')+P('M196 74Q176 92 188 112M152 78Q140 98 148 116','none','#c9bfa4',4)
    return disc(R,flag+P('M30 300Q50 226 136 220Q216 226 232 300Z','#6d7f4f')+head(132,172,.76,'',None,True,'#6b3a20','#38506b',hood+face))
def swords():
    def sw(f): return f'<g transform="translate(150 158) scale({f} 1) rotate(42)">'+P('M-10 62V-112L0 -132L10 -112V62Z','url(#steel)')+P('M0 -112V56','none','#5b6a78',3.5)+P('M-38 58Q0 72 38 58V74Q0 88 -38 74Z','url(#metal)')+P('M-7 78H7V112H-7Z',R)+f'<circle cx="0" cy="122" r="12" fill="url(#metal)" stroke="{INK}" stroke-width="5"/></g>'
    helm=P('M92 214C80 118 108 74 150 70C192 74 220 118 208 214Q150 244 92 214Z','url(#steel)')+P('M88 142Q150 122 212 142L210 164Q150 146 90 164Z','#17110f')+P('M150 72V236','none','url(#metal)',13)+P('M143 74V234M157 74V234','none',INK,3)+''.join(f'<circle cx="{x}" cy="{y}" r="4.500" fill="{INK}"/>' for x,y in((112,184),(126,190),(112,202),(126,208),(174,190),(188,184),(174,208),(188,202)))+f'<circle cx="120" cy="150" r="5" fill="#ff7a4a"/><circle cx="180" cy="150" r="5" fill="#ff7a4a"/>'
    plume=P('M150 74C120 20 190 4 214 44C194 36 176 44 174 72Z',R)+P('M156 66C156 40 176 28 196 36','none','#ef9a86',5)
    return disc('#e7b33a',sw(1)+sw(-1)+fit(.62,plume+helm,6))
def snail():
    sh=P('M112 214C60 176 74 92 146 88C214 88 240 150 214 196C204 214 190 222 170 224Z',Y)+P('M150 200C112 200 98 168 112 142C126 118 168 116 180 142C190 166 170 184 152 176C138 170 140 152 152 152','none',INK,9)+P('M150 200C112 200 98 168 112 142C126 118 168 116 180 142C190 166 170 184 152 176C138 170 140 152 152 152','none',R,4)+''.join(P(f'M{x} {y}L{x2} {y2}','none','#a9741c',4) for x,y,x2,y2 in((96,112,110,126),(146,90,146,108),(200,112,186,128),(222,160,202,162)))
    body=P('M262 246C200 250 96 250 62 244C40 240 34 222 44 206C34 186 36 150 58 136C78 128 92 144 90 166C92 190 106 208 134 212H210C236 214 262 226 270 240Z','#8fae5d')+P('M62 236C110 242 200 240 252 238','none','#5f7d38',5)
    hel=P('M34 158C26 112 52 92 78 104C98 114 100 140 94 160Q64 170 34 158Z','url(#steel)')+P('M34 138L66 132L64 146L36 150Z','#17110f',INK,3)+P('M62 98C56 66 86 54 104 70C90 70 82 82 80 100Z',R)
    lance=P('M8 252L96 74','none',INK,13)+P('M8 252L96 74','none','#c99a5c',6)+P('M104 44L84 78L106 88Z','url(#steel)')
    return disc('#7fa6c9',f'<rect x="20" y="222" width="260" height="80" fill="{G}"/>'+P('M20 224Q90 214 150 222T290 218','none','#163a26',5)+fit(.8,sh+body+hel+P('M44 184Q56 192 70 186','none',INK,4.5)+lance,8))
def hen():
    b=P('M84 196C70 150 104 128 142 142C178 156 208 150 226 104C262 122 262 190 226 224C194 252 116 250 84 196Z','#fbf3df')+P('M226 104C244 92 262 96 262 112M232 128C250 116 268 122 266 138M236 152C254 146 266 156 260 168','none',INK,6)+P('M128 184C150 170 190 172 206 186C192 214 152 220 128 184Z','#e5d6b2')+P('M146 192Q168 186 190 194M152 204Q168 200 182 204','none','#a08a5a',4)
    h=P('M84 200C70 168 72 128 88 104H134C140 130 138 150 146 166Z','#fbf3df')+P('M76 118C72 74 98 58 116 60C138 62 150 86 146 118Q112 130 76 118Z','url(#steel)')+P('M72 118Q112 134 150 118L148 132Q112 146 74 132Z','url(#metal)')+P('M116 60C106 30 134 16 148 30C138 32 134 42 132 62Z',R)
    f=f'<circle cx="92" cy="150" r="10" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="90" cy="151" r="4.500" fill="{INK}"/>'+P('M74 158L42 168L76 178Z','#e6902a')+P('M76 178C62 190 66 206 78 204C88 202 88 188 84 178Z',R)+P('M58 138Q50 130 56 120M46 148Q34 144 36 134','none','#9fd0ea',5)
    leg=P('M146 240V268M146 268L130 276M146 268L160 276M188 236V264M188 264L172 272M188 264L202 272','none','#c9741c',7)
    return disc(R,f'<rect x="20" y="238" width="260" height="70" fill="{G}"/>'+fit(.8,leg+b+h+f,12))
def goblets():
    def gb(x,rot,c): return f'<g transform="translate({x} 150) rotate({rot})">'+P('M-42 -62H42C44 -10 26 14 0 16C-26 14 -44 -10 -42 -62Z','url(#metal)')+f'<ellipse cx="0" cy="-62" rx="42" ry="12" fill="{c}" stroke="{INK}" stroke-width="5"/>'+P('M-8 14H8L10 60H-10Z','url(#metal)')+P('M-34 76Q0 54 34 76Q0 90 -34 76Z','url(#metal)')+f'<circle cx="0" cy="36" r="10" fill="url(#metal)" stroke="{INK}" stroke-width="4"/>'+''.join(f'<ellipse cx="{i}" cy="-22" rx="7" ry="9" fill="{k}" stroke="{INK}" stroke-width="3"/>' for i,k in((-22,R),(0,B),(22,R)))+P('M-32 -46Q-32 -14 -18 0','none','#fff6c8',5)+'</g>'
    sp=''.join(P(f'M{x} {y}C{x-8} {y+14} {x-7} {y+22} {x} {y+22}C{x+7} {y+22} {x+8} {y+14} {x} {y}Z','#8c1f3a',INK,3.5) for x,y in((150,34),(124,48),(178,46),(104,30),(198,28)))
    return disc(G,gb(98,16,'#8c1f3a')+gb(204,-16,'#8c1f3a')+sp)
def clover():
    lf=''.join(f'<g transform="translate(150 140) rotate({a})">'+P('M0 -6C-22 -26 -52 -40 -42 -72C-34 -92 -8 -88 0 -70C8 -88 34 -92 42 -72C52 -40 22 -26 0 -6Z','#3f9a5b')+P('M0 -14V-58M0 -30L-16 -48M0 -30L16 -48','none','#bfe6b0',4)+'</g>' for a in(0,90,180,270))
    return disc('#f3e6c4',P('M150 146C156 190 176 222 206 246','none',INK,17)+P('M150 146C156 190 176 222 206 246','none','#2f7a45',9)+lf)
def badge(f,body): return f'<circle cx="150" cy="150" r="140" fill="url(#metal)" stroke="{INK}" stroke-width="10"/><circle cx="150" cy="150" r="116" fill="{f}" stroke="{INK}" stroke-width="8"/>{body}'
def tower(c='#e9e2cf',broken=False):
    t=P('M98 232L106 124H194L202 232Z',c,INK,9)+(P('M92 124V80H112V94H134V80L150 96L166 70V94H188V80H208V124Z',c,INK,9) if not broken else P('M92 124V84H112V98L128 112L142 90L150 118L176 104L208 120V124Z',c,INK,9))
    return t+P('M136 232V194Q150 174 164 194V232Z','#17110f',INK,5)+(P('M170 126L150 156L172 176L154 204','none',INK,8)+P('M222 196L240 186L246 206L230 214ZM60 206L76 198L80 216L64 222Z',c,INK,6) if broken else P('M118 150H140M164 166H186M114 190H130','none','#a59a80',6))
blades=''.join(f'<g transform="translate(150 150) scale({f} 1) rotate(45)">'+P('M-11 46V-82L0 -102L11 -82V46Z','url(#steel)',INK,8)+P('M-32 42H32V58H-32Z','url(#metal)',INK,7)+P('M-8 60H8V92H-8Z','#6b3a20',INK,6)+'</g>' for f in(1,-1))
castle=P('M62 222V126H82V140H98V126H116V150H130V104H144V118H156V104H170V150H184V126H202V140H218V126H238V222Z','#e9e2cf',INK,9)+P('M132 222V190Q150 168 168 190V222Z','#17110f',INK,5)+P('M150 104V64L190 78L150 92',R,INK,7)
glass=P('M96 74H204V92H96ZM96 208H204V226H96Z','url(#metal)',INK,8)+P('M108 92H192C192 124 164 138 158 150C164 162 192 176 192 208H108C108 176 136 162 142 150C136 138 108 124 108 92Z','#f6f0de',INK,8)+P('M124 112H176Q160 134 150 144Q140 134 124 112ZM120 204Q150 168 180 204Z',R,INK,4)
soldier=P('M102 236C100 190 120 176 150 176C180 176 200 190 198 236Z',B,INK,8)+f'<circle cx="150" cy="136" r="36" fill="url(#skin)" stroke="{INK}" stroke-width="8"/>'+P('M108 132C106 86 130 72 150 72C170 72 194 86 192 132Q150 116 108 132Z','url(#steel)',INK,8)+P('M222 238V66','none',INK,15)+P('M222 238V66','none','#8a5a2b',7)+P('M222 40L208 78H236Z','url(#steel)',INK,6)
EM=dict(haha=jester,bow=king,mercy=mercy,fight=swords,slow=snail,coward=hen,well=goblets,luck=clover)
BD=dict(won=badge(B,tower()),taken=badge(R,tower()),attack=badge(R,blades),base=badge(R,castle),weak=badge(B,tower(broken=True)),broken=badge(R,tower(broken=True)),sudden=badge('#e7b33a',glass),join=badge('#e7b33a',soldier))
def paint(b,svg,seed):
    pg=b.new_page(viewport={'width':300,'height':300},device_scale_factor=2);pg.set_content(f'<body style="margin:0;background:#000"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">{DEFS}{svg}</svg>');pg.screenshot(path='e.png');pg.close();im=cv2.imread('e.png').astype(np.float32);h=w=600;rg=np.random.default_rng(seed);n=lambda s:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(rg.standard_normal((h,w)).astype(np.float32),(0,0),s));gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));dx,dy=n(14)*2+n(4)*.7,n(14)*2+n(4)*.7;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);al=np.clip(286-np.hypot(xx-300,yy-300),0,1)
    im=cv2.remap(im,gx+dx,gy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);al=cv2.remap(al,gx+dx,gy+dy,cv2.INTER_LINEAR);br=cv2.GaussianBlur(rg.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=11);br/=br.std();im*=(1+.05*n(26)+.05*br+.035*n(1.2))[...,None];wear=np.clip((n(2.2)+.8*n(40)-3.1)*1.2,0,1)[...,None];im=im*(1-wear*.5)+np.array([150,190,215],np.float32)*wear*.5;im=np.clip(im,0,255)*np.array([.94,.985,1.],np.float32)+np.array([4,5,6],np.float32);return np.dstack([np.clip(im,0,255)*al[...,None],al*255])
def main():
    out='/home/claude/repo/medieval-arena-app/units/'
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for name,jobs,size,cols in(('emotes',[f() for f in EM.values()],200,4),('badges',list(BD.values()),100,8)):
            S=np.zeros((size*-(-len(jobs)//cols),size*cols,4),np.float32)
            for i,s in enumerate(jobs):
                a=cv2.resize(paint(b,s,i+3),(size,size),interpolation=cv2.INTER_AREA);a[...,:3]/=np.maximum(a[...,3:]/255,1e-3);y,x=divmod(i,cols);S[y*size:y*size+size,x*size:x*size+size]=a
            cv2.imwrite(out+name+'.webp',np.clip(S,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86]);a=S[...,3:]/255;cv2.imwrite(name+'-view.png',(S[...,:3]*a+np.array([70,110,100])*(1-a)).clip(0,255))
if __name__=='__main__':main()

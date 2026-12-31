import re,math,random,sys
import numpy as np
from playwright.sync_api import sync_playwright
src=open('/home/claude/repo/medieval-arena-app/index.html').read()
SY=re.search(r"const SYMBOL = \{(.*?)\};",src,re.S)[1]
SYM=dict(re.findall(r"(\w+): '([^']*)'",SY)); 
SYM['lily']='M0 -35C11 -21 14 -8 7 8H-7C-14 -8 -11 -21 0 -35ZM8 8C8 -9 16 -21 27 -17C38 -12 35 4 23 3C26 -4 22 -8 18 -4C15 0 15 5 14 8ZM-8 8C-8 -9 -16 -21 -27 -17C-38 -12 -35 4 -23 3C-26 -4 -22 -8 -18 -4C-15 0 -15 5 -14 8ZM-17 7H17V14H-17ZM-5 14C-5 22 -12 26 -17 22C-13 32 -4 29 0 37C4 29 13 32 17 22C12 26 5 22 5 14Z'
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='keys': print({k:len(v) for k,v in SYM.items()}); sys.exit()
INK='#23160f'; W,H=600,900
def P(d,fill='none',st=INK,w=5,x=''): return f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def sym(k,x,y,s,f,st=INK,w=2,rot=0,flip=1): return f'<path transform="translate({x} {y}) rotate({rot}) scale({s*flip} {s})" d="{SYM[k]}" fill="{f}" stroke="{st}" stroke-width="{w/s}" paint-order="stroke" stroke-linejoin="round"/>'
def folds(ds,dark,light,w=7):
    o=''
    for d in ds: o+=P(d,'none',light,w*1.1,'transform="translate(-9 0)" opacity=".75"')+P(d,'none',dark,w)
    return o
DEFS='''<defs>
<radialGradient id="gold" cx=".45" cy=".38" r=".85"><stop offset="0" stop-color="#f3cf62"/><stop offset=".55" stop-color="#d9a532"/><stop offset="1" stop-color="#a9741c"/></radialGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe89a"/><stop offset=".5" stop-color="#e0a92f"/><stop offset="1" stop-color="#96621a"/></linearGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2=".5"><stop offset="0" stop-color="#8fa3b3"/><stop offset=".3" stop-color="#eef4f6"/><stop offset=".62" stop-color="#9db0bd"/><stop offset="1" stop-color="#4f6373"/></linearGradient>
<radialGradient id="skin" cx=".4" cy=".4" r=".75"><stop offset="0" stop-color="#fbe6cd"/><stop offset=".65" stop-color="#efc9a4"/><stop offset="1" stop-color="#bd8259"/></radialGradient>
<radialGradient id="pink"><stop offset="0" stop-color="#d8604a" stop-opacity=".6"/><stop offset="1" stop-color="#d8604a" stop-opacity="0"/></radialGradient>
<pattern id="diaper" width="44" height="44" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0H44M0 0V44" stroke="#8d5a14" stroke-width="2.6" opacity=".6"/><path d="M3 3H44M3 3V44" stroke="#fff0b0" stroke-width="1.6" opacity=".6"/><circle cx="22" cy="22" r="4.500" fill="#8d5a14" opacity=".5"/><circle cx="21" cy="21" r="2" fill="#fff2b8" opacity=".8"/></pattern>
<pattern id="mail" width="13" height="11" patternUnits="userSpaceOnUse"><rect width="13" height="11" fill="#77868f"/><path d="M0 8A6.500 6.500 0 0 1 13 8" fill="none" stroke="#dbe4e8" stroke-width="2.600"/><path d="M0 11A6.500 6.500 0 0 1 13 11" fill="none" stroke="#2d3940" stroke-width="2"/></pattern>
</defs>'''
def frame(a,b):
    dots=''
    for i in range(0,13):
        for (x,y) in ((24+i*46,24),(24+i*46,876)): dots+=f'<circle cx="{x}" cy="{y}" r="4" fill="#f6ecd2"/><path d="M{x+12} {y+7}q11 -18 22 0" stroke="#f6ecd2" stroke-width="2.600" fill="none"/>'
    for i in range(1,18):
        for x in (24,576): dots+=f'<circle cx="{x}" cy="{24+i*50}" r="4" fill="#f6ecd2"/><path d="M{x-7} {24+i*50+13}q18 11 0 24" stroke="#f6ecd2" stroke-width="2.600" fill="none"/>'
    cor=''.join(f'<rect x="{x}" y="{y}" width="58" height="58" fill="url(#metal)" stroke="{INK}" stroke-width="4"/>'+sym('lily',x+29,y+29,.75,b,INK,2) for x in(3,539) for y in(3,839))
    return f'<path fill-rule="evenodd" d="M0 0H600V900H0ZM62 62V838H538V62Z" fill="{b}"/><path fill-rule="evenodd" d="M4 4H596V896H4ZM44 44V856H556V44Z" fill="{a}"/>{dots}<rect x="4" y="4" width="592" height="892" fill="none" stroke="{INK}" stroke-width="6"/><rect x="44" y="44" width="512" height="812" fill="none" stroke="url(#metal)" stroke-width="6"/><rect x="62" y="62" width="476" height="776" fill="none" stroke="{INK}" stroke-width="5"/>{cor}'
def ground(castle=0):
    o='<rect x="50" y="50" width="500" height="800" fill="url(#gold)"/><rect x="50" y="50" width="500" height="800" fill="url(#diaper)"/>'
    return o
def head(cx,cy,s,hair,beard=None,young=False,brow='#4a2f1c',iris='#38506b',cover='',back=''):
    o=back
    o+=P('M-26 60 L-30 124 Q0 146 32 124 L28 58Z','url(#skin)')+P('M-26 84 Q0 112 28 80 L30 110 Q0 124 -28 104Z','#a96b45','none',0,'opacity=".55"')
    o+=P('M-56 -34 C-60 18 -42 66 -14 86 Q0 95 16 85 C44 64 60 16 56 -34 C54 -92 -54 -92 -56 -34Z','url(#skin)')
    o+='<path d="M56 -34C60 16 44 64 16 85Q6 92 0 91C28 70 40 20 34 -50Z" fill="#a4613c" opacity=".28"/><ellipse cx="-30" cy="26" rx="20" ry="17" fill="url(#pink)"/><ellipse cx="36" cy="24" rx="17" ry="17" fill="url(#pink)"/>'
    for x,k in((-25,1),(27,1)):
        o+=f'<g transform="translate({x} -4)">'+P('M-18 3Q-2 -15 17 2Q0 13 -18 3Z','#fffaf0',INK,3)+f'<circle cx="2" cy="-1" r="7.500" fill="{iris}"/><circle cx="2" cy="-1" r="3.800" fill="{INK}"/><circle cx="-.5" cy="-4" r="2" fill="#fff"/>'+P('M-20 3Q-2 -17 19 1','none',INK,4.6)+P('M-15 -10Q-1 -21 15 -11','none','#a4613c',2.4)+P('M-12 13Q0 18 12 12','none','#b0754e',2)+'</g>'
    o+=P('M-46 -25Q-28 -38 -8 -27','none',brow,5.5 if not young else 4)+P('M11 -27Q30 -38 48 -25','none',brow,5.5 if not young else 4)
    o+=P('M-7 -24Q-3 8 -9 24Q-13 34 -1 36Q10 37 11 29','none','#6b3a20',3.4)+P('M2 -18L3 24','none','#fff6e4',4,'opacity=".7"')
    if beard:
        c,d,l=beard; ln=l
        o+=P(f'M-57 -8C-54 24 -46 30 -28 36Q-12 40 0 44Q14 40 30 36C46 30 55 22 57 -8C64 40 54 {ln-40} 34 {ln-14}Q20 {ln-26} 14 {ln+6}Q4 {ln-12} -4 {ln+10}Q-12 {ln-16} -24 {ln-4}C-54 {ln-34} -64 44 -57 -8Z',c)
        for x in(-44,-32,-20,-7,7,20,32,44): o+=P(f'M{x} {44+abs(x)*-.4}Q{x*1.15+4} {(44+ln)/2} {x*.62} {ln-22-abs(x)*.4}','none',d,3)
        o+=P('M-26 45Q-12 33 1 40Q14 33 28 45Q14 50 1 47Q-14 51 -26 45Z',c,INK,3)+P('M-11 52Q1 59 13 52','none','#a5332a',6)
    else:
        o+=P('M-15 52Q-6 46 1 50Q9 46 17 52Q2 65 -15 52Z','#c4483a','#7a2119',2.4)+P('M-17 52Q1 57 19 52','none','#7a2119',2.6)+P('M-7 68Q2 72 11 68','none','#b0754e',2.6)
    o+=cover
    return f'<g transform="translate({cx} {cy}) scale({s})">{o}</g>'
def crown(y=-62,w=62,lis=True):
    o=P(f'M{-w} {y}Q0 {y+22} {w} {y}L{w+7} {y-40}Q0 {y-20} {-w-7} {y-40}Z','url(#metal)')
    for x,t in((-w-1,0),(-w/2,7),(0,10),(w/2,7),(w+1,0)):
        big=x in(-w-1,0,w+1)
        o+=sym('lily',x,y-53+t,.95 if big else .55,'#efbd42',INK,3) if lis else (P(f'M{x-11} {y-34+t}Q{x-16} {y-60+t} {x} {y-76+t}Q{x+16} {y-60+t} {x+11} {y-34+t}Z','url(#metal)',INK,4) if big else f'<circle cx="{x}" cy="{y-40+t}" r="7" fill="#f6ecd2" stroke="{INK}" stroke-width="3.500"/>')
    for i,x in enumerate((-46,-23,0,23,46)): o+=f'<ellipse cx="{x}" cy="{y-9+(1-abs(x)/50)*9}" rx="7.500" ry="6" fill="{["#a72420","#1f4f9c"][i%2]}" stroke="{INK}" stroke-width="2.500"/>'
    return o
def fist(x,y,s=1,flip=1,skin='url(#skin)',gaunt=False,thumb=True):
    c='url(#steel)' if gaunt else skin
    o=P('M-30 -26Q-34 -40 -14 -40L22 -38Q36 -34 34 -20L32 24Q30 40 10 40L-16 38Q-32 34 -30 18Z',c,INK,4.5)
    for yy in(-20,0,20): o+=P(f'M-28 {yy}Q0 {yy+5} 30 {yy-1}','none',INK if gaunt else '#7b4327',3.4)
    if thumb: o+=P('M-30 -22Q-46 -8 -34 6Q-14 10 6 0Q12 -8 0 -13Q-16 -12 -30 -22Z',c,INK,4)
    return f'<g transform="translate({x} {y}) scale({-s*flip} {s})">{o}</g>' # the thumb comes from the body's side and points outward
def clip(i,d): return f'<clipPath id="{i}"><path d="{d}"/></clipPath>'
LION='M-70 -8C-74 -26 -58 -40 -44 -32C-50 -44 -36 -50 -28 -40C-10 -34 16 -30 38 -36C54 -40 62 -26 60 -10C76 -24 70 -48 84 -58C98 -64 104 -46 92 -42C88 -30 90 -4 64 4C68 16 78 22 82 34L58 34C56 24 48 18 44 10C40 20 44 26 40 36L18 36C24 24 20 14 14 6C-4 10 -18 8 -26 2C-28 14 -20 24 -20 36L-42 36C-38 24 -42 14 -46 4C-56 8 -62 2 -72 -2L-92 10L-100 -4L-78 -18Z'
def lion(x,y,s):
    G='#f2c348'
    limbs=[('M-34 -12Q4 -20 40 -8',32),('M-38 -4Q-58 4 -80 -8',13),('M-26 0Q-22 16 -30 34H-42',13),('M40 -4Q52 14 40 34H28',14),('M24 0Q26 18 14 34H2',13),('M52 -14Q80 -18 68 -42Q60 -56 76 -62',8)]
    cl='M-82 -8l-9 -6M-82 -8l-10 2M-44 34l-9 -3M-44 35l-9 4M26 34l-9 -3M26 35l-9 4M0 34l-9 -3M0 35l-9 4'
    mane='M-46 -64L-34 -62L-36 -54L-16 -48L-24 -42L-8 -30L-20 -28L-14 -14L-28 -18L-30 -4L-44 -14Q-62 -14 -72 -24L-82 -26Q-88 -36 -78 -42Q-74 -54 -60 -56L-58 -66Z'
    tuft='M76 -58Q58 -70 70 -88Q72 -78 82 -80Q78 -72 92 -72Q90 -58 76 -58Z'
    o=''.join(P(d,'none',INK,w+9) for d,w in limbs)+P(cl,'none',INK,8)+P(mane,INK,INK,9)+P(tuft,INK,INK,8)+''.join(P(d,'none',G,w) for d,w in limbs)+P(cl,'none','#3f77c9',3.6)+P(mane,G,'none',0)+P(tuft,G,'none',0)
    o+=f'<circle cx="-62" cy="-40" r="4.500" fill="{INK}"/>'+P('M-44 -52Q-34 -38 -44 -22M-32 -50Q-22 -38 -30 -24M-80 -30L-68 -26M-10 -6Q8 -10 26 -4','none','#96621a',3.6)
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'
def rampant(x,y,s):
    limbs=[('M-14 -52Q26 -30 24 14Q20 40 8 56',40),('M-20 -34Q-48 -40 -70 -58',17),('M-12 -10Q-44 -4 -72 -14',17),('M8 50Q-26 44 -36 66Q-34 84 -58 86',19),('M18 40Q40 66 24 90Q14 104 -8 108',19),('M26 30Q66 40 62 0Q52 -30 74 -48Q86 -60 72 -78',9)]
    cl=''.join(f'M{a} {b}l-13 -8M{a} {b}l-15 1M{a} {b}l-11 9' for a,b in((-74,-60),(-76,-15),(-62,86),(-12,108)))
    mane='M-8 -98L10 -92L4 -84L30 -76L20 -68L40 -56L26 -52L38 -36L18 -36L22 -20L-2 -32L-22 -30L-30 -44Q-52 -44 -56 -54L-44 -58L-58 -64Q-54 -78 -38 -84L-34 -98L-22 -90Z'
    tuft='M72 -74Q54 -88 66 -108Q68 -96 78 -100Q74 -90 90 -90Q86 -74 72 -74Z'
    o=''.join(P(d,'none',INK,w+9) for d,w in limbs)+P(cl,'none',INK,9)+P(mane,INK,INK,9)+P(tuft,INK,INK,9)
    o+=''.join(P(d,'none','#b52a22',w) for d,w in limbs)+P(cl,'none','#2f5fae',4)+P(mane,'#b52a22','none',0)+P(tuft,'#b52a22','none',0)
    o+='<circle cx="-34" cy="-70" r="4.500" fill="#fff6dc"/>'+P('M-4 -84Q10 -66 0 -44M12 -78Q24 -60 14 -42M6 -20Q14 10 6 34','none','#6b1410',4)+P('M-56 -58q-12 2 -14 10','none','#2f5fae',5)
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'
CL='M62 838L62 640C76 560 122 520 208 496L300 520L392 496C478 520 524 560 538 640L538 838Z'
def charles():
    robe='M92 840C96 680 122 574 214 520L300 548L386 520C478 574 504 680 508 840Z'
    o=clip('rb',robe)+P(robe,'#214f9f')+'<g clip-path="url(#rb)">'
    for r in range(8):
        for c in range(9): o+=sym('lily',84+c*56+(r%2)*28,570+r*44,.5,'#f0c04a','#0f2a5e',1.5)
    o+='<path d="M430 520C500 600 510 700 512 850L400 850C430 720 440 620 400 540Z" fill="#081c47" opacity=".45"/>'+folds(['M182 690Q170 760 180 850','M262 700Q252 770 262 850','M352 700Q362 770 350 850','M424 690Q440 760 430 850'],'#0d2759','#7fa6de')+'</g>'+P(robe)
    # sleeves + ermine cape
    o+=P('M118 610C78 660 76 720 104 760Q136 772 176 742L196 664Z','#c0392b')+folds(['M112 672Q120 716 150 740','M136 650Q146 690 170 712'],'#701a14','#eb8a72',6)
    o+=P('M482 610C522 660 528 716 500 752Q460 772 424 740L404 664Z','#c0392b')+folds(['M488 672Q476 716 446 738'],'#701a14','#eb8a72',6)
    cape='M206 500C130 524 92 580 84 656Q130 690 184 676Q240 706 300 700Q360 706 416 676Q470 690 516 656C508 580 470 524 394 500Q300 560 206 500Z'
    o+=P(cape,'#f7f1e3')+clip('cp',cape)+'<g clip-path="url(#cp)"><path d="M400 500Q470 580 440 700L540 700V500Z" fill="#8b7d6d" opacity=".4"/>'
    for r in range(5):
        for c in range(9): 
            x,y=92+c*52+(r%2)*26,540+r*36; o+=f'<path d="M{x} {y-9}q8 13 3 22q-3 -5 -5 0q-5 -8 2 -22Z" fill="{INK}"/>'
    o+='</g>'+P(cape)
    o+=P('M236 508Q300 604 364 508','none',INK,16)+P('M236 508Q300 604 364 508','none','#e9b53b',9)+f'<circle cx="300" cy="566" r="19" fill="url(#metal)" stroke="{INK}" stroke-width="5"/><circle cx="300" cy="566" r="9" fill="#a72420"/>'
    hair='<g>'+P('M-62 -52C-92 -10 -90 50 -74 88Q-50 104 -34 82C-52 40 -56 0 -50 -40Z','#7a4a24')+P('M62 -52C92 -10 90 50 74 88Q50 104 34 82C52 40 56 0 50 -40Z','#5f3617')+P('M-74 -10Q-80 40 -60 86M-64 -20Q-68 34 -48 80','none','#c08a50',3.4)+P('M74 -10Q80 40 60 86M64 -20Q68 34 48 80','none','#2f1808',3.4)+'</g>'
    o+=head(300,380,1.28,'',None,False,'#43230f','#4a3a22',cover=P('M-34 30Q-28 44 -26 60M36 30Q32 44 30 58M-6 -44Q0 -40 8 -44M-24 -48Q0 -42 26 -48','none','#9c5a38',3)+P('M-40 48Q-24 76 0 84Q26 76 44 46Q30 62 0 66Q-26 62 -40 48Z','#8a7466','none',0,'opacity=".33"')+P('M-58 -44Q-30 -66 0 -62Q30 -66 58 -44Q50 -84 0 -84Q-50 -84 -58 -44Z','#7a4a24',INK,3)+crown(),back=hair)
    # sceptre
    o+=P('M140 838L140 220','none',INK,20)+P('M140 838L140 220','none','#e2ab33',11)+P('M137 830L137 230','none','#fff0b0',3)+f'<circle cx="140" cy="224" r="15" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+sym('lily',140,170,1.75,'#efbd42',INK,5)+fist(140,716,1)
    # orb
    o+=f'<circle cx="452" cy="672" r="42" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+P('M411 668Q452 688 493 668M452 630Q440 650 452 680','none',INK,4)+P('M452 630V584M436 600H468','none',INK,13)+P('M452 630V584M436 600H468','none','#efbd42',6)+P('M412 716Q406 690 420 690Q440 716 484 690Q498 692 494 716Q480 746 448 746Q420 744 412 716Z','url(#skin)',INK,4.5)+P('M430 706Q432 722 440 728M450 712Q452 726 458 730M470 706Q470 720 476 724','none','#7b4327',3)
    return ground()+o+frame('#1f4a97','#b02a22')
def joan():
    o=P('M126 838L126 74','none',INK,18)+P('M126 838L126 74','none','#8a5a2b',10)+P('M112 92L126 56L140 92L126 104Z','url(#steel)',INK,4)
    b='M134 104C220 82 300 128 380 104C430 90 470 96 512 112L470 152L520 196C450 180 420 206 360 214C280 226 220 190 134 218Z'
    o+=P(b,'#f8f2e2')+clip('bn',b)+'<g clip-path="url(#bn)">'+''.join(sym('lily',x,y,.62,'#e6ae37','#8d5a14',2) for x,y in((176,132),(232,142),(176,186),(232,176),(400,124),(446,134),(400,178),(446,170),(342,136),(342,190),(288,146),(288,190)))+'<path d="M250 80Q230 150 256 230M390 80Q374 150 394 230" stroke="#9c8a6c" stroke-width="13" fill="none" opacity=".45"/></g>'+P(b)+P('M136 104V218','none','#b02a22',8)
    o+=f'<circle cx="308" cy="372" r="132" fill="url(#metal)" stroke="{INK}" stroke-width="5"/><circle cx="308" cy="372" r="119" fill="none" stroke="#a72420" stroke-width="5"/>'+''.join(f'<circle cx="{308+108*math.cos(a*math.pi/18):.1f}" cy="{372+108*math.sin(a*math.pi/18):.1f}" r="3.600" fill="#8d5a14"/>' for a in range(36))
    skirt='M196 740L172 850H444L420 740Z'
    o+=P('M150 560C96 640 74 740 78 850H190L210 600Z','#b02a22')+P('M466 560C520 640 540 740 536 850H424L404 600Z','#8c1f1a')+folds(['M130 660Q106 750 112 850','M160 690Q142 770 146 850'],'#5e100d','#ea8370')+folds(['M486 660Q508 750 502 850'],'#4a0b09','#d2604f')
    o+=P('M202 720H414L436 850H178Z','url(#mail)')
    o+=P('M206 540Q308 500 410 540C434 610 430 690 408 742Q308 776 208 742C184 690 182 610 206 540Z','url(#steel)')+P('M308 526Q318 640 308 758','none',INK,4)+P('M298 540Q306 640 298 745','none','#fff',5,'opacity=".8"')+P('M200 650Q308 700 416 650M206 690Q308 740 410 690M214 724Q308 768 402 724','none','#2d3f4c',4.5)+P('M212 600Q240 560 280 556','none','#fff',6,'opacity=".7"')
    for sx in(1,-1):
        g=P('M-118 -40C-170 -40 -196 10 -184 64Q-140 86 -92 44Q-84 -8 -118 -40Z','url(#steel)')+P('M-186 30Q-140 48 -90 14M-182 52Q-138 70 -92 34','none','#2d3f4c',4)+P('M-168 0Q-150 -24 -124 -26','none','#fff',6,'opacity=".8"')+f'<circle cx="-134" cy="6" r="7" fill="#efbd42" stroke="{INK}" stroke-width="3"/>'
        o+=(P('M-176 66C-196 110 -200 150 -188 186L-146 192C-130 150 -122 110 -116 60Z','url(#steel)',INK,5,f'transform="translate(308 580) scale({sx} 1)"'))+f'<g transform="translate(308 580) scale({sx} 1)">{g}</g>'
    o+=P('M254 494Q308 474 362 494L374 548Q308 580 242 548Z','url(#steel)')+P('M246 526Q308 556 370 526','none','#2d3f4c',4)
    back=P('M-60 -50C-94 -20 -92 40 -80 74Q-52 94 -36 70Q-54 20 -50 -40Z','#5a331a')+P('M60 -50C94 -20 92 40 80 74Q52 94 36 70Q54 20 50 -40Z','#43230f')
    cover=P('M-60 -20C-66 -92 -30 -106 0 -104C34 -106 66 -90 60 -20Q52 -46 34 -54Q10 -44 -14 -52Q-46 -46 -60 -20Z','#6b3f20')+P('M-46 -50Q-34 -88 -4 -96M-28 -54Q-20 -82 2 -94M-4 -54Q0 -80 8 -96M20 -52Q22 -80 16 -96M40 -48Q40 -78 26 -92','none','#b27c47',3.4)+P('M-72 -10Q-76 30 -62 72M72 -10Q76 30 62 72','none','#b27c47',3.4)
    o+=head(308,386,1.18,'',None,True,'#5a331a','#3f6a86',cover,back)
    o+=fist(126,744,.98,1,gaunt=True)
    # sword, point down
    o+=P('M470 700L470 850','none',INK,34)+P('M470 700L470 850','none','#d9e3e8',24)+P('M470 700V850','none','#7d909c',4)+P('M418 700Q470 716 522 700','none',INK,21)+P('M418 700Q470 716 522 700','none','#e6b03a',12)+P('M470 690V620','none',INK,20)+P('M470 690V620','none','#7a2119',11)+f'<circle cx="470" cy="612" r="17" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'
    # hand on the hilt
    o+=fist(472,668,.86,-1,gaunt=True)
    return ground()+o+frame('#b02a22','#1f4a97')
def knight(cl,cl2,dk,lt):
    o=P('M196 500C120 540 76 640 70 850H200L226 540Z',cl2)+P('M404 500C480 540 524 640 530 850H400L374 540Z',cl2)+folds(['M126 620Q96 720 104 850','M160 600Q134 720 144 850'],dk,lt)+folds(['M474 620Q504 720 496 850','M440 600Q466 720 456 850'],dk,lt)
    return o
def edward():
    o=knight(0,'#21509f','#0d2759','#7fa6de')
    s='M210 520Q300 566 390 520C432 600 440 720 444 850H156C160 720 168 600 210 520Z'
    o+=P(s,'#b52a22')+clip('sc',s)+'<g clip-path="url(#sc)"><path d="M392 500C440 620 450 740 450 860H370C396 740 400 620 360 540Z" fill="#4b0a08" opacity=".45"/>'+folds(['M196 760Q186 810 190 860','M262 800Q256 830 260 860','M352 800Q360 830 354 860'],'#6b1410','#ee8a76')+'</g>'+P(s)
    o+=lion(304,638,.86)+lion(304,722,.86)+lion(304,806,.86)
    o+=P('M176 580C130 610 100 660 104 724Q132 752 166 734L208 640Z','url(#mail)')+P('M424 580C470 610 500 660 496 716Q470 752 430 730L392 640Z','url(#mail)')
    o+=P('M206 502Q300 474 394 502Q404 540 380 556Q300 596 220 556Q196 540 206 502Z','url(#mail)')
    back=P('M-58 -50C-92 -10 -86 50 -76 82Q-50 92 -36 66Z','#d8d2c4')+P('M58 -50C92 -10 86 50 76 82Q50 92 36 66Z','#b4ab9a')+P('M-70 -8Q-76 34 -62 74M70 -8Q76 34 62 74','none','#7d7465',3.4)
    o+=head(300,376,1.28,'',('#e9e3d6','#8e8575',158),False,'#8e8575','#4d6c86',P('M-58 -44Q-30 -64 0 -60Q30 -64 58 -44Q50 -84 0 -84Q-50 -84 -58 -44Z','#d8d2c4',INK,3)+crown(-60,62,False),back)
    # sword up
    o+=P('M114 600V190L132 140L150 190V600Z','#dfe8ec')+P('M132 170V600','none','#7d909c',5)+P('M122 200V590','none','#fff',4)+P('M72 616Q132 598 192 616','none',INK,23)+P('M72 616Q132 598 192 616','none','#e6b03a',13)+P('M132 620V738','none',INK,21)+P('M132 620V738','none','#5a331a',12)+f'<circle cx="132" cy="750" r="21" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+fist(132,680,1)
    o+=fist(452,730,.95,-1)+P('M420 772Q452 790 488 772L484 838H424Z','#8a5a2b')+P('M430 786H478','none','#efbd42',6)
    return ground()+o+frame('#b02a22','#1f4a97')
def bruce():
    o=knight(0,'#2f6b46','#143a24','#8cc79c')
    s='M210 520Q300 566 390 520C432 600 440 720 444 850H156C160 720 168 600 210 520Z'
    o+=P(s,'#efbf3e')+clip('sc',s)+'<g clip-path="url(#sc)"><path d="M392 500C440 620 450 740 450 860H376C400 740 404 620 366 540Z" fill="#7a4a0c" opacity=".45"/>'+folds(['M190 720Q178 790 182 860','M416 720Q426 790 422 860'],'#93600f','#fff0b0')+'</g>'+P(s)
    o+=rampant(306,694,1.12)
    o+=P('M424 580C470 610 500 660 496 716Q470 752 430 730L392 640Z','url(#mail)')+P('M176 580C130 610 100 660 104 724Q132 752 166 734L208 640Z','url(#mail)')
    back=P('M-66 -40C-86 20 -96 80 -122 118Q0 184 122 118C96 80 86 20 66 -40C60 -100 -60 -100 -66 -40Z','url(#mail)')
    cover='<path fill-rule="evenodd" d="M-68 -34C-70 -108 70 -108 68 -34C70 20 60 50 50 62C56 20 56 -20 50 -44Q0 -66 -50 -44C-56 -20 -56 20 -50 62C-60 50 -70 20 -68 -34Z" fill="url(#mail)" stroke="#23160f" stroke-width="5" stroke-linejoin="round"/>'+crown(-58,64,True)
    o+=head(312,380,1.22,'',('#b5622a','#6b3010',150),False,'#7d3f18','#3d6b4c',cover,back)
    # battle axe
    axe=P('M138 838V130','none',INK,22)+P('M138 838V130','none','#8a5a2b',13)+P('M134 830V140','none','#c99a5c',3)
    axe+=P('M128 170Q104 176 84 160L84 236Q104 224 128 232Z','url(#steel)')+P('M148 168C184 164 212 140 226 112C256 170 256 236 226 296C212 262 184 240 148 238Z','url(#steel)')+P('M226 128C246 180 246 232 226 280','none','#fff',5)+P('M166 184Q196 180 210 164M166 222Q196 226 210 244','none','#2d3f4c',3.6)+f'<rect x="122" y="160" width="32" height="86" rx="6" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'
    o+=f'<g transform="translate(122 0) translate(0 60) scale(.8) translate(-138 -90)">{axe}</g>'+P('M122 838V400','none',INK,20)+P('M122 838V400','none','#8a5a2b',12)
    o+=fist(122,690,1)+fist(450,730,.95,-1)+P('M420 772Q452 790 488 772L484 838H424Z','#8a5a2b')+P('M430 786H478','none','#efbd42',6)
    return ground()+o+frame('#2c6a45','#b02a22')
L={'charles':['M158 62C150 30 128 18 102 18C54 18 22 54 22 100C22 148 54 182 104 182C132 182 152 168 162 140C146 160 132 166 118 166C86 166 70 140 70 100C70 58 86 34 110 34C124 34 134 44 134 58C134 74 150 78 158 62Z'],
'joan':['M58 24C84 14 134 14 158 26L152 42C142 36 134 36 132 44L132 130C132 166 110 188 74 188C46 188 32 170 36 152C40 136 62 138 64 154C66 166 76 170 81 163C87 156 87 146 87 130L87 46C85 36 74 36 64 42Z'],
'edward':['M158 62C150 30 128 18 102 18C54 18 22 54 22 100C22 148 54 182 104 182C132 182 152 168 162 140C146 160 132 166 118 166C86 166 70 140 70 100C70 58 86 34 110 34C124 34 134 44 134 58C134 74 150 78 158 62Z','M66 91H122C128 82 138 80 148 86V114C138 120 128 118 122 109H66Z'],
'bruce':['M22 20H80V176L90 187H16L34 174V36Z','M76 20C132 10 168 32 165 68C163 94 142 107 118 110L126 118C142 140 152 164 184 166L182 182C152 194 126 186 114 160C104 140 98 118 76 113V98C104 100 121 90 121 66C121 44 102 34 76 38Z']}
def initial(k,f1,f2):
    vine=''
    def curl(x,y,r,a,cl,fl=1):
        d='M0 0';t=0
        pts=[(r*(1-i/26)*math.cos(i*.42),fl*r*(1-i/26)*math.sin(i*.42)) for i in range(23)]
        d='M'+'L'.join(f'{px:.1f} {py:.1f}' for px,py in pts)
        lv=''.join(f'<ellipse transform="translate({pts[i][0]*1.28:.1f} {pts[i][1]*1.28:.1f}) rotate({math.degrees(math.atan2(pts[i][1],pts[i][0])):.0f})" rx="{r*.24:.1f}" ry="{r*.12:.1f}" fill="{cl}" stroke="{INK}" stroke-width="1.500"/>' for i in(3,7,11))
        return f'<g transform="translate({x} {y}) rotate({a})">{lv}'+P(d,'none',INK,r*.2)+P(d,'none',cl,r*.12)+f'<circle r="{r*.2}" fill="#d8402f" stroke="{INK}" stroke-width="1.800"/></g>'
    G,R_,C='#79b26a','#ef9a86','#f3e6c4'
    for x,y,r,a,c,fl in((30,30,30,180,G,1),(170,30,30,0,C,-1),(30,170,30,180,C,-1),(170,170,30,0,G,1),(104,100,40,200,G,1),(100,14,11,0,R_,1),(100,187,11,0,R_,1),(12,100,11,90,R_,1),(188,100,14,-90,R_,1)): vine+=curl(x,y,r,a,c,fl)
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="1.800" fill="#fff6dc"/>' for x in range(14,200,14) for y in range(14,200,14) if (x+y)%28==0)
    let=''.join(P(d,'url(#metal)',INK,7) for d in L[k])+''.join(P(d,'url(#metal)','#fff0b0',1.6) for d in L[k])
    return f'<rect x="-22" y="-22" width="244" height="244" fill="url(#metal)" stroke="{INK}" stroke-width="5"/><rect x="-10" y="-10" width="220" height="220" fill="{f1}" stroke="{INK}" stroke-width="4"/><path d="M-10 210L210 -10V210Z" fill="{f2}"/><rect x="-10" y="-10" width="220" height="220" fill="none" stroke="{INK}" stroke-width="4"/>{dots}{vine}{let}'
def main():
    import cv2
    out='/home/claude/repo/medieval-arena-app/units/'
    jobs=[(k,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 900" width="600" height="900">{DEFS}{f()}</svg>',600,900) for k,f in(('charles',charles),('joan',joan),('edward',edward),('bruce',bruce))]
    jobs+=[('init-'+k,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-25 -25 250 250" width="260" height="260">{DEFS}{initial(k,a,b)}</svg>',260,260) for k,a,b in(('charles','#1f4a97','#b02a22'),('joan','#b02a22','#1f4a97'),('edward','#1f4a97','#8c1f1a'),('bruce','#2c6a45','#b02a22'))]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for k,s,w,h in jobs:
            pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2); pg.set_content(f'<body style="margin:0">{s}'); pg.screenshot(path=k+'-raw.png'); pg.close()
            im=cv2.imread(k+'-raw.png').astype(np.float32); hh,ww=im.shape[:2]; rg=np.random.default_rng(len(k)+ord(k[-1]))
            n=lambda sig:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sig))
            # hand-drawn wobble
            gx,gy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32)); amp=2.2 if h>300 else 1.2
            im=cv2.remap(im,gx+n(14)*amp+n(4)*.7,gy+n(14)*amp+n(4)*.7,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
            # uneven pigment, brush drag, fine grain, worn flecks
            br=cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=11); br/=br.std()
            im*=(1+.05*n(26)+.05*br+.035*n(1.2))[...,None]
            wear=np.clip((n(2.2)+.8*n(40)-3.1)*1.2,0,1)[...,None]; im=im*(1-wear*.6)+np.array([150,190,215],np.float32)*wear*.6
            dark=np.clip((n(1.1)-3.3),0,1)[...,None]; im*=1-dark*.5
            im=np.clip(im,0,255); im=im*np.array([.94,.985,1.0],np.float32)+np.array([4,5,6],np.float32)
            im=cv2.resize(np.clip(im,0,255).astype(np.uint8),(w,h) if h>300 else (200,200),interpolation=cv2.INTER_AREA)
            cv2.imwrite(k+'.png',im); cv2.imwrite(out+('hero-'+k if h>300 else k)+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,84])
    r=[cv2.imread(k+'.png') for k in('charles','joan','edward','bruce')]; i=[cv2.imread('init-'+k+'.png') for k in('charles','joan','edward','bruce')]
    row=np.hstack(r); r2=np.hstack([np.pad(x,((0,0),(200,200),(0,0))) for x in i]); cv2.imwrite('sheet.png',np.vstack([row,r2]))
if __name__=='__main__': main()

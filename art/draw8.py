# The Ming heroes: Hongwu, Yuan Chonghuan and Qin Liangyu. Same hand as draw.py
import draw as D, draw4 as F, math, sys
from draw import P,INK,folds,head,fist,clip,frame,ground
from draw6 import plume,aframe
IV='<radialGradient id="tan" cx=".4" cy=".4" r=".75"><stop offset="0" stop-color="#f6d9ae"/><stop offset=".65" stop-color="#e2b47e"/><stop offset="1" stop-color="#b27f4d"/></radialGradient><pattern id="lam" width="30" height="34" patternUnits="userSpaceOnUse"><rect width="30" height="34" fill="#7d8894"/><path d="M1 30V7Q15 -4 29 7V30Z" fill="#aeb8c2" stroke="#23160f" stroke-width="2.600"/><path d="M8 26V12" stroke="#e9eef2" stroke-width="3" stroke-linecap="round"/><path d="M0 32.500H30" stroke="#b02a22" stroke-width="3.500"/></pattern><pattern id="lamg" width="30" height="34" patternUnits="userSpaceOnUse"><rect width="30" height="34" fill="#a9782a"/><path d="M1 30V7Q15 -4 29 7V30Z" fill="#e6b03a" stroke="#23160f" stroke-width="2.600"/><path d="M8 26V12" stroke="#fff0b0" stroke-width="3" stroke-linecap="round"/><path d="M0 32.500H30" stroke="#8c1f1a" stroke-width="3.500"/></pattern>'
G,R,B,Y='#2f8f5b','#b52a22','#1f4a97','#e6b03a'
def face(x,y,s,cover,back='',young=False,iris='#2c1c12',brow='#17100c'):
    h=head(x,y,s,'',None,young,brow,iris,cover,back)
    return h.replace('url(#skin)','url(#tan)').replace('M-18 3Q-2 -15 17 2Q0 13 -18 3Z','M-19 0Q-2 -12 19 -2Q2 10 -19 0Z').replace('M-20 3Q-2 -17 19 1','M-21 1Q-2 -14 22 -5')
def moustache(l=98,w=5,goatee=True,c='#17110f'):
    o=P(f'M-4 44Q-22 42 -30 58Q-36 76 -32 {l}M6 44Q24 42 32 58Q38 76 34 {l}','none',INK,w+4)+P(f'M-4 44Q-22 42 -30 58Q-36 76 -32 {l}M6 44Q24 42 32 58Q38 76 34 {l}','none',c,w)
    if goatee: o+=P(f'M-13 74Q1 66 16 74Q18 {l+6} 2 {l+34}Q-14 {l+6} -13 74Z',c,INK,3)+P(f'M-4 84Q-6 {l} 0 {l+20}M7 84Q9 {l} 3 {l+16}','none','#57463d',2.6)
    return o
def cloud(x,y,s,f,c='#f3e6c4',d='#b8a06a'): return f'<g transform="translate({x} {y}) scale({s*f} {s})">'+P('M-74 30H70C96 30 100 -4 74 -8C78 -38 40 -48 26 -26C12 -58 -36 -52 -36 -18C-62 -30 -92 -4 -74 30Z',c,INK,6)+P('M-52 16C-66 2 -46 -10 -36 4M-14 14C-34 -16 6 -40 14 -10C16 2 0 8 -4 -4M42 16C28 0 50 -20 60 -2C62 8 50 10 48 2','none',d,5)+'</g>'
def dragon(x,y,s): # a coiled gold dragon for the emperor's chest
    b='M-6 -58C46 -66 66 -20 34 2C10 18 -34 4 -46 30C-56 56 -16 74 18 58'
    o=P(b,'none',INK,29)+P(b,'none',Y,20)+P(b,'none','#fff0b0',4,'stroke-dasharray="3 11"')
    o+=P('M-2 -78C-34 -88 -58 -70 -60 -48L-76 -40L-58 -34C-50 -24 -30 -26 -18 -38Z',Y,INK,4.5)+P('M-24 -80Q-20 -102 -40 -106M-8 -80Q2 -100 -10 -112M-70 -44Q-92 -48 -96 -30M-66 -34Q-80 -20 -72 -8','none',INK,5)+f'<circle cx="-38" cy="-62" r="5.500" fill="{INK}"/>'
    for ax,ay,f in((44,-14,1),(-40,40,-1),(4,14,1)): o+=P(f'M{ax} {ay}l{f*20} 14l{f*12} -8M{ax+f*20} {ay+14}l{f*12} 6M{ax+f*20} {ay+14}l{f*2} 13','none',INK,5)
    o+=P('M18 58Q40 50 44 70Q30 62 24 76Q20 66 10 70Z',R,INK,4)
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'
def hongwu(): # the founding emperor: dragon robe, gold crown, and the tally that calls out his guard
    o=IV+'<rect x="50" y="50" width="500" height="800" fill="#8c1f1a"/>'
    for y in range(80,860,66):
        for x in range(76,560,66): o+=P(f'M{x-30} {y-30}H{x+30}V{y+30}H{x-30}ZM{x-14} {y-14}H{x+14}V{y+14}H{x-14}ZM{x} {y-30}V{y-14}M{x} {y+14}V{y+30}M{x-30} {y}H{x-14}M{x+14} {y}H{x+30}','none','#c98a2c',5)
    o+='<rect x="50" y="50" width="500" height="800" fill="#5a100d" opacity=".42"/>'
    o+=f'<circle cx="300" cy="330" r="214" fill="url(#gold)" stroke="{INK}" stroke-width="7"/><circle cx="300" cy="330" r="196" fill="none" stroke="{R}" stroke-width="8"/>'
    for x,y,s,f in((158,300,.52,1),(442,300,.52,-1),(206,176,.46,1),(394,176,.46,-1)): o+=cloud(x,y,s,f)
    robe='M196 520C120 556 84 680 74 850H526C516 680 480 556 404 520Q300 566 196 520Z'
    o+=P(robe,'#eebb22')+clip('hr',robe)+'<g clip-path="url(#hr)">'+''.join(cloud(x,y,.24,1,'#f8dc7a','#c98a1c') for x,y in((130,640),(470,640),(176,820),(424,820),(196,566),(404,566)))+'<path d="M420 520C490 620 510 740 520 860H404C440 740 430 620 392 540Z" fill="#7a4a06" opacity=".32"/>'+folds(['M160 650Q136 750 140 850','M440 650Q466 750 462 850'],'#a87412','#ffe9a0')+'</g>'+P(robe)
    o+=f'<circle cx="300" cy="670" r="92" fill="#b52a22" stroke="{INK}" stroke-width="6"/><circle cx="300" cy="670" r="82" fill="none" stroke="{Y}" stroke-width="5"/>'+dragon(306,676,.92)
    o+=P('M166 776Q300 812 434 776L438 806Q300 842 162 806Z','#1f6b43')+''.join(f'<rect x="{x-15}" y="{790+(1-abs(x-300)/140)*16-13:.0f}" width="30" height="26" rx="4" fill="url(#metal)" stroke="{INK}" stroke-width="4"/>' for x in(196,248,300,352,404))
    o+=P('M206 518C222 494 260 486 300 486Q340 486 394 518Q366 556 300 556Q234 556 206 518Z',R)+P('M222 518Q300 566 378 518','none',Y,6)+P('M250 494Q300 530 350 494L342 480H258Z','#f7f1e3')
    # crown: gold mesh over black, two gold wings, two small dragons after a pearl
    cr=P('M-60 -30C-66 -84 -36 -100 0 -100C36 -100 66 -84 60 -30Q0 -56 -60 -30Z','#1b1614')+P('M-40 -86C-46 -126 -22 -142 0 -142C22 -142 46 -126 40 -86Q0 -98 -40 -86Z','url(#metal)')+P('M-28 -92Q-30 -122 -10 -134M0 -94V-138M28 -92Q30 -122 10 -134M-38 -104Q0 -118 38 -104','none','#8a5a12',3)+P('M-63 -30Q0 -58 63 -30L62 -48Q0 -76 -62 -48Z','url(#metal)')+P('M-40 -60Q-34 -84 -12 -80Q-18 -70 -28 -60M40 -60Q34 -84 12 -80Q18 -70 28 -60','none',Y,6)+f'<circle cx="0" cy="-76" r="8" fill="#f6ecd2" stroke="{INK}" stroke-width="3"/>'
    wings=P('M-46 -84C-60 -120 -58 -160 -34 -172C-16 -168 -8 -150 -4 -128L-8 -84Z','url(#metal)')+P('M46 -84C60 -120 58 -160 34 -172C16 -168 8 -150 4 -128L8 -84Z','url(#metal)')+P('M-42 -96Q-48 -136 -32 -160M42 -96Q48 -136 32 -160','none','#8a5a12',3.6)+f'<circle cx="0" cy="-152" r="9" fill="#b52a22" stroke="{INK}" stroke-width="4"/>'
    side=P('M-58 -30Q-62 -4 -54 12M58 -30Q62 -4 54 12','none','#17110f',9)
    o+=face(300,404,1.2,side+cr+moustache(112,5)+P('M-13 53Q1 58 16 52','none','#7a2119',3),wings)
    # sleeves, the guard's tally raised in one hand and the sword's hilt in the other
    o+=P('M150 610C92 640 70 690 82 744L172 758L206 660Z','#eebb22')+P('M450 610C508 640 530 690 518 744L428 758L394 660Z','#d9a41a')+P('M82 744L172 758L170 782L80 768ZM518 744L428 758L430 782L520 768Z',R)
    o+=P('M132 744V640','none',INK,14)+P('M132 744V640','none',R,7)+P('M96 470Q132 440 168 470L172 632Q132 654 92 632Z','url(#metal)')+P('M106 482Q132 460 158 482L160 620Q132 636 104 620Z',R,INK,4)+P('M132 490L108 530M132 490L156 530M120 536H144M112 556H150V584L140 588M128 556V612','none',Y,6.500)+f'<circle cx="132" cy="462" r="7" fill="{INK}"/>'
    o+=P('M468 846V560','none',INK,26)+P('M468 846V680','none','#8c1f1a',17)+P('M468 700V566','none','#2b1a12',17)+P('M458 690L478 676M458 664L478 650M458 638L478 624M458 612L478 598','none',Y,4)+P('M432 716Q468 690 504 716L498 738Q468 720 438 738Z','url(#metal)')+f'<circle cx="468" cy="556" r="17" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+P('M468 574Q440 590 446 622','none',R,7)
    o+=fist(132,770,1,1,'url(#tan)')+fist(468,776,1,-1,'url(#tan)')
    return o+aframe('#eebb22','#b02a22')
def cannon(x,y,s,f=1):
    o=''.join(f'<circle cx="{cx}" cy="34" r="34" fill="#7a4c26" stroke="{INK}" stroke-width="6"/><circle cx="{cx}" cy="34" r="24" fill="#b98350" stroke="{INK}" stroke-width="4"/><circle cx="{cx}" cy="34" r="8" fill="#3a2413" stroke="{INK}" stroke-width="3"/>'+''.join(P(f'M{cx} 34L{cx+math.cos(a)*23:.0f} {34+math.sin(a)*23:.0f}','none',INK,4) for a in[i*math.pi/3+.3 for i in range(6)]) for cx in(-34,))
    return f'<g transform="translate({x} {y}) scale({s*f} {s})">'+P('M-96 40L-20 2L40 14L30 34L-80 58Z','#8a5a2b')+f'<g transform="rotate(-16)">'+P('M-74 -24Q-90 -4 -74 18L92 8V-18Z','#8f6a2a')+P('M92 -26H110V16H92ZM-48 -26V20M4 -22V14','none',INK,5)+P('M92 -26H110V16H92Z','#c99a3c')+P('M-60 -10L84 -10','none','#e8c878',5)+f'<ellipse cx="110" cy="-5" rx="6" ry="17" fill="{INK}"/><circle cx="-88" cy="-4" r="10" fill="#c99a3c" stroke="{INK}" stroke-width="4"/>'+'</g>'+o+'</g>'
def volley(): # cannonballs crossing the sky from left to right, each trailing a few strokes of wind
    o=''
    for x,y,r in((92,124,11),(168,96,17),(236,132,10),(262,84,13),(352,78,17),(404,128,11),(448,98,15),(516,142,17),(424,186,11)):
        k=(x-300)/230*.75;n=math.hypot(1,k);u,v=1/n,k/n # which way it flies: up on the left, down on the right
        for q,l in((-.62,2.6),(.05,3.7),(.68,2.4)): a,b=x-u*r*1.25-v*r*q,y-v*r*1.25+u*r*q;c,d=a-u*r*l,b-v*r*l;o+=P(f'M{a:.0f} {b:.0f}Q{(a+c)/2:.0f} {(b+d)/2-r*.12*l:.0f} {c:.0f} {d+r*.14*l:.0f}','none',INK,max(2.6,r*.26))
        o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2b2b30" stroke="{INK}" stroke-width="4"/>'+P(f'M{x-r*.45:.1f} {y-r*.1:.1f}Q{x-r*.35:.1f} {y-r*.5:.1f} {x+r*.1:.1f} {y-r*.52:.1f}','none','#a9adb6',max(2.4,r*.2))
    return o
def idle(x,y): # a hand at rest on the wall, fingers over the edge, thumb outward
    f=''.join(f'<rect x="{a}" y="{34-h}" width="17" height="{42+h}" rx="8.500" fill="url(#tan)" stroke="{INK}" stroke-width="4.500"/>' for a,h in((-32,0),(-16,0),(0,0),(16,4)))
    return f'<g transform="translate({x} {y})">'+P('M27 8C46 14 54 34 48 56C44 66 33 62 32 50L26 40Z','url(#tan)',INK,4.500)+f+P('M-28 -4C-35 14 -36 30 -33 46Q0 58 33 44C35 26 32 10 28 -4Z','url(#tan)',INK,5)+P('M-30 44Q0 56 30 42','none','#e2b47e',8)+P('M-16 32V46M0 34V48M17 32V45','none','#a06c3c',3.400)+P('M-38 -26H38V-2H-38Z','url(#metal)')+'</g>'
def yuan(): # on the wall of Ningyuan, a volley from his guns passing overhead
    o=IV+'<rect x="50" y="50" width="500" height="800" fill="url(#gold)"/><rect x="50" y="50" width="500" height="800" fill="url(#diaper)"/>'
    # a gate tower and the wall
    o+=P('M50 420H550V850H50Z','#a89a80')+''.join(P(f'M{x} 420V390H{x+30}V420','#bfb195') for x in range(62,540,58))+''.join(P(f'M{50+(r%2)*32+i*64} {440+r*30}h{44}','none','#7c6f58',4) for r in range(13) for i in range(8) if 50+(r%2)*32+i*64<500)
    o+=P('M392 390V300H520V390Z','#8c1f1a')+''.join(P(f'M{x} 390V304','none','#e6b03a',5) for x in(412,440,472,500))+P('M366 304Q392 290 400 260H512Q520 290 546 304Z','#3f5a4c')+P('M396 262Q412 246 416 226H496Q500 246 516 262Z','#4d6c5b')+P('M414 228H498','none',INK,12)
    # smoke and shot
    for x,y,r in((108,300,42),(150,262,36),(86,250,34),(128,214,30)): o+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#efe6d2" stroke="{INK}" stroke-width="5"/>'
    o+=''.join(P(f'M{x-14} {y+6}q12 14 28 0','none','#b7a98a',4) for x,y in((108,304),(150,264),(88,250)))+volley()
    # cloak and armour
    o+=P('M190 520C116 560 82 700 74 850H526C518 700 484 560 410 520Z',R)+folds(['M126 660Q104 760 108 850','M474 660Q496 760 492 850'],'#6b1410','#ee8a76')
    body='M212 520Q300 560 388 520C416 600 424 720 428 850H172C176 720 184 600 212 520Z'
    o+=P(body,'url(#lam)')+clip('yb',body)+f'<g clip-path="url(#yb)">{F.shade(.25)}</g>'+P(body)
    for sx in(-1,1): o+=P(f'M{300+sx*86} 514C{300+sx*150} 516 {300+sx*196} 560 {300+sx*204} 640L{300+sx*132} 668Q{300+sx*118} 590 {300+sx*76} 556Z','url(#lam)')+P(f'M{300+sx*204} 640L{300+sx*132} 668','none',Y,10)
    o+=f'<circle cx="256" cy="622" r="34" fill="url(#metal)" stroke="{INK}" stroke-width="5"/><circle cx="256" cy="622" r="20" fill="#efe6c8" stroke="{INK}" stroke-width="3"/><circle cx="344" cy="622" r="34" fill="url(#metal)" stroke="{INK}" stroke-width="5"/><circle cx="344" cy="622" r="20" fill="#d9cda6" stroke="{INK}" stroke-width="3"/>'
    o+=P('M176 718Q300 752 424 718L426 748Q300 782 174 748Z','#5b2a16')+P('M270 730H330V772H270Z','url(#metal)')+P('M284 742H316V760H284Z',R,INK,3)
    o+=P('M206 520Q300 596 394 520Q374 492 352 490Q300 530 248 490Q226 492 206 520Z',B)+P('M222 520Q300 578 378 520','none',Y,6)
    flap=P('M-62 -34C-82 10 -84 60 -74 106L-40 112Q-52 50 -48 -6ZM62 -34C82 10 84 60 74 106L40 112Q52 50 48 -6Z','url(#lam)')
    hel=P('M-64 -28C-72 -86 -40 -124 0 -130C40 -124 72 -86 64 -28Q0 -56 -64 -28Z','url(#steel)')+P('M0 -128V-52M-38 -106Q-34 -74 -36 -44M38 -106Q34 -74 36 -44','none','#5b6a78',4)+P('M-68 -26Q0 -56 68 -26L68 -44Q0 -74 -68 -44Z','url(#metal)')+P('M-14 -58Q0 -88 14 -58Q0 -48 -14 -58Z',R,INK,4)+P('M-8 -128L-5 -164H5L8 -128Z','url(#metal)')+P('M0 -162C-34 -172 -44 -206 -20 -222C-18 -206 -6 -206 0 -224C8 -206 20 -206 22 -220C44 -202 34 -172 0 -162Z',R)
    o+=face(300,404,1.2,moustache(84,5)+P('M-13 53Q1 58 16 52','none','#7a2119',3)+hel,flap)
    # red signal flag raised, hand on the sword
    o+=P('M128 840V150','none',INK,20)+P('M128 840V150','none','#8a5a2b',11)+P('M134 172H262L228 214L262 256H134Z',R)+P('M146 186H232M146 242H232','none',Y,6)+f'<circle cx="172" cy="214" r="15" fill="url(#metal)" stroke="{INK}" stroke-width="4"/>'+P('M128 150L118 126L128 104L138 126Z','url(#metal)')
    o+=P('M96 650C80 690 82 730 92 752H166L172 676Z','#7c1a15')+P('M88 726H168V750H88Z','url(#metal)')+fist(128,762,1,1,'url(#tan)')+P('M504 650C520 690 518 730 508 752H434L428 676Z','#7c1a15')
    o+=P('M50 806H550V850H50Z','#b5a78c')+P('M50 806H550V818H50Z','#d8ccb0')+''.join(P(f'M{x} 818V850','none','#7c6f58',4) for x in range(90,550,62))+idle(470,752)
    return o+aframe('#1f4a97','#b02a22')
def qin(): # the woman general of Shizhu: white cloak, and the white ash spear with a hook and a ring
    o=IV+'<rect x="50" y="50" width="500" height="800" fill="url(#gold)"/><rect x="50" y="50" width="500" height="800" fill="url(#diaper)"/>'
    o+=P('M50 470C90 380 120 300 158 330C190 356 196 420 232 400C262 380 280 300 320 300C356 300 366 390 400 396C430 400 440 300 478 290C516 284 536 380 550 420V850H50Z','#5f9a76')+P('M50 560C110 500 150 520 200 548C260 580 330 520 390 540C450 560 500 500 550 530V850H50Z','#3f7a57')+P('M120 380Q134 350 148 344M300 350Q310 324 324 318M462 340Q472 312 486 308','none','#e8f2e4',5)
    def bamboo(x,k):
        q=P(f'M{x} 850V60','none',INK,22)+P(f'M{x} 850V60','none','#4f9a4a',13)+P(f'M{x-3} 850V60','none','#a6d38a',3)+''.join(P(f'M{x-10} {y}H{x+10}','none',INK,4) for y in range(100+k*20,850,92))
        for y,f in((130,1),(222,-1),(330,1),(420,-1)): q+=''.join(f'<g transform="translate({x+f*8} {y+k*14}) rotate({f*a})">'+P('M0 0C14 -16 40 -20 62 -4C40 6 16 10 0 0Z' if f>0 else 'M0 0C-14 -16 -40 -20 -62 -4C-40 6 -16 10 0 0Z','#3f8a43',INK,4)+'</g>' for a in(-18,16,48))
        return q
    o+=bamboo(78,0)+bamboo(522,2)
    cl='M196 520C126 560 94 690 84 850H516C506 690 474 560 404 520Z'
    o+=P(cl,'#f4ecd8')+folds(['M136 650Q116 750 120 850','M464 650Q484 750 480 850','M170 600Q150 720 158 850','M430 600Q450 720 442 850'],'#b9a987','#fffaf0')
    body='M222 520Q300 556 378 520C404 600 398 690 404 742C414 780 418 820 420 850H180C182 820 186 780 196 742C202 690 196 600 222 520Z'
    o+=P(body,'url(#lam)')+clip('qb',body)+f'<g clip-path="url(#qb)">{F.shade(.22)}</g>'+P(body)
    o+=P('M196 730Q300 766 404 730L408 760Q300 796 192 760Z',R)+P('M200 744Q300 780 400 744','none',Y,5)+P('M280 760Q270 810 256 850H292L300 780L312 850H346Q330 810 320 760Z',R)+f'<circle cx="300" cy="764" r="18" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'
    o+=f'<circle cx="300" cy="632" r="32" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+P('M300 612C318 620 322 642 300 654C278 642 282 620 300 612Z',R,INK,4)
    o+=P('M200 522C222 496 256 486 300 486Q344 486 400 522Q372 552 344 540Q300 572 256 540Q228 552 200 522Z',R)+P('M218 520Q300 578 382 520','none',Y,6)
    back=P('M-60 -40C-86 -4 -84 60 -78 108L-46 116Q-56 50 -48 -20Z','#17110f')+P('M60 -40C86 -4 84 60 78 108L46 116Q56 50 48 -20Z','#100b0a')+P('M-46 -112C-104 -96 -118 -30 -128 34L-108 26L-104 50C-92 0 -80 -50 -40 -88Z',R)+P('M46 -112C104 -96 118 -30 128 34L108 26L104 50C92 0 80 -50 40 -88Z','#8c1f1a')
    hair=P('M-59 -14C-70 -92 -34 -108 0 -108C34 -108 70 -92 59 -14Q50 -46 2 -78Q-48 -46 -59 -14Z','#17110f')+f'<ellipse cx="0" cy="-126" rx="33" ry="29" fill="#17110f" stroke="{INK}" stroke-width="5"/>'+P('M-42 -50Q-30 -80 -4 -94M42 -50Q30 -80 6 -94M-16 -140Q0 -152 16 -140','none','#5b4a44',3.6)
    crown=P('M-44 -96Q0 -120 44 -96L40 -112Q0 -136 -40 -112Z','url(#metal)')+P('M0 -116C-10 -140 -30 -150 -44 -142C-34 -160 -10 -164 0 -146C10 -164 34 -160 44 -142C30 -150 10 -140 0 -116Z','url(#metal)')+f'<circle cx="0" cy="-124" r="7" fill="{R}" stroke="{INK}" stroke-width="3"/>'+P('M-66 -132L66 -120','none',INK,9)+P('M-66 -132L66 -120','none',Y,4)+f'<circle cx="-68" cy="-132" r="8" fill="#f6ecd2" stroke="{INK}" stroke-width="3"/><circle cx="68" cy="-120" r="8" fill="#f6ecd2" stroke="{INK}" stroke-width="3"/>'
    o+=face(300,404,1.18,hair+crown+P('M-16 51Q1 60 18 50','none','#7a2119',3),back,True)
    # the white pole, taller than she is
    o+=P('M146 640C96 660 84 700 92 750L164 762L198 670Z','#f4ecd8')+P('M454 640C504 660 516 700 508 750L436 762L402 670Z','#e2d8be')
    o+=P('M132 846V200','none',INK,24)+P('M132 846V200','none','#f6efdc',15)+P('M127 840V210','none','#fff',3)+P('M112 200H152L146 236H118Z','url(#metal)')+P('M132 70C150 110 154 150 146 200H118C110 150 114 110 132 70Z','url(#steel)')+P('M132 86V194','none','#5b6a78',4)+P('M148 168C182 170 190 206 168 226C176 200 166 190 146 192Z','url(#steel)')+P('M118 236Q92 262 104 300Q118 290 120 306Q132 288 142 306Q148 288 160 298Q170 262 146 236Z',R)
    o+=f'<circle cx="132" cy="836" r="17" fill="none" stroke="{INK}" stroke-width="11"/><circle cx="132" cy="836" r="17" fill="none" stroke="#aeb8c2" stroke-width="5"/>'
    o+=P('M470 846V700','none',INK,22)+P('M470 846V700','none','#8c1f1a',13)+P('M436 700Q470 680 504 700L498 718Q470 704 442 718Z','url(#metal)')+f'<circle cx="470" cy="654" r="13" fill="url(#metal)" stroke="{INK}" stroke-width="4"/>'+P('M470 690V664','none',INK,17)+P('M470 690V664','none','#2b1a12',9)
    o+=P('M88 742L166 754L164 776L86 764ZM512 742L434 754L436 776L514 764Z',R)+fist(132,776,.95,1,'url(#tan)')+fist(470,752,.95,-1,'url(#tan)')
    return o+aframe('#2c6a45','#b02a22')
D.L['hongwu']=['M10 20H72V187H10L26 174V34ZM128 20H190L174 34V174L190 187H128Z','M66 88H134V120H66Z']
D.L['yuan']=['M6 20H66L108 96L142 20H192L122 124V174L138 187H60L76 174V124L22 34Z']
D.L['qin']=['M100 16C46 16 16 54 16 102C16 152 48 188 100 188C112 188 122 186 130 182C144 198 168 204 192 194V178C178 180 168 176 162 166C176 150 184 128 184 102C184 54 152 16 100 16ZM100 36C124 36 134 64 134 102C134 142 124 168 100 168C76 168 66 142 66 102C66 64 76 36 100 36Z']
F.ALL=dict(hongwu=hongwu,yuan=yuan,qin=qin)
F.COL=dict(hongwu=('#b02a22','#c98a1c'),yuan=('#1f4a97','#b02a22'),qin=('#2c6a45','#b02a22'))
if __name__=='__main__': F.main(sys.argv[1:] or list(F.ALL))

# Five more heroes: du Guesclin, William the Conqueror, the Black Prince, the Black Douglas and Black Agnes. Same hand as draw.py
import draw as D, cv2, numpy as np, math, sys
from draw import P,INK,DEFS,sym,folds,head,crown,fist,clip,frame,ground,knight,lion,initial
from playwright.sync_api import sync_playwright
STEEL_LINE='#2d3f4c'
TORSO='M210 520Q300 566 390 520C432 600 440 720 444 850H156C160 720 168 600 210 520Z'
def shade(i): return f'<path d="M392 500C440 620 450 740 450 860H372C398 740 402 620 362 540Z" fill="#000" opacity="{i}"/>'
def sleeves(fill='url(#mail)'): return P('M176 580C130 610 100 660 104 724Q132 752 166 734L208 640Z',fill)+P('M424 580C470 610 500 660 496 716Q470 752 430 730L392 640Z',fill)
def coif(cover): return '<path fill-rule="evenodd" d="M-68 -34C-70 -108 70 -108 68 -34C70 20 60 50 50 62C56 20 56 -20 50 -44Q0 -66 -50 -44C-56 -20 -56 20 -50 62C-60 50 -70 20 -68 -34Z" fill="url(#mail)" stroke="#23160f" stroke-width="5" stroke-linejoin="round"/>'+cover
MAILBACK=P('M-66 -40C-86 20 -96 80 -122 118Q0 184 122 118C96 80 86 20 66 -40C60 -100 -60 -100 -66 -40Z','url(#mail)')
def guesclin(): # squat, plain, battle-worn. A black two-headed eagle on silver under a red band, an axe on the shoulder, trees behind
    o=ground()
    for x,y,s in((104,470,1.0),(492,440,1.12),(70,610,.8),(528,600,.86)): # the forest he rides through
        o+=P(f'M{x-9*s} {y+190*s}L{x-6*s} {y}H{x+6*s}L{x+10*s} {y+190*s}Z','#7a4f25',INK,4)
        for dx,dy,r in((0,-70,62),(-44,-22,48),(44,-24,48),(0,4,50)):
            pts=[]; n=11
            for i in range(n): a=i/n*2*math.pi; pts.append((x+(dx+math.cos(a)*r)*s,y+(dy+math.sin(a)*r*.86)*s))
            d=f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'+''.join(f'Q{(pts[i][0]+pts[(i+1)%n][0])/2+math.cos((i+.5)/n*2*math.pi)*13*s:.1f} {(pts[i][1]+pts[(i+1)%n][1])/2+math.sin((i+.5)/n*2*math.pi)*13*s:.1f} {pts[(i+1)%n][0]:.1f} {pts[(i+1)%n][1]:.1f}' for i in range(n))+'Z'
            o+=P(d,'#4f8046' if dy>-60 else '#699a55',INK,4)+P(f'M{x+(dx-r*.4)*s:.1f} {y+(dy-r*.2)*s:.1f}q{12*s} {-16*s} {28*s} {-8*s}M{x+(dx+r*.05)*s:.1f} {y+(dy+r*.25)*s:.1f}q{12*s} {-14*s} {26*s} {-6*s}','none','#cfe0a0',3)
    o+=P('M150 540C84 580 60 690 58 850H200L226 540Z','url(#mail)')+P('M450 540C516 580 540 690 542 850H400L374 540Z','url(#mail)')
    s='M190 540Q300 588 410 540C452 620 456 730 458 850H142C144 730 148 620 190 540Z'
    o+=P(s,'#eee7d6')+clip('gc',s)+'<g clip-path="url(#gc)">'+shade(.16)+folds(['M178 740Q168 800 172 860','M424 740Q434 800 430 860'],'#8f8570','#ffffff',6)
    # two-headed eagle
    E='M300 612C284 610 276 596 262 592C246 588 238 600 224 602C238 610 246 616 258 618C270 622 280 634 284 648C262 640 240 640 214 628C196 640 186 664 180 694C196 690 204 694 208 708C218 700 230 702 234 718C244 708 256 708 262 720C258 740 246 752 236 760C254 762 268 756 278 746C280 764 284 780 300 800C316 780 320 764 322 746C332 756 346 762 364 760C354 752 342 740 338 720C344 708 356 708 366 718C370 702 382 700 392 708C396 694 404 690 420 694C414 664 404 640 386 628C360 640 338 640 316 648C320 634 330 622 342 618C354 616 362 610 376 602C362 600 354 588 338 592C324 596 316 610 300 612Z'
    o+=P(E,'#1d1a1c',INK,4)+P('M224 602l-14 2l12 8M376 602l14 2l-12 8M246 760l-10 14M354 760l10 14','none','#c03226',5)+P('M208 660Q236 668 262 662M204 684Q234 690 262 684M392 660Q364 668 338 662M396 684Q366 690 338 684M300 660V770','none','#6d665e',3)+'<circle cx="250" cy="601" r="3.500" fill="#fff"/><circle cx="350" cy="601" r="3.500" fill="#fff"/>'
    o+=P('M120 640L480 800','none',INK,30)+P('M120 640L480 800','none','#b52a22',20)+P('M120 634L480 794','none','#ee8a76',3)+'</g>'+P(s)
    o+=P('M150 600C104 630 84 680 92 744Q124 772 158 748L196 660Z','url(#mail)')+P('M450 600C496 630 516 680 508 740Q478 768 442 744L404 660Z','url(#mail)')
    for sx in(1,-1): o+=f'<g transform="translate(300 590) scale({sx} 1)">'+P('M-104 -44C-160 -50 -196 -10 -186 40Q-144 58 -96 24Z','url(#steel)')+P('M-184 14Q-142 34 -98 4','none',STEEL_LINE,4)+P('M-166 -14Q-148 -32 -120 -34','none','#fff',6,'opacity=".8"')+'</g>'
    o+=P('M204 520Q300 490 396 520Q408 560 384 576Q300 612 216 576Q192 560 204 520Z','url(#mail)')
    # broad face, broken nose, stubble, an open steel cap
    cap=coif(P('M-70 -34C-74 -96 -40 -128 0 -132C40 -128 74 -96 70 -34Q0 -58 -70 -34Z','url(#steel)')+P('M0 -131V-48','none',STEEL_LINE,4)+P('M-50 -58Q-46 -98 -18 -116','none','#fff',6,'opacity=".8"')+P('M-73 -34Q0 -62 73 -34L72 -20Q0 -46 -72 -20Z','url(#metal)')+''.join(f'<circle cx="{x}" cy="{-37-(1-abs(x)/62)*11:.0f}" r="4" fill="{INK}"/>' for x in(-54,-28,0,28,54)))
    stub=P('M-50 34C-48 64 -34 82 -12 90Q0 94 14 90C38 80 50 60 52 30Q34 48 20 42Q0 34 -18 42Q-34 48 -50 34Z','#5b4636','none',0,'opacity=".5"')+P('M-24 43Q-10 36 1 41Q12 36 26 43','none','#3a2517',6)+P('M34 -34L46 10M30 -14l14 -5','none','#a5432f',3.6)
    o+=f'<g transform="translate(0 0)">{head(300,408,1.34,"",None,False,"#2f1d12","#4a3a22",stub+cap,MAILBACK)}</g>'
    # axe over the shoulder
    o+='<g transform="translate(944 0) scale(-1 1)">'+P('M470 838V210','none',INK,22)+P('M470 838V210','none','#8a5a2b',13)+P('M466 830V220','none','#c99a5c',3)+P('M480 246C516 242 540 222 556 196C582 250 582 312 556 366C540 334 516 316 480 314Z','url(#steel)')+P('M556 212C574 258 574 306 556 350','none','#fff',5)+P('M460 250L430 236V324L460 310Z','url(#steel)')+f'<rect x="454" y="238" width="32" height="84" rx="6" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+'</g>'
    o+=fist(462,742,1,-1)+fist(128,758,.95)+P('M100 800Q130 816 164 800L160 846H104Z','#8a5a2b')+P('M106 812H158','none','#efbd42',6)
    return o+frame('#1f4a97','#b02a22')
def william(): # Norman king: nasal helm, mail, kite shield, mace, and one of his towers behind
    o=ground()
    S='#d9c79f'; x,y=470,392
    o+=P('M396 560Q470 500 548 560V700H380Z','#5d8a4c')+P('M418 540Q470 508 520 540','none','#3c6334',5)
    o+=P(f'M{x-50} 560V230H{x+50}V560Z',S)+P(f'M{x-62} 232V188h25v18h25v-18h24v18h25v-18h25v44Z',S,INK,5)+P(f'M{x-8} 300v-36q8 -14 16 0v36ZM{x-8} 420v-36q8 -14 16 0v36Z',INK,INK,2)
    for a,b in((-34,262),(16,340),(-40,360),(20,458),(-30,470)): o+=P(f'M{x+a} {b}h22M{x+a+8} {b+14}h20','none','#8e7b52',3.4)
    o+=P(f'M{x} 188V108','none',INK,8)+P(f'M{x} 112q34 -14 62 4q-10 16 0 32q-28 -16 -62 0Z','#b52a22',INK,4)+f'<circle cx="{x+26}" cy="130" r="6" fill="#efbd42" stroke="{INK}" stroke-width="2.500"/>'
    o+=knight(0,'#7a3b8c','#43174f','#c79ad4')
    o+=P(TORSO,'url(#mail)')+clip('wm',TORSO)+f'<g clip-path="url(#wm)">{shade(.35)}</g>'+P(TORSO)
    o+=P('M160 742Q300 786 442 742L444 776Q300 820 158 776Z','#8a4a22')+P('M164 752Q300 794 438 752','none','#d9995a',3)+f'<rect x="276" y="756" width="48" height="46" rx="7" fill="url(#metal)" stroke="{INK}" stroke-width="5"/><rect x="288" y="768" width="24" height="22" rx="3" fill="#8a4a22" stroke="{INK}" stroke-width="3.500"/>'
    o+=sleeves()
    o+=P('M206 512Q300 484 394 512Q404 546 380 562Q300 600 220 562Q196 546 206 512Z','url(#metal)')+''.join(f'<circle cx="{a}" cy="{b}" r="9" fill="{c}" stroke="{INK}" stroke-width="3"/>' for a,b,c in((236,542,'#a72420'),(300,558,'#1f4f9c'),(364,542,'#a72420')))
    mous=P('M-34 46Q-20 30 0 38Q20 30 36 46Q30 62 14 52Q2 46 -12 52Q-28 62 -34 46Z','#8d4a1e',INK,3.4)+P('M-26 47Q-14 38 -4 42M28 47Q16 38 6 42','none','#d08b4a',3)
    helm=P('M-72 -26C-74 -78 -36 -140 0 -164C36 -140 74 -78 72 -26Q0 -50 -72 -26Z','url(#steel)')+P('M0 -160V-46','none',STEEL_LINE,5)+P('M-50 -56Q-40 -104 -14 -132','none','#fff',7,'opacity=".8"')+P('M-76 -26Q0 -54 76 -26L74 -8Q0 -36 -74 -8Z','url(#metal)')+P('M-11 -34H11L9 34Q0 42 -9 34Z','url(#metal)')+P('M0 -28V30','none','#96621a',3)+''.join(f'<circle cx="{a}" cy="{-25-(1-abs(a)/62)*12:.0f}" r="5" fill="{["#a72420","#1f4f9c"][i%2]}" stroke="{INK}" stroke-width="2"/>' for i,a in enumerate((-56,-32,32,56)))
    o+=head(300,396,1.26,'',None,False,'#6b3514','#4d6c86',mous+coif(helm),MAILBACK)
    # mace held up
    o+=P('M118 838V260','none',INK,22)+P('M118 838V260','none','#8a5a2b',13)+P('M114 830V270','none','#c99a5c',3)
    o+=''.join(P(f'M118 218m{math.cos(a)*20:.0f} {math.sin(a)*20:.0f}l{math.cos(a-.35)*30:.0f} {math.sin(a-.35)*30:.0f}l{math.cos(a+1.1)*14:.0f} {math.sin(a+1.1)*14:.0f}Z','url(#metal)',INK,4) for a in [i*math.pi/4 for i in range(8)])+f'<circle cx="118" cy="218" r="36" fill="url(#steel)" stroke="{INK}" stroke-width="5"/><circle cx="108" cy="206" r="9" fill="#fff" opacity=".8"/>'+P('M100 262H136','none','#efbd42',9)+fist(118,700,1)
    # kite shield with two gold lions on red
    K='M372 604Q452 566 532 604C540 700 508 800 452 868C396 800 364 700 372 604Z'
    o+=P(K,'#b52a22')+clip('ks',K)+'<g clip-path="url(#ks)">'+lion(456,660,.6)+lion(456,738,.52)+'<path d="M500 580Q560 700 470 880H560V580Z" fill="#4b0a08" opacity=".4"/></g>'+P(K,'none','url(#metal)',11)+P(K)
    return o+frame('#b02a22','#1f4a97')
def prince(): # young, in black armour, three white feathers, sword on the ground
    o=ground()
    o+=knight(0,'#2a2a31','#0b0b0f','#7d7f8c')
    BL='<linearGradient id="black" x1="0" y1="0" x2="1" y2=".6"><stop offset="0" stop-color="#3a3f4a"/><stop offset=".3" stop-color="#8b93a3"/><stop offset=".55" stop-color="#363a45"/><stop offset="1" stop-color="#14151b"/></linearGradient>'
    o+=BL
    o+=P('M206 740L176 852H440L414 740Z','url(#mail)')
    b='M206 540Q300 500 394 540C430 610 426 700 408 756Q300 792 192 756C174 700 172 610 206 540Z'
    # a jupon quartered with lilies and lions, worn over the black plate
    o+=P(b,'#b52a22')+clip('pb',b)+'<g clip-path="url(#pb)"><path d="M160 500H300V656H160ZM300 656H450V800H300Z" fill="#214f9f"/>'
    o+=''.join(sym('lily',x,y,.56,'#f0c04a','#0f2a5e',2) for x,y in((222,560),(266,560),(222,610),(266,610),(332,690),(376,690),(332,736),(376,736)))+lion(354,586,.42)+lion(354,628,.42)+lion(244,694,.42)+lion(244,738,.42)
    o+=P('M300 500V800M160 656H440','none',INK,4)+shade(.3)+P('M176 556H424','none','#f3ead2',9)+''.join(P(f'M{x} 556v24','none','#f3ead2',11) for x in(212,300,388))+'</g>'+P(b)
    o+=P('M190 744Q300 784 412 744L410 772Q300 812 190 772Z','url(#metal)')+''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#a72420" stroke="{INK}" stroke-width="2.500"/>' for x,y in((222,764),(262,775),(302,779),(342,775),(382,764)))
    for sx in(1,-1):
        o+=f'<g transform="translate(300 590) scale({sx} 1)">'+P('M-176 56C-196 100 -198 140 -186 176L-146 182C-130 140 -122 100 -116 50Z','url(#black)')+P('M-190 128Q-166 140 -138 130','none','#0b0b0f',4)+P('M-112 -48C-168 -50 -196 0 -186 54Q-142 76 -92 34Q-84 -16 -112 -48Z','url(#black)')+P('M-188 24Q-142 44 -92 8M-184 44Q-140 62 -94 28','none','#0b0b0f',4)+P('M-168 -8Q-152 -32 -122 -36','none','#dfe5f0',6,'opacity=".85"')+f'<circle cx="-136" cy="0" r="7" fill="#efbd42" stroke="{INK}" stroke-width="3"/></g>'
    o+=P('M232 500Q300 474 368 500L378 552Q300 586 222 552Z','url(#black)')+P('M226 530Q300 562 374 530','none','#0b0b0f',4)+P('M244 510Q270 498 300 496','none','#dfe5f0',5,'opacity=".8"')
    back=P('M-60 -50C-86 -20 -84 34 -74 60Q-52 76 -40 54Q-54 14 -50 -40Z','#6a4320')+P('M60 -50C86 -20 84 34 74 60Q52 76 40 54Q54 14 50 -40Z','#4a2c12')
    fe=''
    for a,h in((-26,150),(26,150),(0,176)): fe+=f'<g transform="translate(0 -84) rotate({a})">'+P(f'M-7 0C-34 {-h*.4:.0f} -30 {-h*.85:.0f} -8 {-h}C16 {-h-10} 34 {-h+8} 26 {-h+34}C20 {-h+22} 10 {-h+24} 12 {-h+38}C28 {-h*.5:.0f} 20 -20 7 0Z','#f8f2e2')+P(f'M0 0Q4 {-h*.5:.0f} 0 {-h+16}M-3 {-h*.3:.0f}l-14 -14M-2 {-h*.5:.0f}l-17 -14M4 {-h*.4:.0f}l13 -14M4 {-h*.6:.0f}l14 -12','none','#a3957a',3)+'</g>'
    cor=P('M-66 -58Q0 -36 66 -58L72 -88Q0 -64 -72 -88Z','url(#metal)')+''.join(P(f'M{x-9} {-82+(1-abs(x)/66)*18:.0f}l9 -26l9 26Z','url(#metal)',INK,4) for x in(-60,-30,30,60))+''.join(f'<circle cx="{x}" cy="{-69+(1-abs(x)/60)*17:.0f}" r="6" fill="{["#a72420","#1f4f9c"][i%2]}" stroke="{INK}" stroke-width="2.500"/>' for i,x in enumerate((-44,-15,15,44)))
    hair=P('M-60 -18C-66 -92 -30 -106 0 -104C34 -106 66 -90 60 -18Q52 -44 30 -50Q0 -42 -30 -50Q-50 -44 -60 -18Z','#7a4e26')+P('M-44 -50Q-34 -84 -6 -96M-22 -50Q-16 -80 4 -94M22 -50Q24 -78 16 -94M42 -46Q42 -76 26 -92','none','#c08a50',3.4)
    o+=head(300,404,1.2,'',None,True,'#5a3719','#3f5f86',hair+fe+cor+P('M-14 74Q0 80 16 74','none','#7a4e26',5),back)
    # sword, point down, both hands
    o+=P('M300 700V852','none',INK,36)+P('M300 700V852','none','#e2eaee',26)+P('M300 700V852','none','#7d909c',4)+P('M300 690V580','none',INK,21)+P('M300 690V580','none','#24242a',12)+f'<circle cx="300" cy="566" r="19" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'
    o=o.replace('<!--h-->','')
    # forearms from the elbows to the hilt, each with its own cuff, then the hand that belongs to it
    def forearm(ex,ey,wx,wy,a=35,b=23):
        L=math.hypot(wx-ex,wy-ey); t=math.degrees(math.atan2(wy-ey,wx-ex)); up=-1 if wx>ex else 1 # up: the lit side
        g=P(f'M0 {-a}Q{L*.45:.0f} {-a-5} {L:.0f} {-b}V{b}Q{L*.45:.0f} {a+7} 0 {a}Z','url(#black)')+P(f'M{L*.3:.0f} {-a-1}Q{L*.3+9:.0f} 0 {L*.3:.0f} {a+3}','none','#0b0b0f',4)+P(f'M{L*.36:.0f} {up*(a-11)}L{L*.66:.0f} {up*(b-2)}','none','#dfe5f0',5,'opacity=".8"')
        g+=P(f'M{L*.7:.0f} {-b-11}Q{L*.7-9:.0f} 0 {L*.7:.0f} {b+11}L{L+3:.0f} {b}V{-b}Z','url(#black)')+P(f'M{L*.7+8:.0f} {-b-7}Q{L*.7:.0f} 0 {L*.7+8:.0f} {b+7}','none','#e6b03a',5)
        g+=f'<ellipse cx="0" cy="0" rx="35" ry="39" fill="url(#black)" stroke="{INK}" stroke-width="5"/><circle cx="0" cy="0" r="8" fill="#efbd42" stroke="{INK}" stroke-width="3"/>'+P(f'M-17 {up*22}Q-2 {up*31} 14 {up*24}','none','#dfe5f0',5,'opacity=".8"')
        return f'<g transform="translate({ex} {ey}) rotate({t:.1f})">{g}</g>'
    guard=P('M240 712Q300 730 360 712','none',INK,23)+P('M240 712Q300 730 360 712','none','#e6b03a',13)
    h=forearm(140,758,274,676)+forearm(460,758,328,632)+guard+fist(296,668,.94,1,gaunt=True,thumb=False)+fist(304,622,.94,-1,gaunt=True,thumb=False)
    return o+h.replace('url(#steel)','url(#black)')+frame('#1f4a97','#b02a22')
def douglas(): # dark, hooded, half in shadow, his badge a red heart under three stars. Night sky
    o='<rect x="50" y="50" width="500" height="800" fill="#1c2a4d"/><rect x="50" y="50" width="500" height="800" fill="url(#diaper)" opacity=".35"/>'
    o+=f'<circle cx="462" cy="164" r="50" fill="#f6e9b8" stroke="{INK}" stroke-width="5"/><circle cx="438" cy="150" r="44" fill="#1c2a4d"/>'
    for x,y,r in((108,130,12),(180,96,8),(256,140,7),(350,104,9),(518,250,9),(96,250,8),(520,98,7),(150,196,6),(414,262,7),(88,372,7),(516,372,8)):
        o+=P('M'+'L'.join(f'{x+math.cos(i*math.pi/4)*(r if i%2==0 else r*.36):.1f} {y+math.sin(i*math.pi/4)*(r if i%2==0 else r*.36):.1f}' for i in range(8))+'Z','#f7e6a4',INK,2)
    C='M190 470C120 520 72 640 60 850H540C528 640 480 520 410 470Z'
    o+=P(C,'#26343a')+folds(['M130 640Q100 750 104 850','M168 600Q140 730 148 850','M470 640Q500 750 496 850','M432 600Q460 730 452 850'],'#0c1417','#5d7580')
    s='M232 540Q300 570 368 540C400 610 408 730 410 850H190C192 730 200 610 232 540Z'
    o+=P(s,'#f0ead9')+clip('dg',s)+'<g clip-path="url(#dg)">'+P('M170 520H430V642H170Z','#2f5fae',INK,4)+''.join(P('M'+'L'.join(f'{x+math.cos(-math.pi/2+i*math.pi/5)*(21 if i%2==0 else 9):.1f} {600+math.sin(-math.pi/2+i*math.pi/5)*(21 if i%2==0 else 9):.1f}' for i in range(10))+'Z','#f7f1e3',INK,3) for x in(248,300,352))
    o+=P('M300 806C258 770 238 742 240 710C242 684 268 672 288 684Q296 690 300 700Q304 690 312 684C332 672 358 684 360 710C362 742 342 770 300 806Z','#b52a22')+P('M256 710Q258 694 274 692','none','#f3a08e',6)+shade(.28)+'</g>'+P(s)
    # crown on the heart
    o+=P('M270 676L264 648L282 660L300 642L318 660L336 648L330 676Q300 686 270 676Z','url(#metal)',INK,4)
    o+=P('M190 470C160 540 180 700 196 850H140C130 700 130 560 190 470Z','#1b272c')+P('M410 470C440 540 420 700 404 850H460C470 700 470 560 410 470Z','#141d21')
    o+=f'<circle cx="300" cy="528" r="23" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+P('M234 512Q268 536 300 528Q332 536 366 512','none',INK,14)+P('M234 512Q268 536 300 528Q332 536 366 512','none','#b98a2c',7)+f'<circle cx="300" cy="528" r="11" fill="#a72420" stroke="{INK}" stroke-width="3"/>'
    hood=P('M-94 104C-116 20 -110 -84 -44 -132Q0 -160 44 -132C110 -84 116 20 94 104Q60 128 44 104C62 60 66 0 54 -34Q0 -88 -54 -34C-66 0 -62 60 -44 104Q-60 128 -94 104Z','#26343a')+P('M-86 60C-98 -10 -88 -70 -44 -108M-70 84C-84 20 -80 -34 -58 -62','none','#5d7580',5)+P('M86 60C98 -10 88 -70 44 -108','none','#0c1417',6)
    sh='<path d="M-56 -40Q0 -92 56 -40L56 -8Q0 -40 -56 -8Z" fill="#0c1417" opacity=".5"/><path d="M12 -60L58 -40C62 20 46 66 14 88Z" fill="#0c1417" opacity=".42"/>'
    o+=head(300,390,1.26,'',('#1d1816','#5a4a42',126),False,'#15100e','#5a4a2a',sh+hood,P('M-60 -60Q0 -120 60 -60L70 90H-70Z','#0c1417',INK,4))
    # dagger held close, hand out of the cloak
    o+=P('M150 660V430L164 396L178 430V660Z','#dfe8ec')+P('M164 424V650','none','#7d909c',4)+P('M158 440V640','none','#fff',4)+P('M124 664Q164 650 204 664','none',INK,20)+P('M124 664Q164 650 204 664','none','#b98a2c',11)+P('M164 668V748','none',INK,20)+P('M164 668V748','none','#3a2a22',11)+f'<circle cx="164" cy="756" r="15" fill="url(#metal)" stroke="{INK}" stroke-width="5"/>'+fist(164,712,.98,gaunt=False)
    return o+frame('#2c6a45','#b02a22')
def agnes(): # a dark-haired countess on her wall, wiping the dust away with a cloth
    o=ground(); S='#d9c79f'
    o+=P('M50 330H132V286H188V330H250V850H50ZM350 330H412V286H468V330H550V850H350Z',S)
    for a,b in((70,372),(150,420),(66,470),(486,372),(420,420),(496,470),(74,560),(500,560)): o+=P(f'M{a} {b}h38M{a+14} {b+18}h34','none','#8e7b52',4)
    # stone shot bouncing off
    o+=f'<circle cx="500" cy="196" r="30" fill="#9b958a" stroke="{INK}" stroke-width="5"/>'+P('M484 184q8 -12 22 -10','none','#e8e4da',5)+P('M462 236L436 262M480 246L466 282M446 210L412 222','none',INK,6)
    robe='M196 520C130 560 92 680 84 850H516C508 680 470 560 404 520Z'
    o+=P(robe,'#2f6b46')+clip('ag',robe)+'<g clip-path="url(#ag)">'+''.join(P(f'M{x} {y}l9 -9l9 9l-9 9Z','#f0c04a','#143a24',2) for r,y in enumerate(range(560,850,46)) for x in range(70+(r%2)*28,540,56))+'<path d="M420 520C490 620 510 740 516 860H400C430 740 430 620 392 540Z" fill="#0c2415" opacity=".45"/>'+folds(['M160 640Q140 750 146 850','M232 700Q222 780 228 860','M372 700Q382 780 376 860','M440 640Q462 750 456 850'],'#143a24','#8cc79c')+'</g>'+P(robe)
    f='M246 540Q300 566 354 540L372 850H228Z'
    o+=P(f,'#b52a22')+clip('af',f)+'<g clip-path="url(#af)">'+shade(.2)+folds(['M272 620Q264 740 268 850','M326 620Q336 740 332 850'],'#6b1410','#ee8a76')+'</g>'+P(f)
    o+=P('M224 690Q300 722 376 690L378 716Q300 748 222 716Z','url(#metal)')+P('M300 726V840','none',INK,16)+P('M300 726V840','none','#e6b03a',8)+f'<circle cx="300" cy="722" r="17" fill="url(#metal)" stroke="{INK}" stroke-width="5"/><circle cx="300" cy="722" r="8" fill="#1f4f9c"/>'
    o+=P('M196 520C224 494 262 480 300 480Q338 480 404 520Q392 556 356 560Q300 578 244 560Q208 556 196 520Z','#f7f1e3')+''.join(f'<path d="M{x} {y-8}q7 11 2 19q-2 -4 -4 0q-4 -7 2 -19Z" fill="{INK}"/>' for x,y in((228,524),(262,512),(300,508),(338,512),(372,524),(246,546),(282,540),(320,540),(354,546)))
    # long black braids
    back=P('M-62 -40C-100 0 -98 90 -96 150L-62 156C-60 90 -50 30 -48 -30Z','#1b1614')+P('M62 -40C100 0 98 90 96 150L62 156C60 90 50 30 48 -30Z','#120e0d')+''.join(P(f'M{sx*94} {y}Q{sx*76} {y+22} {sx*60} {y+6}','none','#5b4b45',4) for sx in(1,-1) for y in(20,48,76,104,130))+''.join(P(f'M{sx*98-2} 146h{-sx*36}v14h{sx*36}Z','url(#metal)',INK,3) for sx in(1,-1))
    hair=P('M-60 -16C-68 -92 -30 -108 0 -106C34 -108 68 -92 60 -16Q50 -52 0 -72Q-50 -52 -60 -16Z','#1b1614')+P('M-46 -52Q-32 -84 -4 -96M46 -52Q32 -84 6 -96','none','#5b4b45',3.6)
    veil=P('M-66 -46Q0 -76 66 -46L70 -72Q0 -102 -70 -72Z','url(#metal)')+''.join(P(f'M{x-8} {-76-(1-abs(x)/66)*14:.0f}q8 -26 16 0Z','url(#metal)',INK,3.6) for x in(-56,-28,0,28,56))+''.join(f'<circle cx="{x}" cy="{-60-(1-abs(x)/60)*14:.0f}" r="5.500" fill="{["#a72420","#1f4f9c"][i%2]}" stroke="{INK}" stroke-width="2.500"/>' for i,x in enumerate((-42,-14,14,42)))
    o+=head(300,376,1.18,'',None,True,'#15100e','#3d6b4c',hair+veil+P('M-16 51Q1 60 18 50','none','#7a2119',3),back)
    # left hand on the wall, right hand with the cloth
    o+=P('M130 600C96 640 84 700 96 742L150 750L196 640Z','#2f6b46')+P('M470 600C504 640 512 690 500 730L446 742L404 640Z','#27583a')
    o+=P('M430 690Q468 660 512 684Q534 720 520 760Q528 800 496 812Q470 790 444 806Q420 770 432 740Q414 716 430 690Z','#faf6ea')+P('M448 712Q470 740 458 790M484 700Q500 742 488 796','none','#a79c84',4)+fist(474,706,.84,-1)+fist(122,768,.88)
    return o+frame('#b02a22','#2c6a45')
D.L['guesclin']=['M22 20H80V176L90 187H16L34 174V36Z','M76 20C124 12 154 30 152 62C151 82 136 94 116 98C148 102 168 118 166 144C163 176 126 192 74 187V173C104 176 122 164 122 142C122 118 104 106 76 108V94C98 95 110 84 110 64C110 42 98 34 76 38Z']
D.L['prince']=['M22 20H80V176L90 187H16L34 174V36Z','M76 20C134 8 172 32 169 74C166 114 124 130 76 122V106C106 110 124 98 124 72C124 44 104 34 76 38Z']
D.L['douglas']=['M22 20H78V187H16L32 174V36Z','M74 20C142 10 182 48 180 104C178 164 132 194 74 187V170C112 174 134 150 134 104C134 58 112 34 74 38Z']
D.L['agnes']=['M78 18H122L176 174L190 187H124L130 170L92 58L62 168L72 187H12L28 172Z','M58 118H146V136H58Z']
D.L['william']=['M8 20H62L56 36L78 134L98 58L92 20H136L132 36L148 132L170 44L158 20H196L186 34L152 187H128L110 94L84 187H60L22 34Z']
ALL=dict(guesclin=guesclin,william=william,prince=prince,douglas=douglas,agnes=agnes)
COL=dict(guesclin=('#1f4a97','#b02a22'),william=('#b02a22','#1f4a97'),prince=('#1f4a97','#8c1f1a'),douglas=('#2c6a45','#1c2a4d'),agnes=('#2c6a45','#b02a22'))
def main(keys):
    jobs=[(k,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 900" width="600" height="900">{DEFS}{ALL[k]()}</svg>',600,900) for k in keys]
    col=COL
    jobs+=[('init-'+k,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-25 -25 250 250" width="260" height="260">{DEFS}{initial(k,*col[k])}</svg>',260,260) for k in keys]
    out='/home/claude/repo/medieval-arena-app/units/'
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for k,s,w,h in jobs:
            pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2);pg.set_content(f'<body style="margin:0">{s}');pg.screenshot(path=k+'-raw.png');pg.close()
            im=cv2.imread(k+'-raw.png').astype(np.float32);hh,ww=im.shape[:2];rg=np.random.default_rng(len(k)*7+ord(k[-1]))
            n=lambda sig:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sig))
            gx,gy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32));amp=2.2 if h>300 else 1.2
            im=cv2.remap(im,gx+n(14)*amp+n(4)*.7,gy+n(14)*amp+n(4)*.7,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
            br=cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=11);br/=br.std();im*=(1+.05*n(26)+.05*br+.035*n(1.2))[...,None]
            wear=np.clip((n(2.2)+.8*n(40)-3.1)*1.2,0,1)[...,None];im=im*(1-wear*.6)+np.array([150,190,215],np.float32)*wear*.6
            dark=np.clip((n(1.1)-3.3),0,1)[...,None];im*=1-dark*.5
            im=np.clip(im,0,255);im=im*np.array([.94,.985,1.0],np.float32)+np.array([4,5,6],np.float32)
            im=cv2.resize(np.clip(im,0,255).astype(np.uint8),(w,h) if h>300 else (200,200),interpolation=cv2.INTER_AREA)
            cv2.imwrite(k+'.png',im);cv2.imwrite(out+('hero-'+k if h>300 else k)+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,84])
    row=np.hstack([cv2.imread(k+'.png') for k in keys]);r2=np.hstack([np.pad(cv2.imread('init-'+k+'.png'),((0,0),(200,200),(0,0))) for k in keys]);cv2.imwrite('sheet.png',np.vstack([row,r2]))
if __name__=='__main__':main(sys.argv[1:] or list(ALL))

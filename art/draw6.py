# The Aztec heroes: Cuitlahuac, Cuauhtemoc and Moctezuma II. Same hand as draw.py
import draw as D, draw4 as F, math, sys
from draw import P,INK,folds,head,fist,clip,frame,ground
TAN='<radialGradient id="tan" cx=".4" cy=".4" r=".75"><stop offset="0" stop-color="#d79a68"/><stop offset=".65" stop-color="#b9764a"/><stop offset="1" stop-color="#7d4526"/></radialGradient><pattern id="quilt" width="34" height="34" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="34" height="34" fill="#efe4c8"/><path d="M0 0H34M0 0V34" stroke="#a08a5e" stroke-width="4"/><circle cx="17" cy="17" r="3.500" fill="#b98a3c"/></pattern><pattern id="spot" width="46" height="42" patternUnits="userSpaceOnUse"><rect width="46" height="42" fill="#e3a742"/><path d="M8 10q6 -7 12 0M10 18q5 5 10 -2M30 30q6 -7 12 0M32 38q5 5 10 -2" stroke="#3a2012" stroke-width="5" fill="none" stroke-linecap="round"/></pattern>'
G,R,T,Y='#2f8f5b','#b52a22','#2a9a9c','#e6b03a'
def face(x,y,s,cover,back='',young=False,iris='#3b2415'):
    h=head(x,y,s,'',None,young,'#17100c',iris,cover,back)
    return h.replace('url(#skin)','url(#tan)').replace('#a96b45','#6d3a1e').replace('#c4483a','#a8402f').replace('#fff6e4','#f0c79c')
def plume(x,y,a,l,w,c,tip=None,sw=4): # one feather standing on (x,y), leaning a degrees
    o=P(f'M{-w*.35} 0C{-w} {-l*.45} {-w*.9} {-l*.86} 0 {-l}C{w*.9} {-l*.86} {w} {-l*.45} {w*.35} 0Z',c,INK,sw)
    if tip: o+=P(f'M{-w*.78} {-l*.76}C{-w*.6} {-l*.92} {-w*.3} {-l*.97} 0 {-l}C{w*.3} {-l*.97} {w*.6} {-l*.92} {w*.78} {-l*.76}Q0 {-l*.7} {-w*.78} {-l*.76}Z',tip,INK,sw*.7)
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})">{o}{P(f"M0 {-l*.06:.1f}V{-l*.88:.1f}","none","#f6ecd2",2.4)}</g>'
def fan(x,y,r,l,w,cs,a0,a1,n,tip=None):
    k=[a0+(a1-a0)*i/(n-1) for i in range(n)]; order=sorted(range(n),key=lambda i:-abs(k[i]))
    return ''.join(plume(x+math.sin(math.radians(k[i]))*r,y-math.cos(math.radians(k[i]))*r,k[i],l*(1-.0011*abs(k[i])),w,cs[i%len(cs)],tip) for i in order)
def aframe(a,b): # a stepped fret in each corner instead of the lily
    o=frame(a,b)
    for x in(3,539):
        for y in(3,839):
            q=f'<rect x="{x}" y="{y}" width="58" height="58" fill="url(#metal)" stroke="{INK}" stroke-width="4"/>'+P(f'M{x+12} {y+46}V{y+34}H{x+22}V{y+22}H{x+36}V{y+34}H{x+46}V{y+46}Z',b,INK,3)+f'<circle cx="{x+29}" cy="{y+13}" r="5" fill="{a}" stroke="{INK}" stroke-width="2.500"/>'
            o+=q
    return o
def temple(x,y,s,c='#c9a873',d='#8b6b3d',night=False):
    o=''
    for i in range(4): w=110-i*22; o+=P(f'M{-w} {-i*36}L{-w+9} {-i*36-36}H{w-9}L{w} {-i*36}Z',c,INK,4)+P(f'M{-w+14} {-i*36-10}H{-30}M30 {-i*36-10}H{w-14}','none',d,4)
    o+=P('M-26 0L-20 -144H20L26 0Z','#e6cfa0' if not night else '#8f86a0',INK,4)+''.join(P(f'M{-25+j*.5} {-10-j*12}H{25-j*.5}','none',d,3) for j in range(11))
    for sx,k in((-1,R),(1,T)): o+=P(f'M{sx*8} -144V-186H{sx*36}V-144Z',c,INK,4)+P(f'M{sx*4} -184H{sx*42}L{sx*34} -214H{sx*12}Z',k,INK,4)+P(f'M{sx*16} -146V-168H{sx*28}V-146Z',INK,INK,2)
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'
def arms(): return P('M204 534C140 546 92 620 88 700L94 768L164 768L172 706L216 640Z','url(#tan)')+P('M396 534C460 546 508 620 512 700L506 768L436 768L428 706L384 640Z','url(#tan)')+P('M124 640Q112 670 110 706M476 640Q488 670 490 706','none','#e2aa7a',5)
def bands(y=720): # gold and turquoise at both wrists, just behind the hands
    return ''.join(P(f'M{x} {y-60}Q{x+38} {y-46} {x+78} {y-60}L{x+80} {y-36}Q{x+40} {y-22} {x+2} {y-36}Z','url(#metal)')+''.join(f'<circle cx="{x+20+i*20}" cy="{y-42+(i==1)*4}" r="5.500" fill="{T}" stroke="{INK}" stroke-width="2.500"/>' for i in range(3)) for x in(90,432))
def beads(y,r,n,cs,s=9,spread=62):
    o=''
    for i in range(n): a=math.radians(-spread+2*spread*i/(n-1)); o+=f'<circle cx="{300+math.sin(a)*r:.1f}" cy="{y+math.cos(a)*r*.62:.1f}" r="{s}" fill="{cs[i%len(cs)]}" stroke="{INK}" stroke-width="3"/>'
    return o
CHEST='M208 524Q300 566 392 524C426 600 436 720 440 850H160C164 720 174 600 208 524Z'
EARS=''.join(f'<circle cx="{sx*61}" cy="26" r="15" fill="url(#metal)" stroke="{INK}" stroke-width="4"/><circle cx="{sx*61}" cy="26" r="6.500" fill="{T}" stroke="{INK}" stroke-width="2.500"/>' for sx in(-1,1))
LONG=P('M-60 -46C-92 -10 -92 60 -84 116L-44 122Q-54 40 -50 -30Z','#17110f')+P('M60 -46C92 -10 92 60 84 116L44 122Q54 40 50 -30Z','#100b0a')+P('M-76 0Q-80 60 -68 108M76 0Q80 60 68 108','none','#5b4a44',3.6)
FRINGE=P('M-58 -18C-66 -92 -30 -102 0 -102C30 -102 66 -92 58 -18Q48 -40 44 -50Q0 -60 -44 -50Q-48 -40 -58 -18Z','#17110f')
def cuitlahuac(): # the Night of Sorrows: he lifts a torch over the lake, and what hid in the dark is seen
    o=TAN+'<rect x="50" y="50" width="500" height="800" fill="#1c2a55"/><g opacity=".28"><rect x="50" y="50" width="500" height="800" fill="url(#diaper)"/></g>'
    for x,y in((214,96),(286,130),(352,90),(500,110),(424,142),(250,190),(510,250),(392,214)): o+=P(f'M{x} {y-9}L{x+3} {y-3}L{x+9} {y}L{x+3} {y+3}L{x} {y+9}L{x-3} {y+3}L{x-9} {y}L{x-3} {y-3}Z','#f6e3a0',INK,2)
    o+='<radialGradient id="glow"><stop offset="0" stop-color="#ffd873" stop-opacity=".95"/><stop offset=".45" stop-color="#f09a35" stop-opacity=".5"/><stop offset="1" stop-color="#f09a35" stop-opacity="0"/></radialGradient>'
    o+=temple(470,560,.92,'#6f6788','#453d5c',True)+P('M50 560H550V850H50Z','#234f7a',INK,5)+''.join(P(f'M{x} {y}q10 -9 20 0t20 0','none','#6fa6c9',4) for x,y in((70,590),(500,600),(66,640),(510,650),(70,800),(500,800)))
    o+='<circle cx="132" cy="210" r="200" fill="url(#glow)"/>'
    o+=arms()+P(CHEST,'url(#quilt)')+clip('cc',CHEST)+f'<g clip-path="url(#cc)">{F.shade(.3)}</g>'+P(CHEST)
    # belt and a feathered collar
    o+=P('M164 764Q300 806 436 764L438 800Q300 842 162 800Z',R)+P('M168 776Q300 816 432 776','none',Y,5)+''.join(P(f'M{x} {793+(1-abs(x-300)/130)*18:.0f}l10 9l-10 9l-10 -9Z',Y,INK,3) for x in(200,250,350,400))
    for i in range(15): a=-66+i*132/14; o+=plume(300+math.sin(math.radians(a))*112,508+math.cos(math.radians(a))*52,180-a,56,13,[R,Y,G][i%3])
    o+=P('M196 520Q300 640 404 520Q392 498 372 494Q300 560 228 494Q208 498 196 520Z','url(#metal)')+beads(478,122,9,[T,'#f3e6c4'],9,50)
    dia=P('M-62 -40Q0 -64 62 -40L56 -66Q34 -78 0 -122Q-34 -78 -56 -66Z','url(#metal)')+P('M-52 -52Q0 -72 52 -52M-26 -72Q0 -84 26 -72','none',T,8)+f'<circle cx="0" cy="-92" r="9" fill="{T}" stroke="{INK}" stroke-width="3"/>'
    back=fan(0,-40,26,150,17,[R,'#f3e6c4',G],-62,62,11,INK)+LONG
    paint=P('M-55 10Q-30 22 -14 17M55 10Q32 22 16 17','none',R,8,'opacity=".85"')
    o+=face(300,404,1.2,paint+FRINGE+dia+EARS,back)
    # torch in the raised hand, obsidian sword in the other
    o+=P('M132 838V286','none',INK,24)+P('M132 838V286','none','#8a5a2b',15)+P('M128 830V300','none','#c99a5c',3)+P('M106 292H158L150 336H114Z','#5b3a1c')+P('M108 306H156M112 322H152','none',Y,4)
    o+=P('M104 290C76 240 104 214 98 172C126 188 128 164 134 122C152 156 170 176 162 206C176 204 178 194 180 186C194 232 182 272 160 290Z','#e2541f')+P('M116 290C98 258 116 236 116 212C132 220 136 204 140 184C152 212 160 232 154 262Q152 280 146 290Z','#f7b733',INK,3)+P('M126 290C116 268 130 258 132 240C146 260 146 278 140 290Z','#fff3c0','none',0)
    o+=P('M474 838V660','none',INK,24)+P('M474 838V660','none','#8a5a2b',15)
    for y in range(360,640,40): o+=P(f'M448 {y}L424 {y+6}L426 {y+32}L448 {y+36}ZM500 {y}L524 {y+6}L522 {y+32}L500 {y+36}Z','#1a1c24',INK,3)+P(f'M430 {y+10}L442 {y+6}M518 {y+10}L506 {y+6}','none','#9fb0c8',3)
    o+=P('M446 350Q474 330 502 350V640Q490 668 474 668Q458 668 446 640Z','#b07a40')+P('M474 372V640M460 380V620M488 380V620','none','#7a4c22',3.4)+P('M456 400L474 382L492 400L474 418ZM456 600L474 582L492 600L474 618Z',R,INK,3)
    o+=bands(740)+fist(130,726,1,1,'url(#tan)')+fist(474,726,1,-1,'url(#tan)')
    return o+aframe('#1f6b43','#b02a22')
def cuauhtemoc(): # "Descending eagle": an eagle warrior's helmet, darts in one hand and the atlatl in the other, before the temple he defended
    o=TAN+ground()+temple(118,560,.78)+temple(486,560,.78)+P('M50 556H550V850H50Z','#6f9a55',INK,5)
    o+=arms()+P(CHEST,'url(#tan)')+clip('uc',CHEST)+f'<g clip-path="url(#uc)">{F.shade(.22)}</g>'+P('M300 600V716M232 640Q262 664 296 646M304 646Q338 664 368 640M264 720H336M268 752H332','none','#7d4526',4.5)+P(CHEST)
    o+=P('M162 776Q300 818 438 776L440 850H160Z',G)+P('M164 788Q300 830 436 788','none',Y,8)+P('M262 806H338V850H262Z','#f3e6c4')+P('M280 850V826H300V840H320V826','none',R,6)
    for i in range(13): a=-64+i*128/12; o+=plume(300+math.sin(math.radians(a))*116,506+math.cos(math.radians(a))*56,180-a,60,14,[G,'#f3e6c4',R][i%3])
    o+=P('M192 520Q300 646 408 520Q394 498 374 494Q300 562 226 494Q206 498 192 520Z',T)+P('M212 520Q300 616 388 520','none',Y,7)
    o+=f'<circle cx="300" cy="606" r="30" fill="url(#metal)" stroke="{INK}" stroke-width="5"/><circle cx="300" cy="606" r="16" fill="{R}" stroke="{INK}" stroke-width="3"/>'+P('M300 578V590M300 622V634M272 606H284M316 606H328','none',INK,4)
    # helmet: brown and white feathers around the face, the beak over the brow, and its lower half under the chin
    hood=''.join(plume(math.sin(math.radians(a))*58,math.cos(math.radians(a))*-58+6,a,70 if abs(a)<120 else 62,20,'#7a4c2a' if i%2 else '#5f3a20','#efe4c8') for i,a in sorted(enumerate(range(-150,151,20)),key=lambda q:-abs(q[1])))
    skull=P('M-72 40C-84 -40 -78 -124 0 -138C78 -124 84 -40 72 40C64 48 56 44 54 34C62 -2 58 -26 48 -36Q0 -52 -48 -36C-58 -26 -62 -2 -54 34C-56 44 -64 48 -72 40Z','#f3ead2')
    skull+=''.join(P(f'M{x} {y}q7 9 14 0','none','#a08a5e',3.6) for x,y in((-62,-70),(-46,-92),(-66,-44),(50,-70),(34,-92),(54,-44),(-70,-14),(57,-14),(-28,-110),(16,-110)))
    skull+=P('M-26 -104Q0 -118 26 -104C32 -76 22 -50 2 -20Q-4 -14 -6 -24C-24 -54 -34 -76 -26 -104Z','url(#metal)')+P('M-14 -92L-10 -82M14 -92L10 -82','none',INK,5)+P('M0 -104Q6 -64 0 -34','none','#fff0b0',3.4)
    skull+=''.join(f'<g transform="translate({sx*44} -74) scale({sx} 1)">'+P('M-16 4Q0 -14 18 -6Q12 12 -4 12Q-14 12 -16 4Z','#f2c348',INK,3.6)+f'<circle cx="0" cy="1" r="5.500" fill="{INK}"/>'+P('M-20 -4Q0 -22 24 -12','none',INK,6)+'</g>' for sx in(-1,1))
    paint=P('M-54 14H-20M22 14H54','none','#1a1412',9,'opacity=".8"')
    o+=face(300,404,1.2,paint+skull,hood,True)
    # three darts and the atlatl
    for i,(dx,a) in enumerate(((-10,-2.4),(24,5.5),(6,1.6))):
        o+=f'<g transform="translate({126+dx*.4} 740) rotate({a})">'+P('M0 100V-560','none',INK,14)+P('M0 100V-560','none','#d3a866',7)+P('M0 -628L15 -580L0 -552L-15 -580Z','#1a1c24',INK,4)+P('M-3 -612L-8 -582','none','#9fb0c8',3)+P('M-7 -552H7M-7 -540H7','none',R,5)+'</g>'
    o+='<g transform="translate(474 740) rotate(4)">'+P('M-13 90L-11 -300Q0 -326 11 -300L13 90Z','#8a5a2b')+P('M0 -290V60','none','#4e2f14',6)+P('M-11 -300Q0 -290 11 -300L8 -270H-8Z','#f3e6c4',INK,3.6)+''.join(P(f'M-13 {y}H13V{y+18}H-13Z',c,INK,3) for y,c in((-230,T),(-206,R),(-120,T),(-96,Y)))+plume(-14,-160,-70,46,11,G)+plume(14,-160,70,46,11,R)+'</g>'
    o+=bands(760)+fist(126,746,1,1,'url(#tan)')+fist(474,746,1,-1,'url(#tan)')
    return o+aframe('#8c1f3a','#1f6b43')
def moctezuma(): # the great feather headdress, a turquoise mantle and the ruler's staff
    o=TAN+'<rect x="50" y="50" width="500" height="800" fill="url(#gold)"/><rect x="50" y="50" width="500" height="800" fill="url(#diaper)"/>'
    hx,hy=300,372
    o+=fan(hx,hy,70,212,15,['#2f8f5b','#1f7a4c'],-98,98,25,'#175c3a')
    o+=fan(hx,hy,64,104,14,[R],-96,96,21,'#f3e6c4')
    def ring(r0,r1,c,sw=5,a=97): p=lambda r,t:(hx+math.sin(math.radians(t))*r,hy-math.cos(math.radians(t))*r); q=[p(r1,-a),p(r1,a),p(r0,a),p(r0,-a)]; return P(f'M{q[0][0]:.0f} {q[0][1]:.0f}A{r1} {r1} 0 1 1 {q[1][0]:.0f} {q[1][1]:.0f}L{q[2][0]:.0f} {q[2][1]:.0f}A{r0} {r0} 0 1 0 {q[3][0]:.0f} {q[3][1]:.0f}Z',c,INK,sw)
    o+=ring(112,134,T)+ring(92,114,'url(#metal)')+''.join(f'<circle cx="{hx+math.sin(math.radians(a))*123:.1f}" cy="{hy-math.cos(math.radians(a))*123:.1f}" r="6.500" fill="url(#metal)" stroke="{INK}" stroke-width="2.500"/>' for a in range(-90,91,15))
    cloak='M206 516C130 540 84 620 74 850H526C516 620 470 540 394 516Q300 570 206 516Z'
    o+=P(cloak,'#1f7f8a')+clip('mc',cloak)+'<g clip-path="url(#mc)">'
    for r in range(8):
        for c in range(9): x,y=78+c*56+(r%2)*28,570+r*42; o+=P(f'M{x} {y-13}L{x+13} {y}L{x} {y+13}L{x-13} {y}Z','#f3e6c4',INK,3)+f'<circle cx="{x}" cy="{y}" r="4.500" fill="{R}"/>'
    o+='<path d="M420 520C490 620 510 740 520 860H410C440 720 430 620 392 540Z" fill="#06282d" opacity=".45"/>'+folds(['M150 640Q124 740 128 850','M450 640Q476 740 472 850'],'#0c4149','#7fcbd0')+'</g>'+P(cloak)
    f='M236 530Q300 566 364 530L386 850H214Z'
    o+=P(f,'url(#tan)')+clip('mf',f)+f'<g clip-path="url(#mf)">{F.shade(.2)}'+P('M300 640V720M250 668Q274 684 296 672M304 672Q326 684 350 668','none','#7d4526',4.5)+'</g>'+P(f)
    o+=P('M206 768Q300 800 394 768L398 850H202Z','#f3e6c4')+P('M208 780Q300 812 392 780','none',R,9)+P('M232 838V818H252V832H272V818H292V832H312V818H332V832H352V818H372V838','none',R,6)
    # border of the mantle, knotted on the shoulder
    o+=P('M212 520Q222 690 210 850M388 520Q378 690 390 850','none',INK,20)+P('M212 520Q222 690 210 850M388 520Q378 690 390 850','none',R,12)+''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{Y}"/>' for y in range(560,840,28) for x in(216,384))
    for i in range(13): a=-60+i*10; o+=P(f'M{300+math.sin(math.radians(a))*110:.1f} {500+math.cos(math.radians(a))*84:.1f}l0 30','none',INK,17)+P(f'M{300+math.sin(math.radians(a))*110:.1f} {500+math.cos(math.radians(a))*84:.1f}l0 30','none',Y,9)
    o+=P('M190 522Q300 656 410 522Q394 496 374 492Q300 560 226 492Q206 496 190 522Z','url(#metal)')+beads(474,134,11,[T,R],9,52)+beads(462,112,9,['#f3e6c4',T],7,46)
    dia=P('M-62 -36Q0 -62 62 -36L58 -62Q34 -74 0 -120Q-34 -74 -58 -62Z',T)+P('M-54 -48Q0 -70 54 -48','none',Y,8)+P('M0 -108L12 -88L0 -72L-12 -88Z','url(#metal)',INK,3.4)+''.join(P(f'M{x} {-66+abs(x)*.16:.0f}v-12','none','#0c4149',4) for x in(-36,-18,18,36))
    beard=P('M-20 72Q0 64 22 72Q18 98 2 104Q-14 98 -20 72Z','#17110f',INK,3)+P('M-24 45Q-10 38 0 43Q12 38 26 45','none','#17110f',4.5)+f'<circle cx="1" cy="70" r="5.500" fill="url(#metal)" stroke="{INK}" stroke-width="2.500"/>'
    o+=face(300,404,1.2,beard+FRINGE+dia+EARS,LONG)
    # staff with a feathered gold disk, and a hand holding the mantle's edge
    o+=P('M100 640C82 690 82 730 92 760L160 766L176 690Z','#1f7f8a')+P('M500 640C518 690 518 730 508 760L440 766L424 690Z','#1a6b75')
    o+=P('M128 838V520','none',INK,22)+P('M128 838V520','none','#8a5a2b',13)+P('M124 830V530','none','#c99a5c',3)+''.join(plume(128+math.sin(math.radians(a))*30,486-math.cos(math.radians(a))*30,a,40,12,[R,G,'#f3e6c4'][i%3]) for i,a in enumerate(range(-120,121,30)))+f'<circle cx="128" cy="486" r="36" fill="url(#metal)" stroke="{INK}" stroke-width="5"/><circle cx="128" cy="486" r="21" fill="{T}" stroke="{INK}" stroke-width="4"/><circle cx="128" cy="486" r="8" fill="{R}" stroke="{INK}" stroke-width="3"/>'+P('M112 528H144M112 540H144','none',Y,6)
    o+=fan(470,700,14,96,15,['#f3e6c4',R],-52,52,7,G)+P('M470 838V676','none',INK,20)+P('M470 838V676','none','#8a5a2b',11)+f'<circle cx="470" cy="682" r="17" fill="url(#metal)" stroke="{INK}" stroke-width="4"/><circle cx="470" cy="682" r="7" fill="{T}" stroke="{INK}" stroke-width="2.500"/>'
    o+=bands(770)+fist(128,756,1,1,'url(#tan)')+fist(470,756,1,-1,'url(#tan)')
    return o+aframe('#b02a22','#1f6b43')
D.L['cuitlahuac']=D.L['cuauhtemoc']=D.L['charles']
D.L['moctezuma']=['M10 20H64L102 122L140 20H190L174 36V174L190 187H122L136 172V84L108 158H92L54 70V172L70 187H8L28 172V36Z']
F.ALL=dict(cuitlahuac=cuitlahuac,cuauhtemoc=cuauhtemoc,moctezuma=moctezuma)
F.COL=dict(cuitlahuac=('#1f6b43','#8c1f3a'),cuauhtemoc=('#8c1f3a','#1f6b43'),moctezuma=('#1f7f8a','#b02a22'))
if __name__=='__main__': F.main(sys.argv[1:] or list(F.ALL))

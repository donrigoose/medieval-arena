# The paintings of Joan's campaign, in the same hand as the hero cards: pictures.py [name ...]
import sys,os,math,random,numpy as np,cv2
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE+'/..')
from draw import P,INK,DEFS,head,crown,sym
from playwright.sync_api import sync_playwright
OUT=HERE+'/../../medieval-arena-app/campaign/';R,B,G,Y='#b02a22','#1f4a97','#2c6a45','#e6b03a';W,H=900,700
at=lambda x,y,s,b,f=1:f'<g transform="translate({x} {y}) scale({s*f} {s})">{b}</g>'
def bob(c,d): # Joan's short hair: what hangs behind the head, and the fringe in front
    return P('M-60 -30C-68 20 -64 52 -50 70C-30 78 30 78 50 70C64 52 68 20 60 -30C56 -100 -56 -100 -60 -30Z',c),P('M-58 -6C-58 -40 -48 -58 -30 -50C-10 -42 20 -42 34 -50C50 -58 58 -40 58 -6C66 -50 58 -98 0 -100C-58 -98 -66 -50 -58 -6Z',c)+P('M-40 -62Q-34 -82 -16 -92M0 -58V-92M38 -62Q32 -82 16 -92','none',d,4)
def joan(x,y,s): b,c=bob('#4b2c1a','#7a4d2c');return head(x,y,s,'#4b2c1a',None,True,'#3a2213','#38506b',c,b)
def man(x,y,s,beard=None,hat=None,hair='#5a3a1c'):
    back=P('M-58 -30C-64 14 -60 34 -48 48C-20 56 20 56 48 48C60 34 64 14 58 -30C54 -94 -54 -94 -58 -30Z',hair);cap=hat or P('M-58 -8C-56 -40 -44 -52 0 -52C44 -52 56 -40 58 -8C66 -56 52 -96 0 -96C-52 -96 -66 -56 -58 -8Z',hair)
    return head(x,y,s,hair,beard,False,'#4a2f1c','#3d5b4c',cap,back)
hood=lambda c:P('M-64 30C-74 -56 -46 -100 0 -102C46 -100 74 -56 64 30C58 -30 40 -54 0 -56C-40 -54 -58 -30 -64 30Z',c)+P('M-62 26C-50 76 50 76 62 26C60 90 40 110 0 110C-40 110 -60 90 -62 26Z',c)
chap=lambda c,d:P('M-76 -44C-60 -70 60 -70 76 -44C70 -26 -70 -26 -76 -44Z',c)+P('M-50 -58C-52 -108 52 -108 50 -58Z',c)+P('M-60 -46Q0 -62 60 -46','none',d,5)
def horse(c,d,cloth=None,step=0): # faces right; the ground is at 200
    leg=lambda p:P(p,'none',INK,25)+P(p,'none',c,16);hoof=lambda x,y:P(f'M{x-11} {y+7}L{x-7} {y-6}H{x+8}L{x+12} {y+7}Z','#2b1c12',INK,4)
    o=P('M24 82C-4 84 -18 120 -10 164C2 150 10 140 12 124C18 140 22 120 30 104Z',d)
    o+=leg('M62 118C66 146 50 160 58 194' if step else 'M58 118C48 146 60 160 50 194')+hoof(58 if step else 50,196)+leg('M172 120C196 130 208 142 204 166' if not step else 'M170 120C172 146 166 166 170 194')+hoof(206 if not step else 170,170 if not step else 196)
    o+=P('M20 92C18 62 54 50 108 58C142 62 160 54 172 28C178 10 190 -6 196 -24L206 -12C226 -6 244 18 258 36C264 48 256 58 244 54C232 50 224 46 216 50C214 78 206 98 194 112C190 130 180 136 166 134L62 134C36 136 20 118 20 92Z',c)
    o+=leg('M40 116C26 140 36 158 24 192')+hoof(24,195)+leg('M156 124C160 148 148 168 152 196')+hoof(152,198)
    o+=P('M196 -20C172 -8 158 24 138 50C156 52 172 44 182 28C188 16 196 4 204 -6Z',d)+f'<circle cx="224" cy="16" r="4.500" fill="{INK}"/>'+P('M248 46Q254 46 256 42','none',INK,4)+P('M208 -8L230 44M214 10L244 24M230 44L250 34','none','#6b1712',5)+P('M230 40Q190 74 150 62','none','#6b1712',5)
    if cloth:o+=P('M66 56C84 46 130 48 146 60L150 100C120 110 88 108 66 100Z',cloth)+P('M68 92C90 100 124 102 148 92','none','#efbf3e',5)
    return o
def rider(tunic,dark,face,cloak=None,spear=False,flag=None):
    o=''
    if spear:o+=P('M150 76L128 -150','none',INK,13)+P('M150 76L128 -150','none','#9a6a38',6)+P('M128 -190L118 -148H138Z','url(#steel)',INK,5)
    if cloak:o+=P('M98 -62C60 -30 44 20 34 70C60 84 90 74 106 56Z',cloak)+P('M88 -30C70 0 60 30 56 64','none','#00000055',6)
    o+=P('M84 52C82 4 86 -40 104 -62H134C150 -40 152 8 146 56C128 70 100 68 84 52Z',tunic)+P('M104 -20C100 10 100 30 102 56M128 -16C132 10 132 30 130 58','none',dark,5)
    o+=P('M104 46C112 74 120 92 124 116L148 122L146 104C140 84 136 64 134 46Z',dark)+P('M122 112L120 132H152L146 116Z','#3a2414')
    o+=P('M130 -44C156 -30 170 4 176 34L160 42C148 16 138 2 122 -8Z',tunic)+f'<circle cx="170" cy="42" r="10" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'
    return o+face
def star(x,y,r):return P('M'+'L'.join(f'{x+math.cos(i*math.pi/5-math.pi/2)*(r if i%2==0 else r*.42):.1f} {y+math.sin(i*math.pi/5-math.pi/2)*(r if i%2==0 else r*.42):.1f}' for i in range(10))+'Z','#f3cf62',INK,2.5)
def frame(a,b,w=W,h=H): # the painted border of the cards, for a picture of any size
    d='';nx=(w-100)//46;ny=(h-100)//50
    for i in range(nx+1):
        x=60+i*(w-120)/nx
        for y in(24,h-24):d+=f'<circle cx="{x:.0f}" cy="{y}" r="4" fill="#f6ecd2"/>'+(f'<path d="M{x+12:.0f} {y+7}q11 -18 22 0" stroke="#f6ecd2" stroke-width="2.600" fill="none"/>' if i<nx else '')
    for i in range(ny+1):
        y=60+i*(h-120)/ny
        for x in(24,w-24):d+=f'<circle cx="{x}" cy="{y:.0f}" r="4" fill="#f6ecd2"/>'+(f'<path d="M{x-7} {y+13:.0f}q18 11 0 24" stroke="#f6ecd2" stroke-width="2.600" fill="none"/>' if i<ny else '')
    cor=''.join(f'<rect x="{x}" y="{y}" width="58" height="58" fill="url(#metal)" stroke="{INK}" stroke-width="4"/>'+sym('lily',x+29,y+29,.75,b,INK,2) for x in(3,w-61) for y in(3,h-61))
    return f'<path fill-rule="evenodd" d="M0 0H{w}V{h}H0ZM62 62V{h-62}H{w-62}V62Z" fill="{b}"/><path fill-rule="evenodd" d="M4 4H{w-4}V{h-4}H4ZM44 44V{h-44}H{w-44}V44Z" fill="{a}"/>{d}<rect x="4" y="4" width="{w-8}" height="{h-8}" fill="none" stroke="{INK}" stroke-width="7"/><rect x="44" y="44" width="{w-88}" height="{h-88}" fill="none" stroke="#efbf3e" stroke-width="5"/><rect x="62" y="62" width="{w-124}" height="{h-124}" fill="none" stroke="{INK}" stroke-width="6"/>{cor}'
def ride(): # out of Vaucouleurs by night
    random.seed(4);o='<rect x="50" y="50" width="800" height="600" fill="#17285c"/><rect x="50" y="50" width="800" height="600" fill="url(#diaper)" opacity=".28"/>'
    for x,y,r in((300,110,11),(386,176,8),(470,100,9),(560,190,8),(640,110,11),(520,140,6),(250,196,7),(800,250,8),(430,240,6),(340,250,7)):o+=star(x,y,r)
    o+=P('M742 92C700 106 690 166 726 194C760 218 806 200 814 164C790 184 756 176 746 148C738 126 742 108 742 92Z','#f6e7b0')
    o+=P('M50 400C160 330 300 350 420 386C560 330 700 330 850 384V660H50Z','#20422f')+P('M50 450C220 400 380 420 520 440C640 410 760 420 850 440V660H50Z','#2c5a3c')
    for x,y,s in((640,352,1),(690,344,1.2),(744,350,1),(800,360,1.15),(560,372,.8)):o+=at(x,y,s,P('M0 0V26','none',INK,12)+P('M0 0V26','none','#5a3a1c',6)+P('M-28 4C-40 -18 -22 -38 -8 -36C0 -56 30 -48 28 -28C46 -20 36 8 18 6Z','#1f5136'))
    # the town they leave
    t=P('M70 430V250H96V268H116V250H140V268H160V250H184V430Z','#c9bfa6')+P('M112 430V372Q127 346 142 372V430Z','#17110f',INK,5)+P('M64 250L127 178L190 250Z',R)+P('M184 430V320H300V430Z','#b9ae94')+P('M184 320H202V304H220V320H240V304H258V320H278V304H300V330H184Z','#c9bfa6')+''.join(P(f'M{x} {y}h16','none','#8d836b',4) for x,y in((90,300),(150,330),(84,350),(210,360),(256,390),(226,410)))+''.join(f'<rect x="{x}" y="{y}" width="13" height="20" fill="#f3cf62" stroke="{INK}" stroke-width="4"/>' for x,y in((92,312),(150,290)))
    o+=t
    # the river they cross
    o+=P('M50 560C200 536 380 548 520 560C660 572 760 560 850 548V660H50Z','#2f6b8f')+''.join(P(f'M{x} {y}q14 -12 28 0t28 0','none','#a9d3e0',4) for x,y in((80,612),(190,590),(300,620),(420,598),(540,624),(650,600),(760,616),(250,640),(480,640),(700,640)))
    o+=at(150,396,.80,horse('#8a5a30','#3a2414',B)+rider('#3f6b4a','#24442e',man(118,-104,.50,('#6b4526','#4a2e18',92),chap('#8b94a0','#5b6570')),None,True))
    o+=at(610,392,.80,horse('#c9bda4','#7d7260',R,1)+rider('#7a3b2a','#4d2218',man(118,-104,.50,None,hood('#6d5a3a')),'#5a4630',True))
    o+=f'<circle cx="452" cy="268" r="62" fill="url(#gold)" stroke="{INK}" stroke-width="5"/><circle cx="452" cy="268" r="50" fill="none" stroke="{R}" stroke-width="5"/>'
    o+=at(330,384,1.02,horse('#3c3430','#17110f',B,1)+rider('#2b2b33','#16161c',joan(119,-112,.56),'#4a4f5e'))
    return o+frame(B,R)
def court(): # she finds the king, hidden in the crowd
    o='<rect x="50" y="50" width="800" height="600" fill="url(#gold)"/><rect x="50" y="50" width="800" height="600" fill="url(#diaper)"/>'
    for x in(50,317,584):o+=P(f'M{x} 400V230Q{x+20} 110 {x+133} 84Q{x+246} 110 {x+267} 230V400','none',INK,24)+P(f'M{x} 400V230Q{x+20} 110 {x+133} 84Q{x+246} 110 {x+267} 230V400','none','#d9ccab',14)
    for x in(317,584):o+=P(f'M{x-15} 470V228H{x+15}V470Z','#d9ccab')+P(f'M{x-22} 232H{x+22}V214H{x-22}Z','#c5b68f')
    o+=P('M50 470H850V660H50Z','#7c8f6a')+''.join(P(f'M{x} 470L{x+(x-450)*.5:.0f} 660','none','#566a4a',4) for x in range(70,850,78))+''.join(P(f'M50 {y}H850','none','#566a4a',4) for y in(510,566))
    body=lambda x,y,c,d,w=70,h=230:P(f'M{x-w} {y+h}C{x-w} {y+80} {x-w*.8:.0f} {y+20} {x-26} {y}H{x+26}C{x+w*.8:.0f} {y+20} {x+w} {y+80} {x+w} {y+h}Z',c)+P(f'M{x-24} {y+70}V{y+h-6}M{x+26} {y+70}V{y+h-6}','none',d,6)
    # the pretender on the throne
    o+=P('M80 470V230Q150 180 220 230V470Z',R)+P('M80 250Q150 200 220 250','none','#efbf3e',7)+sym('lily',150,232,.8,'#efbf3e')
    o+=body(150,372,B,'#12306a',72,160)+''.join(sym('lily',x,y,.42,'#efbf3e') for x,y in((112,440),(150,420),(188,440),(130,486),(172,486)))+P('M104 378Q150 420 196 378L190 360Q150 392 110 360Z','#fffaf0')+man(150,300,.62,('#7a4a24','#4d2c14',104),crown(-56,58))
    # courtiers, and the king among them in a plain gown
    o+=body(560,350,G,'#17402a',60,200)+man(560,284,.54,None,chap(R,'#7e1d17'))+body(800,352,'#6a3f78','#3f2149',60,210)+man(800,286,.54,('#8d8d8d','#5f5f5f',108),chap('#2b2b33','#55555f'),'#8d8d8d')
    o+=body(684,376,'#a78f63','#6d5a38',78,240)+P('M624 396Q684 432 744 396','none','#6d5a38',6)+man(684,302,.66,None,chap('#4d4536','#2c271d'),'#8a5a30')+P('M628 470C600 486 580 500 566 520L582 536C606 520 630 508 650 500Z','#a78f63')+f'<circle cx="570" cy="530" r="13" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'
    # Joan kneels
    o+=f'<circle cx="390" cy="356" r="72" fill="url(#gold)" stroke="{INK}" stroke-width="5"/><circle cx="390" cy="356" r="59" fill="none" stroke="{R}" stroke-width="5"/>'
    o+=P('M344 440C326 500 300 560 270 610H440L470 612C486 600 480 580 462 574L440 560C446 520 444 480 434 440Z','#2b2b33')+P('M360 480C350 530 336 570 320 604M410 480C414 520 412 548 404 590','none','#50505c',6)+P('M270 610C262 590 240 588 228 606V624H300Z','#5a3a1c')
    o+=P('M420 452C456 462 492 486 520 510L508 530C476 514 444 502 416 494Z','#2b2b33')+f'<circle cx="520" cy="524" r="12" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'+joan(390,362,.64)
    return o+frame(R,B)
def banner(x,y,s=1,f=1): # her own white banner, with gold lilies
    return at(x,y,s,P('M0 120L0 -170','none',INK,13)+P('M0 120L0 -170','none','#9a6a38',6)+P('M0 -206L-9 -168H9Z','url(#steel)',INK,5)+P('M4 -160C50 -176 90 -142 138 -158C170 -166 196 -150 222 -152C196 -130 180 -116 214 -98C176 -92 150 -78 116 -84C76 -92 44 -70 4 -80Z','#f7f1de')+P('M4 -160C50 -176 90 -142 138 -158C170 -166 196 -150 222 -152M214 -98C176 -92 150 -78 116 -84C76 -92 44 -70 4 -80','none','#e0a92f',5)+''.join(sym('lily',a,b,.34,'#d29a22') for a,b in((40,-120),(88,-118),(136,-122))),f)
def soldier(c,d,fx,hat='url(#steel)',spear=True): # seen from the side, climbing or charging to the right; 0,0 is his belt
    o=''
    if spear:o+=P('M-60 74L96 -96','none',INK,12)+P('M-60 74L96 -96','none','#9a6a38',6)+P('M118 -122L84 -100L100 -84Z','url(#steel)',INK,4)
    o+=P('M-26 10C-30 50 -56 70 -66 96L-44 104C-24 82 -4 60 2 20Z',d)+P('M4 10C22 36 30 60 26 92L50 94C56 58 44 26 30 6Z',d)+P('M-32 14C-38 -26 -30 -58 -14 -70H18C34 -56 38 -22 34 14C14 26 -14 26 -32 14Z',c)+P('M-10 -40V6M12 -40V6','none','#00000044',5)
    o+=man(6,-104,.46,fx,P('M-64 -18C-60 -84 60 -84 64 -18C40 -28 -40 -28 -64 -18Z',hat)+P('M-82 -14C-50 -32 50 -32 82 -14C60 0 -60 0 -82 -14Z',hat))+P('M16 -52C40 -46 50 -30 58 -18L44 -6C32 -16 22 -22 8 -26Z',c)+f'<circle cx="54" cy="-10" r="10" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>';return o
def assault(): # on the ladder at Les Tourelles, with the banner
    random.seed(7);o='<rect x="50" y="50" width="800" height="600" fill="url(#gold)"/><rect x="50" y="50" width="800" height="600" fill="url(#diaper)"/>'
    o+=P('M50 470C200 430 360 440 520 470C640 490 760 480 850 470V660H50Z','#3c6b45')+P('M50 540C220 506 420 520 560 548C680 566 780 556 850 548V660H50Z','#2c5a3c')
    # the two towers and their gate
    stone=lambda x,y,w,h,c:P(f'M{x} {y+h}V{y}H{x+w}V{y+h}Z',c)+''.join(P(f'M{x+12+(k*53)%(w-34)} {y+26+k*31}h18','none','#8d836b',4) for k in range(int((h-34)//31)))
    teeth=lambda x,y,w,n,c:P(f'M{x} {y+26}V{y-22}'+''.join(f'H{x+w*(2*i+1)/(2*n-1):.0f}V{y}H{x+w*(2*i+2)/(2*n-1):.0f}V{y-22}' for i in range(n-1))+f'H{x+w}V{y+26}Z',c)
    o+=stone(636,300,90,270,'#b9ae94')+P('M652 570V470Q681 430 710 470V570Z','#17110f')+P('M666 452V570M681 444V570M696 452V570M652 490H710M652 526H710','none','#7d8792',4)+teeth(632,296,98,4,'#c9bfa6')
    for x in(528,712):o+=stone(x,232,124,340,'#d3c8ac')+teeth(x-8,226,140,5,'#ddd3b8')+P(f'M{x+2} 204L{x+62} 96L{x+122} 204Z',B)+P(f'M{x+62} 96V70','none',INK,6)+P(f'M{x+62} 66L{x+102} 76L{x+62} 88Z','#f6ecd2',INK,4)+P(f'M{x+76} 69V85M{x+63} 77H{x+96}','none',R,5)+''.join(f'<rect x="{x+56}" y="{y}" width="12" height="36" rx="5" fill="#17110f" stroke="{INK}" stroke-width="3"/>' for y in(282,372))
    # defenders with bows
    for x in(590,774):o+=at(x,196,.62,man(0,-26,.56,('#6b4526','#4a2e18',92),P('M-64 -18C-60 -84 60 -84 64 -18C40 -28 -40 -28 -64 -18Z','url(#steel)')+P('M-82 -14C-50 -32 50 -32 82 -14C60 0 -60 0 -82 -14Z','url(#steel)'))+P('M-66 -70C-118 -20 -112 40 -60 84','none',INK,14)+P('M-66 -70C-118 -20 -112 40 -60 84','none','#8a5a30',7)+P('M-66 -70L-60 84M20 6L-112 14','none',INK,4))+teeth(x-44,222,88,4,'#ddd3b8')
    # arrows in the air
    for x,y,a in((430,170,152),(330,250,146),(470,300,158),(446,112,150)):o+=f'<g transform="translate({x} {y}) rotate({a})">'+P('M-34 0H34','none',INK,8)+P('M-34 0H34','none','#9a6a38',4)+P('M34 -7L50 0L34 7Z','url(#steel)',INK,3)+P('M-42 -8H-30L-20 0L-30 8H-42L-34 0Z','#f6ecd2',INK,3)+'</g>'
    # the ladder, and Joan on it
    for dx in(0,54):o+=P(f'M{330+dx} 640L{508+dx} 236','none',INK,20)+P(f'M{330+dx} 640L{508+dx} 236','none','#a5733c',11)
    for k in range(10):x=338+k*18;y=622-k*41;o+=P(f'M{x-4} {y}H{x+58}','none',INK,15)+P(f'M{x-4} {y}H{x+58}','none','#c08a4c',8)
    o+=banner(350,250,.92,-1)
    o+=f'<circle cx="432" cy="262" r="64" fill="url(#gold)" stroke="{INK}" stroke-width="5"/><circle cx="432" cy="262" r="52" fill="none" stroke="{R}" stroke-width="5"/>'
    o+=P('M392 440C384 470 372 492 366 520L390 528C404 502 416 480 424 452Z','url(#steel)')+P('M424 440C446 452 458 470 456 496L480 496C486 462 470 436 448 420Z','url(#steel)')+P('M360 536L392 530L394 516L364 510Z','#5b6570')+P('M452 508H492L486 492H454Z','#5b6570')
    o+=P('M388 446C376 400 380 352 404 334H448C470 352 472 400 462 446C440 460 410 460 388 446Z','url(#steel)')+P('M392 420C410 434 444 434 460 420M425 340V440M396 380Q425 394 462 380','none','#5b6570',5)
    o+=P('M456 346C486 350 506 332 520 312L504 298C490 314 474 320 452 318Z','url(#steel)')+f'<circle cx="514" cy="304" r="12" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'+P('M396 346C374 344 362 332 352 316L338 328C350 352 370 366 394 372Z','url(#steel)')+f'<circle cx="347" cy="322" r="12" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'+joan(432,268,.56)
    for x,y,s,c,d,fx in((258,540,.95,B,'#3a2e22',('#5a3a1c','#3a2414',92)),(146,566,1.05,'#7a3b2a','#3a2414',None),(566,590,.9,G,'#2b2117',None)):o+=at(x,y,s,soldier(c,d,fx,spear=x!=146))
    return o+frame(R,B)
def bells(): # by night over the bridge into the city
    random.seed(12);o='<rect x="50" y="50" width="800" height="600" fill="#17285c"/><rect x="50" y="50" width="800" height="600" fill="url(#diaper)" opacity=".28"/>'
    for x,y,r in((110,120,9),(190,92,7),(300,120,11),(470,96,8),(600,110,10),(520,180,6),(250,190,6),(820,110,7)):o+=star(x,y,r)
    # the city: gate towers, roofs and a bell tower
    win=lambda x,y:f'<rect x="{x}" y="{y}" width="13" height="21" fill="#f3cf62" stroke="{INK}" stroke-width="4"/>'
    for x,y,w,c in((560,300,66,R),(636,272,72,'#8b3b22'),(500,330,58,'#8b3b22'),(716,300,64,R)):o+=P(f'M{x} 440V{y}H{x+w}V440Z','#cbbd99')+P(f'M{x-9} {y+4}L{x+w/2} {y-58}L{x+w+9} {y+4}Z',c)+win(x+12,y+26)+win(x+w-26,y+26)
    o+=P('M716 420V150H806V420Z','#d3c8ac')+P('M732 250V190Q761 152 790 190V250Z','#17110f')+P('M704 154L761 66L818 154Z',B)+P('M738 236C744 230 742 196 761 192C780 196 778 230 784 236Z','url(#metal)')+f'<circle cx="761" cy="243" r="7" fill="url(#metal)" stroke="{INK}" stroke-width="4"/>'+P('M722 176Q704 200 716 226M800 176Q818 200 806 226','none','#f3cf62',5)+win(754,290)+win(754,340)
    for x in(560,690):o+=P(f'M{x} 520V340H{x+70}V520Z','#d3c8ac')+P(f'M{x-6} 350V318H{x+12}V334H{x+26}V318H{x+44}V334H{x+58}V318H{x+76}V350Z','#ddd3b8')+f'<rect x="{x+29}" y="376" width="12" height="34" rx="5" fill="#f3cf62" stroke="{INK}" stroke-width="4"/>'
    o+=P('M630 520V372H690V520Z','#c5b997')+P('M638 520V446Q660 406 682 446V520Z','#f0b24a')
    # river and bridge
    o+=P('M50 500H850V660H50Z','#234f78')+''.join(P(f'M{x} {y}q14 -12 28 0t28 0','none','#8fbfd6',4) for x,y in((80,640),(200,628),(330,644),(470,630),(610,644),(730,630)))
    o+=P('M50 520H850V572H50Z','#cbbd99')+''.join(P(f'M{x} 640V606Q{x+58} 552 {x+116} 606V640Z','#173a5c') for x in(70,216,362,508,654))+''.join(P(f'M{x} {y}h22','none','#8d836b',4) for x,y in((80,540),(180,556),(290,538),(420,556),(560,540),(700,554),(790,538)))
    # people with torches
    def torch(x,y):return P(f'M{x} {y}V{y-54}','none',INK,10)+P(f'M{x} {y}V{y-54}','none','#9a6a38',5)+P(f'M{x} {y-50}C{x-18} {y-66} {x-8} {y-84} {x} {y-102}C{x+8} {y-84} {x+18} {y-66} {x} {y-50}Z','#f0a63a')+P(f'M{x} {y-54}C{x-8} {y-64} {x-3} {y-74} {x} {y-82}C{x+3} {y-74} {x+8} {y-64} {x} {y-54}Z','#fff0b8','none',0)
    body=lambda x,y,c,d:P(f'M{x-34} {y+104}C{x-36} {y+44} {x-30} {y+8} {x-12} {y}H{x+12}C{x+30} {y+8} {x+36} {y+44} {x+34} {y+104}Z',c)+P(f'M{x-8} {y+30}V{y+98}M{x+10} {y+30}V{y+98}','none',d,4)
    for x,y,c,d,h,bd in((556,420,G,'#17402a',chap(R,'#7e1d17'),None),(634,416,'#7a3b2a','#4d2218',hood('#6d5a3a'),('#8d8d8d','#5f5f5f',104)),(716,420,B,'#12306a',chap('#4d4536','#2c271d'),None),(794,416,'#6a3f78','#3f2149',hood(G),None)):o+=torch(x+32,y+26)+body(x,y,c,d)+man(x,y-32,.42,bd,h)
    # Joan rides in, a soldier behind her
    o+=at(74,352,.84,horse('#8a5a30','#3a2414',R)+rider('#3f6b4a','#24442e',man(118,-104,.50,('#6b4526','#4a2e18',92),P('M-64 -18C-60 -84 60 -84 64 -18C40 -28 -40 -28 -64 -18Z','url(#steel)')+P('M-82 -14C-50 -32 50 -32 82 -14C60 0 -60 0 -82 -14Z','url(#steel)')),None,True))
    o+=banner(446,296,.95,-1)+f'<circle cx="385" cy="240" r="62" fill="url(#gold)" stroke="{INK}" stroke-width="5"/><circle cx="385" cy="240" r="50" fill="none" stroke="{R}" stroke-width="5"/>'
    o+=at(264,354,1.0,horse('#e6dfcf','#a89c86',B,1)+rider('url(#steel)','#6b7580',joan(119,-110,.56)))
    return o+frame(B,R)
def deer(c='#a8683a',d='#6b3f20'): # leaping to the right; 0,0 is its chest
    leg=lambda p:P(p,'none',INK,17)+P(p,'none',c,9)
    o=leg('M-88 26C-120 44 -138 66 -168 74')+leg('M34 30C70 40 92 62 128 62')
    o+=P('M-116 -6C-112 -34 -60 -36 -10 -32C14 -32 30 -52 44 -84L72 -74C66 -40 64 0 44 26C10 44 -60 42 -96 36C-112 28 -118 12 -116 -6Z',c)+P('M-118 -10C-136 -20 -138 2 -116 8Z','#f6ecd2',INK,4)
    o+=leg('M-96 28C-122 54 -128 78 -152 92')+leg('M20 32C50 56 78 74 108 82')+P('M40 -80C44 -104 66 -112 84 -100L118 -82C124 -74 116 -66 106 -68L70 -66Z',c)+f'<circle cx="82" cy="-90" r="4.500" fill="{INK}"/>'+P('M46 -98C32 -112 24 -108 30 -96C34 -88 42 -88 46 -98Z',d,INK,4)
    for q in('M60 -106C50 -140 60 -164 46 -190M54 -140C70 -146 78 -160 78 -176M54 -166C40 -168 30 -178 26 -190','M72 -108C78 -138 96 -152 100 -182M82 -138C100 -136 112 -144 120 -158'):o+=P(q,'none',INK,12)+P(q,'none','#d9c08e',6)
    return o+P('M-70 -14q8 8 0 16M-40 -16q8 8 0 16M-12 -12q8 8 0 16','none',d,4)
pot=lambda:P('M-64 -18C-60 -84 60 -84 64 -18C40 -28 -40 -28 -64 -18Z','url(#steel)')+P('M-82 -14C-50 -32 50 -32 82 -14C60 0 -60 0 -82 -14Z','url(#steel)')
def stag(): # the stag runs into the English, and the riders hear them shout
    random.seed(5);o='<rect x="50" y="50" width="800" height="600" fill="url(#gold)"/><rect x="50" y="50" width="800" height="600" fill="url(#diaper)"/>'
    o+=P('M50 380C200 340 340 356 480 378C620 350 760 356 850 378V660H50Z','#4d7d46')+P('M50 470C240 440 420 462 560 474C700 462 790 466 850 474V660H50Z','#2c6a45')
    for x,y,z in((420,352,1.3),(480,338,1.5),(544,346,1.35),(450,372,1.1),(514,370,1.2)):o+=at(x,y,z,P('M0 0V26','none',INK,12)+P('M0 0V26','none','#5a3a1c',6)+P('M-28 4C-40 -18 -22 -38 -8 -36C0 -56 30 -48 28 -28C46 -20 36 8 18 6Z','#1f5136'))
    for x,y,c,h in((640,410,R,None),(724,396,'#8b3b22',('#6b4526','#4a2e18',92)),(800,416,R,None)):
        o+=P(f'M{x-34} {y+130}C{x-38} {y+60} {x-30} {y+30} {x-14} {y+20}H{x+16}C{x+32} {y+30} {x+38} {y+60} {x+34} {y+130}Z',c)+P(f'M{x-6} {y+20}V{y+128}M{x-32} {y+74}H{x+32}','none','#f6ecd2',7)+man(x,y-14,.5,h,pot())+f'<ellipse cx="{x}" cy="{y+12}" rx="9" ry="8" fill="#4b1712" stroke="{INK}" stroke-width="4"/>'
        o+=P(f'M{x+38} {y-60}C{x+74} {y-10} {x+74} {y+60} {x+38} {y+116}','none',INK,13)+P(f'M{x+38} {y-60}C{x+74} {y-10} {x+74} {y+60} {x+38} {y+116}','none','#8a5a30',7)+P(f'M{x+38} {y-60}L{x+38} {y+116}','none',INK,3)
    for i,(x,y) in enumerate(((588,600),(648,612),(712,600),(776,612),(836,600))):
        o+=P(f'M{x+26} {y}L{x-22} {y-104}','none',INK,20)+P(f'M{x+26} {y}L{x-22} {y-104}','none','#a5733c',12)+P(f'M{x-31} {y-98}L{x-36} {y-132}L{x-12} {y-106}Z','#f0dcae',INK,5)
    o+=at(470,520,1.0,deer())
    o+=at(60,380,.92,horse('#8a5a30','#3a2414',R,1)+rider('url(#steel)','#6b7580',man(118,-104,.50,('#5a3a1c','#3a2414',96),pot()),None,True))
    o+=banner(360,300,.92,-1)+f'<circle cx="310" cy="208" r="60" fill="url(#gold)" stroke="{INK}" stroke-width="5"/><circle cx="310" cy="208" r="48" fill="none" stroke="{R}" stroke-width="5"/>'
    o+=at(186,322,1.0,horse('#e6dfcf','#a89c86',B)+rider('url(#steel)','#6b7580',joan(121,-110,.56)))
    return o+frame(R,B)
def talbot(): # the prisoner gives up his sword
    o='<rect x="50" y="50" width="800" height="600" fill="#7fb0c6"/><rect x="50" y="50" width="800" height="600" fill="url(#diaper)" opacity=".4"/>'
    o+=P('M50 350C200 320 340 336 480 352C620 330 760 334 850 352V660H50Z','#6d9a55')+P('M50 470C240 448 420 462 560 470C700 462 790 462 850 470V660H50Z','#3f7a4a')
    for x,y,w,c in((110,322,70,R),(390,328,60,'#a98a4a'),(690,330,66,'#a98a4a'),(772,322,64,R)):o+=P(f'M{x} {y+40}V{y}H{x+w}V{y+40}Z','#e5d9bb')+P(f'M{x-8} {y+4}L{x+12} {y-34}H{x+w-12}L{x+w+8} {y+4}Z',c)
    o+=P('M606 372V250H650V372Z','#d3c8ac')+P('M600 254L628 168L656 254Z',B)+P('M650 372V308H716V372Z','#e5d9bb')+P('M646 312L662 274H708L724 312Z',R)+P('M620 296V276Q628 264 636 276V296Z','#17110f',INK,3)
    for x,y,a in((98,600,26),(402,604,-34),(446,622,52),(660,612,24)):o+=f'<g transform="translate({x} {y}) rotate({a})">'+P('M0 20V-70','none',INK,19)+P('M0 20V-70','none','#a5733c',11)+P('M-9 -64L0 -98L9 -64Z','#f0dcae',INK,5)+'</g>'
    armor=lambda x,y,c,d:''.join(P(f'M{x+q} {y+180}V{y+228}','none',INK,30)+P(f'M{x+q} {y+180}V{y+228}','none','#6b7580',20)+P(f'M{x+q-16} {y+240}V{y+226}H{x+q+14}L{x+q+24} {y+240}Z','#3a2414',INK,5) for q in(-26,26))+P(f'M{x-62} {y+190}C{x-66} {y+90} {x-56} {y+26} {x-28} {y+6}H{x+28}C{x+56} {y+26} {x+66} {y+90} {x+62} {y+190}Z',c)+P(f'M{x-50} {y+84}Q{x} {y+104} {x+50} {y+84}M{x} {y+20}V{y+186}','none',d,6)
    o+=armor(764,398,'url(#steel)','#5b6570')+man(764,346,.58,('#5a3a1c','#3a2414',100),pot())+P('M822 620L812 300','none',INK,13)+P('M822 620L812 300','none','#9a6a38',6)+P('M802 302L811 256L822 302Z','url(#steel)',INK,5)
    o+=armor(550,404,R,'#6e1712')+''.join(P(f'M{x-20} {y+6}C{x-14} {y-12} {x+6} {y-12} {x+16} {y-4}L{x+24} {y-14}L{x+22} {y+4}L{x+14} {y+16}L{x+6} {y+6}L{x-10} {y+16}Z','#efbf3e',INK,3) for x,y in((528,456),(576,456),(550,500),(526,546),(576,546)))+man(550,350,.64,('#9a9a9a','#6a6a6a',112),None,'#8d8d8d')
    o+=P('M496 428C466 446 450 466 434 484L452 502C472 488 490 476 510 470Z',R)+f'<circle cx="440" cy="496" r="13" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'+P('M352 512H520','none',INK,15)+P('M352 512H520','none','#aab3bd',8)+P('M498 490V534','none',INK,13)+P('M498 490V534','none','#efbf3e',6)
    o+=banner(168,420,1.15)+f'<circle cx="276" cy="306" r="72" fill="url(#gold)" stroke="{INK}" stroke-width="5"/><circle cx="276" cy="306" r="59" fill="none" stroke="{R}" stroke-width="5"/>'
    o+=armor(276,392,'url(#steel)','#5b6570')+P('M322 420C348 438 364 460 374 480L354 498C340 480 324 466 306 458Z','url(#steel)')+f'<circle cx="368" cy="496" r="13" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'+P('M232 420C208 432 190 452 178 470L196 488C212 474 228 464 246 458Z','url(#steel)')+f'<circle cx="182" cy="480" r="13" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'+joan(276,312,.64)
    return o+frame(B,R)
def cathedral(x,y,k=1): # the front of the cathedral of Reims; x is its middle, y the ground
    S,D,E='#d9ccab','#c5b68f','#8d836b';o=''
    for s in(-1,1):
        c=s*78
        o+=P(f'M{c-42} 0V-330H{c+42}V0Z',S)+''.join(P(f'M{c-48} {a}H{c+48}V{a+12}H{c-48}Z',D,INK,4) for a in(-130,-216,-336))+''.join(P(f'M{c+q-10} {a}V{a-52}Q{c+q} {a-72} {c+q+10} {a-52}V{a}Z','#2a2233',INK,4) for q in(-19,19) for a in(-240,-146))
        o+=P(f'M{c-24} 0V-66Q{c} -112 {c+24} -66V0Z','#3a1c12')+P(f'M{c-34} 0V-68Q{c} -130 {c+34} -68V0','none','#efbf3e',5)+''.join(P(f'M{c+q-7} -336L{c+q} -376L{c+q+7} -336Z',D,INK,4) for q in(-38,0,38))
    o+=P('M-38 0V-232L0 -300L38 -232V0Z',S)+P('M-30 0V-84Q0 -142 30 -84V0Z','#3a1c12')+P('M-40 0V-86Q0 -162 40 -86V0','none','#efbf3e',6)
    o+=f'<circle cx="0" cy="-196" r="33" fill="#28407e" stroke="{INK}" stroke-width="6"/>'+''.join(P(f'M{6*math.cos(t):.1f} {-196+6*math.sin(t):.1f}L{30*math.cos(t):.1f} {-196+30*math.sin(t):.1f}','none','#efbf3e',4) for t in[i*math.pi/5 for i in range(10)])+f'<circle cx="0" cy="-196" r="8" fill="{R}" stroke="{INK}" stroke-width="4"/>'
    return at(x,y,k,o)
lilies=lambda c,pts,k=.36:''.join(sym('lily',x,y,k,c) for x,y in pts)
def march(): # the king's long column on the road to Reims
    random.seed(9);o='<rect x="50" y="50" width="800" height="600" fill="url(#gold)"/><rect x="50" y="50" width="800" height="600" fill="url(#diaper)"/>'
    o+=P('M50 330C220 280 380 300 520 320C660 286 780 290 850 316V660H50Z','#7ba05a')
    o+=cathedral(716,322,.62)+''.join(P(f'M{x} 330V{y}H{x+w}V330Z','#e5d9bb')+P(f'M{x-6} {y+3}L{x+w/2} {y-26}L{x+w+6} {y+3}Z',c) for x,y,w,c in((590,296,36,R),(630,302,30,B),(790,300,34,R)))
    for x in range(566,850,38):o+=P(f'M{x} 346V318H{x+38}V346Z','#cbbd99')+P(f'M{x} 322V308H{x+10}V316H{x+20}V308H{x+30}V322Z','#ddd3b8',INK,4)
    o+=P('M50 440C240 396 420 420 560 430C700 420 790 424 850 434V660H50Z','#4d7d46')+P('M560 660C620 560 690 480 700 420C706 390 700 366 704 346H726C734 380 744 420 730 470C712 540 720 610 760 660Z','#d9bd86')+P('M50 560C240 530 420 544 560 556C700 546 790 550 850 558V660H50Z','#2c6a45')
    for x,y,z in((110,372,1.2),(160,360,1.4),(212,376,1.1)):o+=at(x,y,z,P('M0 0V26','none',INK,12)+P('M0 0V26','none','#5a3a1c',6)+P('M-28 4C-40 -18 -22 -38 -8 -36C0 -56 30 -48 28 -28C46 -20 36 8 18 6Z','#1f5136'))
    for x,y,c in((612,470,R),(664,452,B),(790,480,'#7a3b2a')):o+=P(f'M{x+20} {y+80}V{y-110}','none',INK,11)+P(f'M{x+20} {y+80}V{y-110}','none','#9a6a38',5)+P(f'M{x+12} {y-106}L{x+20} {y-140}L{x+28} {y-106}Z','url(#steel)',INK,4)+P(f'M{x-28} {y+96}C{x-30} {y+40} {x-24} {y+10} {x-10} {y}H{x+12}C{x+26} {y+10} {x+32} {y+40} {x+30} {y+96}Z',c)+man(x,y-24,.4,None,pot())
    o+=at(40,372,1.0,horse('#3c3430','#17110f',B,1)+rider(B,'#12306a',man(119,-108,.54,None,crown(-56,58),'#8a5a30'),R))+lilies('#efbf3e',((150,380),(166,414),(140,420)),.3)
    o+=banner(478,330,1.0,-1)+f'<circle cx="434" cy="232" r="64" fill="#f6e7b0" stroke="{INK}" stroke-width="5"/><circle cx="434" cy="232" r="52" fill="none" stroke="{R}" stroke-width="5"/>'
    o+=at(304,352,1.08,horse('#e6dfcf','#a89c86',R)+rider('url(#steel)','#6b7580',joan(120,-111,.56)))
    return o+frame(B,R)
def crowned(): # the coronation in the cathedral
    o='<rect x="50" y="50" width="800" height="600" fill="#28407e"/><rect x="50" y="50" width="800" height="600" fill="url(#diaper)" opacity=".35"/>'
    for x in(50,317,584):o+=P(f'M{x+34} 360V250Q{x+34} 150 {x+133} 116Q{x+232} 150 {x+232} 250V360Z','#f3cf62')+''.join(P(f'M{x+34+k*49.5:.0f} 360V{230 if k in(1,3) else 190 if k==2 else 250}','none',INK,5) for k in(1,2,3))+P(f'M{x+34} 300H{x+232}','none',INK,5)+''.join(P(f'M{x+a} {b}h34v34h-34Z',c,INK,3) for a,b,c in((44,310,R),(94,262,'#3f6b9a'),(144,310,G),(190,262,R),(94,206,G),(140,206,R)))
    for x in(50,317,584):o+=P(f'M{x} 400V230Q{x+20} 110 {x+133} 84Q{x+246} 110 {x+267} 230V400','none',INK,24)+P(f'M{x} 400V230Q{x+20} 110 {x+133} 84Q{x+246} 110 {x+267} 230V400','none','#d9ccab',14)
    for x in(317,584):o+=P(f'M{x-15} 480V228H{x+15}V480Z','#d9ccab')+P(f'M{x-22} 232H{x+22}V214H{x-22}Z','#c5b68f')
    o+=P('M50 480H850V660H50Z','#9c3f2c')+''.join(P(f'M{x} 480L{x+(x-450)*.5:.0f} 660','none','#6e2317',4) for x in range(70,850,78))+''.join(P(f'M50 {y}H850','none','#6e2317',4) for y in(516,570))
    body=lambda x,y,c,d,w=70,h=230:P(f'M{x-w} {y+h}C{x-w} {y+80} {x-w*.8:.0f} {y+20} {x-26} {y}H{x+26}C{x+w*.8:.0f} {y+20} {x+w} {y+80} {x+w} {y+h}Z',c)+P(f'M{x-24} {y+70}V{y+h-6}M{x+26} {y+70}V{y+h-6}','none',d,6)
    for x,c,d,h,b in((118,'#6a3f78','#3f2149',chap('#2b2b33','#55555f'),('#8d8d8d','#5f5f5f',108)),(782,G,'#17402a',chap(R,'#7e1d17'),None)):o+=body(x,366,c,d,58,220)+man(x,300,.52,b,h)+P(f'M{x-36} 470V392H{x-20}V470Z','#fff6da',INK,5)+P(f'M{x-28} 392C{x-40} 376 {x-30} 362 {x-28} 350C{x-26} 362 {x-16} 376 {x-28} 392Z','#f0a63a',INK,4)
    o+=body(606,350,'#f6ecd2','#c9ae6a',66,236)+P('M588 352V584H624V352Z','#efbf3e')+''.join(P(f'M606 {y-14}V{y+14}M592 {y}H620','none',R,6) for y in(410,470,530))+man(606,290,.58,('#d8d8d8','#a5a5a5',110),P('M-58 -30C-60 -90 -30 -130 0 -152C30 -130 60 -90 58 -30C30 -42 -30 -42 -58 -30Z','#f6ecd2')+P('M0 -146V-42M-52 -52Q0 -66 52 -52','none','#efbf3e',9),'#d8d8d8')
    o+=P('M560 392C530 372 510 352 496 330L516 316C534 334 552 348 578 358Z','#f6ecd2')+f'<circle cx="502" cy="318" r="12" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'
    o+=P('M384 440C360 500 340 560 320 616H520C512 560 500 500 484 440Z',B)+lilies('#efbf3e',((406,478),(452,478),(384,528),(432,528),(480,528),(364,580),(414,580),(464,580)),.4)+P('M378 446Q434 492 490 446L484 426Q434 466 384 426Z','#fffaf0')+man(434,374,.62,None,None,'#8a5a30')
    o+=at(434,322,.66,crown(-56,58))+''.join(P(f'M{434+a*.95:.0f} {282+b*.95:.0f}L{434+a*1.3:.0f} {282+b*1.3:.0f}','none','#fff0b8',5) for a,b in((-66,-20),(-48,-54),(0,-70),(48,-54),(66,-20)))
    o+=banner(206,344,.98)+f'<circle cx="262" cy="322" r="68" fill="url(#gold)" stroke="{INK}" stroke-width="5"/><circle cx="262" cy="322" r="55" fill="none" stroke="{R}" stroke-width="5"/>'
    o+=P('M206 600C202 500 212 432 238 410H286C312 432 322 500 318 600Z','url(#steel)')+P('M216 494Q262 514 308 494M262 420V596','none','#5b6570',6)+P('M222 430C200 446 196 462 200 480L220 486C226 474 234 464 246 456Z','url(#steel)')+f'<circle cx="208" cy="488" r="12" fill="url(#skin)" stroke="{INK}" stroke-width="4"/>'+''.join(P(f'M{x-15} 626V598H{x+15}V626Z','#5b6570',INK,5) for x in(238,288))+joan(262,328,.6)
    return o+frame(R,B)
# ---- France in 1429
LL=lambda lo,la:(70+(lo+2.25)*(760/8.6),60+(50.75-la)*(760/8.6)*1.48)
TOWN=dict(domremy=(5.68,48.44),vaucouleurs=(5.55,48.72),chinon=(.24,47.17),orleans=(1.91,47.86),patay=(1.55,48.16),reims=(4.03,49.25),compiegne=(2.83,49.42),paris=(2.35,48.86),rouen=(1.10,49.44))
def curve(pts):
    p=[LL(*a) for a in pts];d=f'M{p[0][0]:.0f} {p[0][1]:.0f}'
    for i in range(len(p)-1):
        a,b,c,e=p[max(0,i-1)],p[i],p[i+1],p[min(len(p)-1,i+2)];d+=f'C{b[0]+(c[0]-a[0])/6:.0f} {b[1]+(c[1]-a[1])/6:.0f} {c[0]-(e[0]-b[0])/6:.0f} {c[1]-(e[1]-b[1])/6:.0f} {c[0]:.0f} {c[1]:.0f}'
    return d
def france():
    coast=[(-2.6,46.6),(-2.0,46.95),(-2.2,47.27),(-2.9,47.5),(-3.2,48.2),(-2.6,48.66),(-2.0,48.67),(-1.5,48.63),(-1.6,49.05),(-1.85,49.38),(-1.9,49.72),(-1.28,49.69),(-1.15,49.38),(-.3,49.29),(.12,49.42),(.15,49.68),(1.0,49.92),(1.55,50.2),(1.6,50.9)]
    sea=curve(coast);o='<rect x="50" y="50" width="800" height="600" fill="#e9d7a8"/>'
    en=curve([(-2.6,48.5),(-1.2,48.42),(.2,48.28),(1.4,48.35),(2.4,48.30),(3.5,48.42),(4.6,48.85),(4.8,49.6),(4.4,50.3),(4.6,51.1)]);o+=P(en+'L900 20L40 20L40 300Z','#d98f72','none',0)+P(en,'none','#a5331f',5,'stroke-dasharray="3 13"')
    bu=curve([(3.2,46.4),(3.3,47.3),(3.5,48.1),(4.3,48.5),(5.0,48.2),(5.5,47.6),(6.9,47.5)]);o+=P(bu+'L900 720L400 720Z','#c9a25f','none',0)+P(bu,'none','#7d5a1c',5,'stroke-dasharray="3 13"')
    o+=P(sea+'L400 -20L-20 -20L-20 760L60 760Z','#3f7fa5')+''.join(P(f'M{x} {y}q12 -11 24 0t24 0','none','#b9dbe4',4) for x,y in((90,170),(150,120),(250,96),(330,110),(90,110),(210,150),(300,140)))
    for r in([(4.3,46.5),(3.1,47.0),(2.9,47.6),(1.91,47.94),(1.33,47.62),(.69,47.42),(.2,47.27),(-.55,47.42),(-1.55,47.2),(-2.25,47.27)],[(4.3,48.2),(3.0,48.5),(2.35,48.78),(1.6,49.05),(1.1,49.36),(.5,49.4),(.13,49.45)],[(2.2,48.95),(2.8,49.38),(3.5,49.6)],[(5.75,47.9),(5.72,48.5),(5.2,49.5),(4.8,50.2),(4.9,51)]):o+=P(curve(r),'none',INK,11)+P(curve(r),'none','#4f93b8',6)
    random.seed(9)
    for lo,la in((.9,47.9),(4.9,48.9),(2.4,47.4),(3.3,48.9),(-.6,48.1),(.1,48.7),(5.9,48.05),(1.2,46.7),(3.9,47.6),(-.9,46.9),(6.1,49.2),(2.0,49.8),(5.4,46.9)):
        for k in range(4):x,y=LL(lo+random.uniform(-.3,.3),la+random.uniform(-.14,.14));o+=at(x,y,.62,P('M0 4V16','none',INK,9)+P('M-17 2C-24 -12 -12 -24 -4 -22C0 -34 18 -30 17 -16C28 -12 22 4 10 4Z','#4d7d46',INK,5))
    way=curve([TOWN['vaucouleurs'],(4.6,48.35),(3.4,47.95),(2.1,47.45),(1.1,47.1),TOWN['chinon']]);o+=P(way,'none',INK,11)+P(way,'none','#f6ecd2',6,'stroke-dasharray="15 11"')
    way=curve([TOWN['chinon'],(.95,47.6),TOWN['orleans'],TOWN['patay']]);o+=P(way,'none',INK,11)+P(way,'none','#f6ecd2',6,'stroke-dasharray="15 11"')
    way=curve([TOWN['orleans'],(2.9,47.9),(4.05,48.3),(4.35,48.95),TOWN['reims'],(3.35,49.3),TOWN['compiegne']]);o+=P(way,'none',INK,11)+P(way,'none','#f6ecd2',6,'stroke-dasharray="15 11"')
    castle=lambda c:P('M-24 10V-16H-15V-9H-7V-16H7V-9H15V-16H24V10Z','#f3ead2',INK,5)+P('M-6 10V0Q0 -7 6 0V10Z','#17110f',INK,3)+P('M0 -16V-38L20 -31L0 -24',c,INK,4)
    for k in('paris','rouen'):o+=at(*LL(*TOWN[k]),.95,castle('#b02a22'))
    for k in('vaucouleurs','chinon','orleans','patay','reims','compiegne'):o+=at(*LL(*TOWN[k]),.01,'')
    o+=at(152,520,1.0,P('M0 -58L12 -12L58 0L12 12L0 58L-12 12L-58 0L-12 -12Z','url(#metal)')+P('M0 -58L12 -12L0 0ZM58 0L12 12L0 0ZM0 58L-12 12L0 0ZM-58 0L-12 -12L0 0Z',R,INK,3)) # compass
    o+=at(214,116,.9,P('M-60 20C-40 46 40 46 60 20L50 8H-50Z','#8a5a30')+P('M0 10V-62','none',INK,9)+P('M-4 -56C-50 -50 -50 -10 -4 0ZM4 -56C40 -50 40 -12 4 0Z','#f3ead2')+P('M-36 -30H32','none',R,7))
    return o+frame(B,R)
PIC=dict(ride=(ride,900,700),court=(court,900,700),france=(france,900,700),assault=(assault,900,700),bells=(bells,900,700),stag=(stag,900,700),talbot=(talbot,900,700),march=(march,900,700),crowned=(crowned,900,700))
def finish(raw,w,h,seed):
    im=cv2.imread(raw).astype(np.float32);hh,ww=im.shape[:2];rg=np.random.default_rng(seed);n=lambda s:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),s));gx,gy=np.meshgrid(np.arange(ww,dtype=np.float32),np.arange(hh,dtype=np.float32))
    im=cv2.remap(im,gx+n(14)*2.2+n(4)*.7,gy+n(14)*2.2+n(4)*.7,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);br=cv2.GaussianBlur(rg.standard_normal((hh,ww)).astype(np.float32),(0,0),sigmaX=1.2,sigmaY=11);br/=br.std();im*=(1+.05*n(26)+.05*br+.035*n(1.2))[...,None];wear=np.clip((n(2.2)+.8*n(40)-3.1)*1.2,0,1)[...,None];im=im*(1-wear*.6)+np.array([150,190,215],np.float32)*wear*.6
    im=np.clip(im,0,255)*np.array([.94,.985,1.],np.float32)+np.array([4,5,6],np.float32);return cv2.resize(np.clip(im,0,255).astype(np.uint8),(w,h),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for k in sys.argv[1:] or PIC:
            f,w,h=PIC[k];pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2);pg.set_content(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{DEFS}{f()}</svg>');pg.screenshot(path=k+'-raw.png');pg.close();im=finish(k+'-raw.png',w,h,len(k)+ord(k[0]));cv2.imwrite(k+'.png',im);cv2.imwrite(OUT+k+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,84])
    print({k:tuple(round(v,1) for v in(LL(*t)[0]/9,LL(*t)[1]/7)) for k,t in TOWN.items()})

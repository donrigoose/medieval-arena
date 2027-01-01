# Every Apple screen shape in use, with its camera cut-out and home bar: (name, width, height, top, bottom, side when turned, bottom when turned)
import subprocess,sys
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
P=[('SE',375,667,20,0,0,0),('13 mini',375,812,50,34,50,21),('11 Pro-X',375,812,44,34,44,21),('11-XR',414,896,48,34,48,21),('12-14',390,844,47,34,47,21),('14 Plus',428,926,47,34,47,21),('15-16',393,852,59,34,59,21),('16-17 Pro',402,874,62,34,62,21),('Air',420,912,68,34,68,21),('15-16 Plus',430,932,59,34,59,21),('17 Pro Max',440,956,62,34,62,21),('iPad mini',744,1133,24,20,0,20),('iPad',820,1180,24,20,0,20),('iPad Pro 13',1032,1376,24,20,0,20)]
D='/home/claude/repo/medieval-arena-app/';s=open(D+'index.html').read()
s=s.replace("route_(); requestAnimationFrame(frame);","window.T={get g(){return g},look(x,y){cam=mid({x,y});clampCam()},pad,get v(){return{scale,vw,vh,cam}},notify,foe(i){foeEmoAt=0;foeEmote(i)},emo(i){emoAt=0;sendEmote(i)}};route_(); requestAnimationFrame(frame);")
open(D+'test.html','w').write(s);sv=subprocess.Popen(['python3','-m','http.server','8159'],cwd=D,stdout=-3,stderr=-3)
bad=[]
try:
  with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for name,w0,h0,t,b,sd,bl in P:
      for turned in(0,1):
        w,h=(h0,w0) if turned else (w0,h0);I=dict(top=(24 if w0>700 else 0) if turned else t,bottom=bl if turned else b,left=sd if turned else 0,right=sd if turned else 0)
        c=br.new_context(viewport={'width':w,'height':h},device_scale_factor=1.5,has_touch=True,is_mobile=True,service_workers='block');er=[];pg=c.new_page();pg.on('pageerror',lambda e:er.append(str(e)));ev=pg.evaluate
        c.new_cdp_session(pg).send('Emulation.setSafeAreaInsetsOverride',{'insets':I})
        pg.add_init_script("localStorage.setItem('arena.profile',JSON.stringify({name:'Adam',trained:true}))");pg.goto('http://localhost:8159/test.html');pg.wait_for_timeout(1500);ev("document.querySelector('#cover')?.click()");pg.wait_for_timeout(1300);f=f'ap-{name}-{turned}'
        pg.screenshot(path=f+'-home.png');ev("location.hash='army'");pg.wait_for_timeout(1200);pg.screenshot(path=f+'-army.png');ev("document.querySelector('#start').click()");pg.wait_for_function('T.g&&T.g.t>.5',timeout=30000)
        ev("()=>{T.notify('a','won','Left site captured',{sub:'Hold it to respawn there'});T.notify('b','base','Base under attack',{foe:true});T.emo(3);T.foe(0)}");pg.wait_for_timeout(600);pg.screenshot(path=f+'-a.png')
        # every button inside the safe area
        out=ev("""I=>{const bad=[];for(const e of document.querySelectorAll('#game button,#mini,#news span,.emo')){const r=e.getBoundingClientRect();if(!r.width||e.closest('[hidden]'))continue;if(r.left<I.left-1||r.top<I.top-1||r.right>innerWidth-I.right+1||r.bottom>innerHeight-I.bottom+1)bad.push((e.id||e.className||e.tagName)+[r.left,r.top,r.right,r.bottom].map(Math.round))}return bad}""",I)
        ev("T.look(1000,-500)");pg.wait_for_timeout(350);pg.screenshot(path=f+'-b.png')
        hb=ev("()=>{const v=T.v,top=(-18-17-v.cam.y+v.vh/2)*v.scale;return [top,(2400-38+34-v.cam.y+v.vh/2)*v.scale,-v.cam.y+v.vh/2]}");ev("T.look(1000,3000)");lo=ev("()=>{const v=T.v;return [(2400-38+30-v.cam.y+v.vh/2)*v.scale,document.querySelector('#bar').getBoundingClientRect().top,v.cam.y+v.vh/2,-v.vw/2+v.cam.x]}")
        ok=hb[0]>I['top'] and lo[0]<lo[1] and not out and not er;print(f'{name:12}',('turned','upright')[1-turned],'enemy bar %d px below the cut-out'%(hb[0]-I['top']),'| own bar %d px above buttons'%(lo[1]-lo[0]),'| land to y %d..%d'%(-hb[2],lo[2]),'zoom %.2f'%ev('T.v.scale'),'OK' if ok else ('BAD',out,er),flush=True);c.close()
finally: sv.kill();subprocess.run(['rm',D+'test.html'])

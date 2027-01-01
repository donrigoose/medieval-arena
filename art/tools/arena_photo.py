import subprocess,base64
from playwright.sync_api import sync_playwright
D='/home/claude/repo/medieval-arena-app/';s=open(D+'index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
r("route_(); requestAnimationFrame(frame);","window.T={get g(){return g},fresh(){forts=[]},get scale(){return scale},look(x,y){cam={x,y};clampCam()},photo(){const o=[cv.width,cv.height,vw,vh,scale,dpr,cam];window.CLEAR=1;cv.width=3000;cv.height=3852;vw=2000;vh=2568;scale=1.5;dpr=1;cam={x:1000,y:1200};draw(performance.now());const u=cv.toDataURL('image/png');window.CLEAR=0;[cv.width,cv.height,vw,vh,scale,dpr,cam]=o;return u}};route_(); requestAnimationFrame(frame);")
r("cx.drawImage(fog, 0, 0, cv.width, cv.height);","if (!window.CLEAR) cx.drawImage(fog, 0, 0, cv.width, cv.height);")
r("function label(t, x, y, px = 14, col = '#fff') {","function label(t, x, y, px = 14, col = '#fff') { if (window.CLEAR) { const o = scale; scale = .5; window.CLEAR = 0; label(t, x, y, px, col); window.CLEAR = 1; scale = o; return; }")
r("const onScreen = (p, m = 90) =>","const onScreen = (p, m = 90) => window.CLEAR ||")
open(D+'test.html','w').write(s)
sv=subprocess.Popen(['python3','-m','http.server','8159'],cwd=D,stdout=-3,stderr=-3)
try:
  with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=br.new_context(viewport={'width':384,'height':800},device_scale_factor=2,has_touch=True,is_mobile=True,service_workers='block');pg=c.new_page();pg.on('pageerror',lambda e:print('ERR',e));ev=pg.evaluate
    pg.add_init_script("localStorage.setItem('arena.profile',JSON.stringify({name:'Adam',trained:true}))");pg.goto('http://localhost:8159/test.html');pg.wait_for_timeout(2500);ev("document.querySelector('#cover')?.click()");pg.wait_for_timeout(1500);ev("location.hash='army'");pg.wait_for_timeout(1300);pg.click('#start');pg.wait_for_function('T.g&&T.g.t>1',timeout=30000)
    ev("""()=>{const g=T.g;g.teams[0].civ='french';g.teams[1].civ='english';T.fresh();for(const[i,t]of[[0,0],[2,1]]){g.zones[i].owner=t;g.zones[i].progress=1}g.soldiers=g.soldiers.filter(u=>!u.team);g.soldiers[0].x=1700;g.soldiers[0].y=1200;updateVision(g);window.step=()=>{};T.look(1700,1200);T.g.t+=30}""");pg.wait_for_timeout(5000)
    ev("()=>{const g=T.g;g.zones[1].owner=0;g.zones[1].progress=1;g.teams[0].spawnPref=-1;g.soldiers=[];T.look(1000,2200)}");pg.wait_for_timeout(3000)
    open('arena.png','wb').write(base64.b64decode(ev("T.photo()").split(',')[1]))
finally: sv.kill();subprocess.run(['rm',D+'test.html'])
from PIL import Image
i=Image.open('arena.png').convert('RGB');i.save('Arena photo.jpg',quality=92);i.resize((1500,1965)).save('v.png')

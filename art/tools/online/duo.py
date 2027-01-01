import subprocess,json,urllib.request,time,sys
from playwright.sync_api import sync_playwright
D='/home/claude/repo/medieval-arena-app/';s=open(D+'index.html').read()
s=s.replace("const ONLINE = { url: '', key: '' };","const ONLINE = { url: 'http://localhost:8787', key: 'test-key' };")
s=s.replace("route_(); requestAnimationFrame(frame);","window.T={get g(){return g},get net(){return net},get snaps(){return net.snaps.length},look(x,y){cam={x,y};clampCam()},give,tell,hang(){hangUp()},get hold(){return net?.hold},end(w){g.teams[w?0:1].base.hp=1},where(t,k){return center(g,g.teams[t].squads[k])}};route_(); requestAnimationFrame(frame);")
open(D+'test.html','w').write(s);sv=subprocess.Popen(['python3','-m','http.server','8159'],cwd=D,stdout=-3,stderr=-3);mk=subprocess.Popen(['node','mock.js'])
stat=lambda p='':json.load(urllib.request.urlopen('http://localhost:8788/'+p))
try:
  with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-background-timer-throttling','--disable-renderer-backgrounding','--disable-backgrounding-occluded-windows']);P=[];er=[]
    for i,(n,civ,h) in enumerate((('Adam','french','joan'),('Bea','aztec','moctezuma'))):
      c=br.new_context(viewport={'width':384,'height':800},device_scale_factor=1,has_touch=True,is_mobile=True,service_workers='block');pg=c.new_page();pg.on('pageerror',lambda e,i=i:er.append((i,str(e))));pg.on('console',lambda m,i=i:er.append((i,m.text)) if m.type in('warning','error') and '403' not in m.text and 'Failed to load' not in m.text else None)
      pg.add_init_script("localStorage.setItem('arena.profile',JSON.stringify({name:'%s',trained:true,heroes:{%s:'%s'}}))"%(n,civ,h));P.append(pg)
    A,B=P;A.goto('http://localhost:8159/test.html');A.wait_for_timeout(2500);A.evaluate("document.querySelector('#cover')?.click()");A.wait_for_timeout(1400)
    A.click('#pvp');A.wait_for_timeout(1000);A.click('#start');A.wait_for_timeout(1000);A.screenshot(path='a0.png');A.click('#dHost');A.wait_for_timeout(900);code=A.inner_text('#dCode');print('code',code);A.screenshot(path='a1.png')
    # a wrong code, then the invite link
    B.goto('http://localhost:8159/test.html?duel='+code);B.wait_for_timeout(2500);B.evaluate("document.querySelector('#cover')?.click()");B.wait_for_timeout(1500)
    for _ in range(3):B.click('#civs [data-by="1"]');B.wait_for_timeout(500)
    print('B civ',B.evaluate("document.querySelector('#bonus').textContent"));B.click('#start');B.wait_for_timeout(1000);print('prefilled',B.input_value('#dIn'));B.fill('#dIn','qqqqq');B.click('#dJoin');B.wait_for_timeout(10500);print('wrong code:',B.inner_text('#dMsg'));B.fill('#dIn',code.lower());B.screenshot(path='b0.png');B.click('#dJoin')
    B.wait_for_function('T.g',timeout=8000);B.wait_for_timeout(1200);A.screenshot(path='a2.png');B.screenshot(path='b2.png')
    A.wait_for_function('T.g.t>1',timeout=15000);B.wait_for_function('T.g.t>1',timeout=15000);print('clocks',A.evaluate('T.g.t'),B.evaluate('T.g.t'));print('sides',A.evaluate("T.g.teams.map(t=>t.civ+'/'+t.hero.id)"),B.evaluate("T.g.teams.map(t=>t.civ+'/'+t.hero.id)"))
    # mirrored orders from both
    for pg in P:pg.evaluate("()=>{T.give({type:'march',then:'advance',squads:[0,1,2],x:1000,y:1210})}")
    q=stat();t0=time.time();A.wait_for_timeout(9000);e=stat();print('messages per second %.1f, KB per second %.1f'%((e['n']-q['n'])/(time.time()-t0),(e['bytes']-q['bytes'])/1024/(time.time()-t0)))
    a=A.evaluate("()=>[0,1,2].map(k=>{const c=T.where(1,k);return c&&[2000-c.x,2400-c.y].map(Math.round)})");b=B.evaluate("()=>[0,1,2].map(k=>{const c=T.where(0,k);return c&&[c.x,c.y].map(Math.round)})");print('B squads on A (turned)',a,'on B',b)
    print('gap in time',A.evaluate('T.g.t')-B.evaluate('T.g.t'))
    for pg in P:pg.evaluate("T.look(1000,1250)")
    A.wait_for_timeout(7000);A.screenshot(path='a3.png');B.screenshot(path='b3.png')
    # smoothness on the second phone
    print('B jumps',B.evaluate("""()=>new Promise(ok=>{let last=new Map(),n=0,worst=0,f=0,back=0,t=T.g.t;const go=()=>{for(const u of T.g.soldiers){const p=last.get(u.id);if(p){const d=Math.hypot(u.x-p[0],u.y-p[1]);worst=Math.max(worst,d);if(d>12)n++}last.set(u.id,[u.x,u.y])}if(T.g.t<t)back++;t=T.g.t;if(++f<180)requestAnimationFrame(go);else ok({frames:f,over12:n,worst:Math.round(worst),clockBack:back})};go()})"""))
    print('zones',A.evaluate("T.g.zones.map(z=>z.owner)"),B.evaluate("T.g.zones.map(z=>z.owner)"),'hp',A.evaluate("T.g.teams.map(t=>Math.round(t.base.hp))"),B.evaluate("T.g.teams.map(t=>Math.round(t.base.hp))"))
    # cut the line for both
    stat('cut');A.wait_for_timeout(2600);print('after a cut: hold',A.evaluate('T.hold'),B.evaluate('T.hold'));A.wait_for_timeout(4500);ta=B.evaluate('T.g.t');B.wait_for_timeout(1500);print('moving again',B.evaluate('T.g.t')-ta,'hold',A.evaluate('T.hold'),B.evaluate('T.hold'))
    # pause button does not stop it
    A.click('#clock');A.wait_for_timeout(900);A.screenshot(path='a4.png');t1=A.evaluate('T.g.t');A.wait_for_timeout(1000);print('menu open, battle moved',A.evaluate('T.g.t')-t1);A.click('#resume')
    # hero, respawn, next from B
    print('B hero now',B.evaluate("T.give({type:'hero'})"),'next',B.evaluate("T.give({type:'next',squad:0,unit:'archer'})"));B.wait_for_timeout(900);print('A knows next',A.evaluate("T.g.teams[1].squads[0].next"),'B shows',B.evaluate("T.g.teams[0].squads[0].next"))
    A.evaluate("T.g.teams[1].hero.readyAt=0");B.wait_for_timeout(700);print('B hero ready',B.evaluate("T.give({type:'hero'})"));B.wait_for_timeout(900);print('A sees it used',A.evaluate("T.g.teams[1].hero.uses"),'B until',B.evaluate("T.g.teams[0].hero.until-T.g.t"))
    # the battle ends
    A.evaluate("()=>{T.g.teams[1].base.hp=0}");A.wait_for_timeout(3000);print('results',A.inner_text('#rTitle'),'/',B.inner_text('#rTitle'));print(A.inner_text('#rText'));print(B.inner_text('#rText'));A.screenshot(path='a5.png');B.screenshot(path='b5.png')
    A.click('#again');A.wait_for_timeout(900);print('buttons',A.inner_text('#again'),'|',B.inner_text('#again'));B.click('#again');A.wait_for_function('T.g&&!T.g.over&&T.g.t>.5',timeout=15000);B.wait_for_function('T.g&&!T.g.over&&T.g.t>.5',timeout=15000);print('rematch running',A.evaluate('T.g.t'),B.evaluate('T.g.t'))
    B.evaluate("document.querySelector('#quit').click()");A.wait_for_timeout(2500);print('B left:',A.inner_text('#rTitle'),A.inner_text('#rText'));print('stats',A.evaluate("JSON.parse(localStorage.getItem('arena.profile')).games.map(x=>[x.mode,x.r])"))
    print('errors',er)
finally: sv.kill();mk.kill();subprocess.run(['rm',D+'test.html'])

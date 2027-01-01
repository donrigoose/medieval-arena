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
    for i,(n,civ,h) in enumerate((('Adam',sys.argv[1],sys.argv[2]),('Bea',sys.argv[3],sys.argv[4]))):
      c=br.new_context(viewport={'width':384,'height':800},device_scale_factor=1,has_touch=True,is_mobile=True,service_workers='block');pg=c.new_page();pg.on('pageerror',lambda e,i=i:er.append((i,(e.stack or str(e))[:300])));pg.on('console',lambda m,i=i:er.append((i,m.text)) if m.type in('warning','error') and '403' not in m.text and 'Failed to load' not in m.text else None)
      pg.add_init_script("localStorage.setItem('arena.profile',JSON.stringify({name:'%s',trained:true,heroes:{%s:'%s'}}))"%(n,civ,h));P.append(pg)
    A,B=P;A.goto('http://localhost:8159/test.html');A.wait_for_timeout(2500);A.evaluate("document.querySelector('#cover')?.click()");A.wait_for_timeout(1400)
    A.click('#pvp');A.wait_for_timeout(1000);[(A.click('#civs [data-by="1"]'),A.wait_for_timeout(500)) for _ in range(int(sys.argv[5]))];A.click('#start');A.wait_for_timeout(1000);A.screenshot(path='a0.png');A.click('#dHost');A.wait_for_timeout(900);code=A.inner_text('#dCode');print('code',code);A.screenshot(path='a1.png')
    # a wrong code, then the invite link
    B.goto('http://localhost:8159/test.html?duel='+code);B.wait_for_timeout(2500);B.evaluate("document.querySelector('#cover')?.click()");B.wait_for_timeout(1500)
    for _ in range(int(sys.argv[6])):B.click('#civs [data-by="1"]');B.wait_for_timeout(500)
    print('B civ',B.evaluate("document.querySelector('#bonus').textContent"));B.click('#start');B.wait_for_timeout(1000);print('prefilled',B.input_value('#dIn'));B.fill('#dIn',code.lower());B.screenshot(path='b0.png');B.click('#dJoin')
    B.wait_for_function('T.g',timeout=8000);B.wait_for_timeout(1200);A.screenshot(path='a2.png');B.screenshot(path='b2.png')
    A.wait_for_function('T.g.t>1',timeout=15000);B.wait_for_function('T.g.t>1',timeout=15000);print('clocks',A.evaluate('T.g.t'),B.evaluate('T.g.t'));print('sides',A.evaluate("T.g.teams.map(t=>t.civ+'/'+t.hero.id)"),B.evaluate("T.g.teams.map(t=>t.civ+'/'+t.hero.id)"))
    for pg in P:pg.evaluate("""()=>{let T0=0;const go=()=>{const g=T.g;if(!g||g.over)return;if(g.t>T0){T0=g.t+2.5+Math.random()*2;const up=g.teams[0].squads.filter(s=>s.state==='alive').map(s=>s.k);if(up.length){const r=Math.random(),own=g.zones.filter(z=>z.owner===0).length;if(own>=2&&r<.6)T.give({type:'march',then:'advance',squads:up,x:1000,y:190});else if(r<.7){const z=g.zones.filter(z=>z.owner!==0);const q=z[Math.floor(Math.random()*z.length)]||g.zones[1];T.give({type:'march',then:'advance',squads:up,x:q.x,y:q.y})}else for(const k of up){const q=g.zones[Math.floor(Math.random()*3)];T.give({type:'advance',squad:k,x:q.x,y:q.y})}}const h=g.teams[0].hero;if(h&&g.t>h.readyAt)for(const q of [g.zones[1],...g.zones,g.teams[0].base])if(T.give({type:'hero',x:q.x+(Math.random()-.5)*300,y:q.y+170}))break;}requestAnimationFrame(go)};go()}""")
    q=stat();t0=time.time();bad=[];mx=0
    for n in range(75):
      A.wait_for_timeout(4000)
      if n%3==0:
        for pg in P:pg.evaluate("()=>{const u=T.g.soldiers.filter(u=>!u.team);if(u.length)T.look(u[0].x,u[0].y)}")
      if n in(11,22):A.wait_for_timeout(300);A.screenshot(path=f'f{n}a.png');B.screenshot(path=f'f{n}b.png')
      x=A.evaluate("()=>({t:T.g.t,over:!!T.g.over,z:T.g.zones.map(z=>z.owner),hp:T.g.teams.map(t=>Math.round(t.base.hp)),k:T.g.teams.map(t=>t.killed),n:T.g.soldiers.filter(u=>u.team).length,keep:T.g.teams.map(t=>!!t.keep),u:T.g.teams.map(t=>t.hero.uses)})");y=B.evaluate("()=>({t:T.g.t,over:!!T.g.over,z:T.g.zones.map(z=>z.owner),hp:T.g.teams.map(t=>Math.round(t.base.hp)),k:T.g.teams.map(t=>t.killed),n:T.g.soldiers.filter(u=>!u.team).length,keep:T.g.teams.map(t=>!!t.keep)})")
      w=[None if o is None else 1-o for o in y['z']][::-1]
      if x['z']!=w:bad.append((round(x['t']),x['z'],w))
      if abs(x['n']-y['n'])>3:bad.append(('men',round(x['t']),x['n'],y['n']))
      if n%10==0 or x['over']:print(round(x['t']),round(y['t']),x['z'],x['hp'],y['hp'][::-1],x['k'],y['k'][::-1],'men',x['n'],y['n'],x['u'])
      if x['over'] and y['over']:break
    e=stat();d=time.time()-t0;print('sent per second %.1f, KB/s %.1f, total MB %.2f'%((e['n']-q['n'])/d,(e['bytes']-q['bytes'])/1024/d,(e['bytes']-q['bytes'])/1048576));print('brief differences',bad[:6]);A.wait_for_timeout(2500);print(A.inner_text('#rTitle'),'/',B.inner_text('#rTitle'));print(A.inner_text('#rText').replace(chr(10),''));print(B.inner_text('#rText').replace(chr(10),''));L=[x for x in er if 'Audio' not in x[1] and 'Service' not in x[1]];print('errors',len(L),L[:2])
finally: sv.kill();mk.kill();subprocess.run(['rm',D+'test.html'])

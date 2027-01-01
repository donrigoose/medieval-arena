const {WebSocketServer}=require('/opt/npm-tools/node_modules/ws');const wss=new WebSocketServer({port:8787});const rooms=new Map();let n=0,bytes=0,drop=false;
wss.on('connection',(ws,req)=>{const u=new URL(req.url,'http://x');if(u.pathname!=='/realtime/v1/websocket'||u.searchParams.get('apikey')!=='test-key'){ws.close();return}ws.last=0;
 ws.on('message',raw=>{const m=JSON.parse(raw);const say=(e,p,t=m.topic,r=m.ref)=>ws.send(JSON.stringify({topic:t,event:e,payload:p,ref:r}));
  if(m.event==='phx_join'){if(!m.topic.startsWith('realtime:')||!m.payload.config)return say('phx_reply',{status:'error',response:{reason:'bad'}});(rooms.get(m.topic)||rooms.set(m.topic,new Set()).get(m.topic)).add(ws);say('phx_reply',{status:'ok',response:{postgres_changes:[]}})}
  else if(m.event==='heartbeat')say('phx_reply',{status:'ok',response:{}},'phoenix');
  else if(m.event==='broadcast'){const R=rooms.get(m.topic);if(!R||!R.has(ws))return;n++;bytes+=raw.length;for(const o of R)if(o!==ws){const due=Math.max(o.last+1,Date.now()+60+Math.random()*90);o.last=due;setTimeout(()=>o.readyState===1&&o.send(JSON.stringify({topic:m.topic,event:'broadcast',payload:m.payload,ref:null})),due-Date.now())}}
  else if(m.event==='phx_leave'){rooms.get(m.topic)?.delete(ws)}});
 ws.on('close',()=>{for(const R of rooms.values())R.delete(ws)})});
require('http').createServer((q,r)=>{if(q.url==='/cut'){for(const c of wss.clients)c.terminate()}r.end(JSON.stringify({n,bytes}))}).listen(8788);

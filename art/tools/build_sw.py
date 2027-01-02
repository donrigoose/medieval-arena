# Writes medieval-arena-app/sw.js. Run it after every change to the app, or players keep the version they have.
import hashlib,json,os,re
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../medieval-arena-app')
files={}
for d,_,fs in os.walk(A):
    for f in fs:
        p=os.path.relpath(os.path.join(d,f),A).replace(os.sep,'/')
        if p in('sw.js','test.html') or p.endswith('.txt'):continue
        files[p]=hashlib.sha256(open(os.path.join(d,f),'rb').read()).hexdigest()[:20]
version=re.search(r'Version \d+',open(os.path.join(A,'index.html'),encoding='utf8').read())[0]
js='''// Made by art/tools/build_sw.py. Do not edit by hand.
// The whole game is kept on the phone and opens from there at once. A new version downloads in the background, only the files that changed.
const VERSION = '%s', FILES = %s;
const LATER = /^(sounds\\/music[^1]|book-|campaign\\/|manifest)/, STORE = 'vanward', at = f => new URL(f, self.registration.scope).href, key = f => at(f) + '?h=' + FILES[f];
const isRight = async (r, f) => r.ok && [...new Uint8Array(await crypto.subtle.digest('SHA-256', await r.clone().arrayBuffer()))].map(b => b.toString(16).padStart(2, '0')).join('').startsWith(FILES[f]);
async function get(f) { // the exact file this version was made with, or nothing
  const store = await caches.open(STORE); let r = await fetch(at(f)); if (!await isRight(r, f)) r = await fetch(key(f), { cache: 'reload' });
  if (!await isRight(r, f)) throw Error('Not ready yet: ' + f); await store.put(key(f), r.clone()); return r;
}
self.addEventListener('install', e => e.waitUntil((async () => {
  const store = await caches.open(STORE), todo = []; for (const f in FILES) if (!LATER.test(f) && !await store.match(key(f))) todo.push(f);
  await Promise.all([1, 2, 3, 4].map(async () => { while (todo.length) await get(todo.shift()); })); await self.skipWaiting();
})()));
self.addEventListener('activate', e => e.waitUntil((async () => {
  const store = await caches.open(STORE), keep = new Set(Object.keys(FILES).map(key)); for (const q of await store.keys()) if (!keep.has(q.url)) await store.delete(q);
  for (const n of await caches.keys()) if (n !== STORE) await caches.delete(n); await self.clients.claim();
})()));
self.addEventListener('message', e => e.source.postMessage({ version: VERSION }));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || !e.request.url.startsWith(self.registration.scope)) return;
  const f = decodeURIComponent(new URL(e.request.url).pathname.slice(new URL(self.registration.scope).pathname.length)) || 'index.html'; if (!(f in FILES)) return;
  e.respondWith((async () => (await (await caches.open(STORE)).match(key(f))) || get(f).catch(() => fetch(e.request)))());
});
'''%(version,json.dumps(files,indent=1,sort_keys=True))
open(os.path.join(A,'sw.js'),'w',encoding='utf8').write(js);print(version,len(files),'files')

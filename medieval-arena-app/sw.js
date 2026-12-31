// Made by art/tools/build_sw.py. Do not edit by hand.
// The whole game is kept on the phone and opens from there at once. A new version downloads in the background, only the files that changed.
const VERSION = 'Version 49', FILES = {
 "battlefield.webp": "eb54ad66d76ce42a0aae",
 "book-192.png": "c0486a13b8f4bd6a3100",
 "book-512.png": "7ff52a6e05f90d9d381e",
 "book-maskable.png": "a334eb5de13fd496e9bf",
 "fonts/alegreya.woff2": "02ba4b7bdece73d8b538",
 "fonts/grenze.woff2": "4eb109fcd4f4ac235258",
 "fonts/sans-500.woff2": "11b7c3f477fac7d8bccb",
 "fonts/sans-700.woff2": "c5d2dd2060e0de5ad849",
 "fonts/sans-800.woff2": "33d7b4b14c24dc44e833",
 "index.html": "40cf70569c7d5d1b3259",
 "manifest.webmanifest": "d0bb0ed69e2376cb9cef",
 "sounds/battle3.mp3": "ebe19248256dfce9f1b9",
 "sounds/count1.mp3": "636c96d2e9b87eb98e5b",
 "sounds/hit-archer1a.mp3": "f2363666bb72d80b2b42",
 "sounds/hit-archer1b.mp3": "9a1fc03b5ab7ebcb9e30",
 "sounds/hit-archer1c.mp3": "5481b4bf9f94e1c1afe0",
 "sounds/hit-archer1d.mp3": "b7c9f83819cb526afb42",
 "sounds/hit-archer1e.mp3": "812410b4637ca706cac0",
 "sounds/hit-falla.mp3": "745f11e7ca9ede09b6a6",
 "sounds/hit-fallb.mp3": "bc077c967c17b0c76e89",
 "sounds/hit-fallc.mp3": "96b5a5eb3dddbe1e9903",
 "sounds/hit-falld.mp3": "a9f477f39965b9c0160e",
 "sounds/hit-falle.mp3": "cf19d9326e6ae3b268cb",
 "sounds/hit-knight2a.mp3": "238967f29ec192a2d425",
 "sounds/hit-knight2b.mp3": "55f0cad32e8cfd2bf77a",
 "sounds/hit-knight2c.mp3": "4e10ca35bc641554f396",
 "sounds/hit-knight2d.mp3": "d07568f289872bce8ac1",
 "sounds/hit-knight2e.mp3": "5e3de39724fe963df87f",
 "sounds/hit-spear1a.mp3": "288340552be92aaef55f",
 "sounds/hit-spear1b.mp3": "a2af8db8722dbb507185",
 "sounds/hit-spear1c.mp3": "52af740ce44e1af826c0",
 "sounds/hit-spear1d.mp3": "dee7249e53ea8bceaf3e",
 "sounds/hit-spear1e.mp3": "3937d505afcfd69f6dc1",
 "sounds/loss1.mp3": "a09a08dec4c90908c889",
 "sounds/music1.mp3": "457b723b21673be9d50f",
 "sounds/music3.mp3": "391402f44952d55e1c66",
 "sounds/music4.mp3": "f4160c89596cce2a7f68",
 "sounds/music5.mp3": "1f20860cbcf4e8da583f",
 "sounds/music6.mp3": "51afd98c43d3604ff002",
 "sounds/music7.mp3": "e5a48e8355a72b0de162",
 "sounds/start1.mp3": "f5ffda6245c4e7b1c7e3",
 "sounds/sudden.mp3": "9204aaa3dde749f7b226",
 "sounds/sudden2.mp3": "c71dfbf3adab8997d34d",
 "sounds/win2.mp3": "fa4b40288902fda04ddb",
 "units/aztec-archer.webp": "67c465f28c2be91d817c",
 "units/aztec-cards.webp": "01e8cd48c17a68f35bf1",
 "units/aztec-icons.webp": "899e5ea0cfe7f57c1688",
 "units/aztec-knight.webp": "4ed68ecbddd3178a6afd",
 "units/aztec-spear.webp": "8f8110761c7daef2d434",
 "units/back-aztec.webp": "1b72efb86722279eb194",
 "units/back-english.webp": "c94d4652e44750084272",
 "units/back-french.webp": "c0378656e751b3de1743",
 "units/back-scottish.webp": "52a2db94a8c3a89abc3b",
 "units/battle.webp": "fc7ee7cfdb2bc1448ccb",
 "units/cover-frame.webp": "9824cec6975270117ade",
 "units/cover-medal.webp": "9d4865fc157728bf4a24",
 "units/english-archer.webp": "0cc9b840c155d5395510",
 "units/english-cards.webp": "e6f12490e514e621aa4b",
 "units/english-knight.webp": "096da0f4b47f4ca463a2",
 "units/english-spear.webp": "e77c00ad911ce35925e2",
 "units/flag-aztec.webp": "72c4a6d216988a0ff720",
 "units/flag-ming.webp": "1d0dcd3156d6427080a1",
 "units/flag-mongol.webp": "f3fc9b2c5fbb434c47af",
 "units/flag-ottoman.webp": "1babce0b0267488a7d2d",
 "units/flag-spanish.webp": "30e319b6e95ec014522a",
 "units/flags.webp": "2d84e09f41d49b4f7999",
 "units/french-archer.webp": "bc84efb499274582fc5b",
 "units/french-cards.webp": "bfedab553ede1e25a583",
 "units/french-knight.webp": "fdd178c798f37e814e59",
 "units/french-spear.webp": "e084ab722207f1889eb5",
 "units/hero-agnes.webp": "fd5f33547b2d1eb41c14",
 "units/hero-bruce.webp": "71d7136d3a42c5c12c64",
 "units/hero-charles.webp": "d613340d320dc6effb26",
 "units/hero-douglas.webp": "a6b29e2f5add9217f0f5",
 "units/hero-edward.webp": "e122d086162e1c449e0a",
 "units/hero-guesclin.webp": "0c1fc7080185a7847577",
 "units/hero-joan.webp": "f1c870691cfdfdb95cb9",
 "units/hero-prince.webp": "f83005470a6f4c8f952f",
 "units/hero-william.webp": "8bf09703b4851b7625f8",
 "units/icons.webp": "865d7e998f6f48f0dcc1",
 "units/init-agnes.webp": "682debcda13f48e9dc4d",
 "units/init-blue.webp": "e5a6f7b50caf1bb9218d",
 "units/init-bruce.webp": "0c3593d242fa91b9d89f",
 "units/init-charles.webp": "9932297893d32e69ab20",
 "units/init-douglas.webp": "8e1aef9411cdc6e5a19a",
 "units/init-edward.webp": "2b8d52006df137a2cb1b",
 "units/init-guesclin.webp": "98a3a6f60b7fb5a21518",
 "units/init-joan.webp": "d6fcbe3e18e6796d499a",
 "units/init-prince.webp": "6c6a166e33a0c0f550eb",
 "units/init-red.webp": "5766294668521f58ef61",
 "units/init-william.webp": "509850151878e9b880b6",
 "units/leather.webp": "a1a435336b55a561159c",
 "units/parchment.webp": "3af4d6dc194dfb4e1ba3",
 "units/props.webp": "735912adf03fe36a605a",
 "units/scottish-archer.webp": "8c7b5905044693b59ed6",
 "units/scottish-cards.webp": "814e1cb7c1f8484dbdae",
 "units/scottish-knight.webp": "6989aa53634177906a58",
 "units/scottish-spear.webp": "5c449fcb3c1d5b51cf2a",
 "units/towers.webp": "43c7451da99bc3b40291",
 "units/vinebar.webp": "a51af1ba74a1b4b3ad51"
};
const LATER = /^(sounds\/music[^1]|book-|manifest)/, STORE = 'vanward', at = f => new URL(f, self.registration.scope).href, key = f => at(f) + '?h=' + FILES[f];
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

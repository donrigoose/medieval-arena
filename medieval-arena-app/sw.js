// Always try the newest version first. Use the saved copy only when offline.
const SAVED = 'arena';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || !e.request.url.startsWith('http')) return;
  const mine = e.request.url.startsWith(self.registration.scope);
  e.respondWith(fetch(e.request.url, mine ? { cache: 'no-cache' } : { mode: e.request.mode === 'navigate' ? 'cors' : e.request.mode, credentials: 'omit' })
    .then(r => { if (r.ok || r.type === 'opaque') { const copy = r.clone(); e.waitUntil(caches.open(SAVED).then(c => c.put(e.request.url, copy))); } return r; })
    .catch(async () => (await caches.match(e.request.url)) || Response.error()));
});

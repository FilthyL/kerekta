// Network first, so updates arrive at once; the cache keeps the dragon reachable offline.
const CACHE = 'pocket-dragon-1';
const FILES = ['./', 'art.js', 'manifest.webmanifest', 'fonts/nunito-600.woff2', 'fonts/nunito-800.woff2', 'fonts/pixelify-700.woff2', 'icons/icon-192.png', 'icons/icon-512.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || !e.request.url.startsWith(self.registration.scope)) return;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(e.request, copy))); }
    return r;
  }).catch(() => caches.match(e.request, { ignoreSearch: true })));
});

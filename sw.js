// Desa l'app i la llista d'episodis perquè s'obri sense connexió (l'àudio es carrega de 3Cat o de les descàrregues).
// Canvia CACHE a cada publicació: així el mòbil detecta la versió nova i l'app es recarrega sola.
const CACHE = 'bunquer-v7';
const FILES = ['./', 'index.html', 'episodes.json', 'sections.json', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE)
    .then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' }))))
    .then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('bunquer-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return; // àudio, imatges i fonts: directe a la xarxa
  // primer la xarxa saltant-se la memòria cau HTTP (GitHub Pages la guarda 10 min); sense connexió, la còpia desada
  e.respondWith(
    fetch(url.href, { cache: 'no-cache' }).then(r => {
      if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
      return r;
    }).catch(() => caches.match(e.request, { ignoreSearch: true }))
  );
});

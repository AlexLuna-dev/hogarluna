/* Service worker de Calendario de cultivo. Sube CACHE_NAME cuando cambie index.html. */
const CACHE_NAME = 'hogar-calendario-v1';
const PRECACHE = ['./', 'index.html', 'manifest.json', 'icons/icon-192.png', 'icons/icon-512.png'];
const EXTERNOS = ['fonts.googleapis.com', 'fonts.gstatic.com', 'cdnjs.cloudflare.com'];
self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CACHE_NAME).then(function (c) { return c.addAll(PRECACHE); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf('hogar-calendario-') === 0 && k !== CACHE_NAME; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  var propio = url.origin === location.origin;
  var externo = EXTERNOS.indexOf(url.hostname) > -1;
  if (!propio && !externo) return;             // datos en vivo (InfluxDB, MQTT) nunca se guardan
  if (externo) {                                // librerías y fuentes: cache primero, se actualiza al fondo
    e.respondWith(caches.open(CACHE_NAME).then(function (c) {
      return c.match(req).then(function (hit) {
        var red = fetch(req).then(function (r) { if (r && (r.ok || r.type === 'opaque')) c.put(req, r.clone()); return r; }).catch(function () { return hit; });
        return hit || red;
      });
    }));
    return;
  }
  // Archivos propios: red primero (para ver siempre la versión nueva) y cache si no hay conexión.
  e.respondWith(fetch(req).then(function (r) {
    if (r && r.ok) { var copia = r.clone(); caches.open(CACHE_NAME).then(function (c) { c.put(req, copia); }); }
    return r;
  }).catch(function () { return caches.match(req).then(function (hit) { return hit || (req.mode === 'navigate' ? caches.match('index.html') : undefined); }); }));
});

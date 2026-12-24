// Offline-Speicher für die App selbst (Seite, Schrift, Symbole). Erzeugt von zeichen/build/offline.py.
// Die Tondateien verwaltet offline.js in einem eigenen Speicher, damit ein App-Update sie nicht neu lädt.
const APP = "zeichen-", CACHE = APP + "6ffd0be4";
const DATEIEN = ["./", "index.html", "app.css", "app.js", "offline.js", "manifest.json", "fonts/shs-300.woff2", "fonts/shs-400.woff2", "fonts/shs-700.woff2", "fonts/zitat.woff2", "icon-180.png", "icon-192.png", "icon-512.png"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(DATEIEN.map(d => new Request(d, { cache: "reload" })))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => { // nur eigene alte Stände löschen: alle Apps teilen sich denselben Speicher
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith(APP) && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url), ort = self.registration.scope;
  if (e.request.method !== "GET" || !u.href.startsWith(ort) || u.href.startsWith(ort + "a/")) return;
  e.respondWith(caches.open(CACHE).then(c => c.match(e.request, { ignoreSearch: true })).then(r => r || fetch(e.request)));
});

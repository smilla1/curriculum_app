// Offline-Speicher. Erzeugt von build/build.py. App-Dateien fest, Ton und Bilder beim ersten Gebrauch (oder per „Offline laden“).
const APP = "yunkai-", CACHE = APP + "42ac09a7", MEDIEN = "medien-yunkai";
const DATEIEN = ["./","index.html","app.css","app.js","himmel.js","sicherung.js","insel.js","lebendaten.js","leben.js","welt.js","zeichen.js","daten.js","manifest.json","icon-180.png","icon-192.png","icon-512.png","fonts/shs-300.woff2","fonts/shs-400.woff2","fonts/shs-700.woff2","fonts/hand.woff2","fonts/notiz.woff2"];
self.addEventListener("install", e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(DATEIEN.map(d => new Request(d, { cache: "reload" })))).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith(APP) && k !== CACHE).map(k => caches.delete(k)))) // Clips mit alter Aufnahmenummer räumen
  .then(() => caches.open(MEDIEN)).then(c => c.keys().then(rs => Promise.all(rs.filter(r => r.url.startsWith(self.registration.scope + "a/") && !r.url.endsWith("?v=2")).map(r => c.delete(r))))).catch(() => {}).then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url), hier = self.registration.scope, bilder = new URL("../wolken/b/", hier).href;
  if (e.request.method !== "GET") return;
  if (u.href.startsWith(bilder) || u.href.startsWith(hier + "a/") || u.href.startsWith(hier + "insel/")) {
    if (e.request.headers.get("range")) return; // Ton holt die App selbst per fetch, ohne Teilanfragen
    e.respondWith(caches.open(MEDIEN).then(c => c.match(u.href).then(r => r || fetch(e.request).then(n => { if (n.ok) c.put(u.href, n.clone()).catch(() => {}); return n; }))));
  } else if (u.href.startsWith(hier)) e.respondWith(caches.open(CACHE).then(c => c.match(e.request, { ignoreSearch: true })).then(r => r || fetch(e.request)));
});

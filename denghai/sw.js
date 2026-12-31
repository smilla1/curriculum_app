// Offline-Speicher. Erzeugt von build/build.py. Wortliste und Ton gehören der Yúnkāi-App (../yunkai), Ton wird beim ersten Gebrauch behalten.
const APP = "denghai-", CACHE = APP + "f9482107", MEDIEN = "medien-yunkai";
const DATEIEN = ["./", "index.html", "app.css", "app.js", "see.js", "klang.js", "../yunkai/daten.js", "../yunkai/sicherung.js", "manifest.json", "icon-180.png", "icon-192.png", "icon-512.png", "fonts/serif-400.woff2", "fonts/serif-700.woff2", "../yunkai/fonts/hand.woff2", "../yunkai/fonts/notiz.woff2"];
self.addEventListener("install", e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(DATEIEN.map(d => new Request(d, { cache: "reload" })))).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith(APP) && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url), hier = self.registration.scope, nachbar = new URL("../yunkai/", hier).href;
  if (e.request.method !== "GET" || e.request.headers.get("range")) return;
  if (u.href.startsWith(nachbar + "a/")) e.respondWith(caches.open(MEDIEN).then(c => c.match(u.href).then(r => r || fetch(e.request).then(n => { if (n.ok) c.put(u.href, n.clone()).catch(() => {}); return n; }))));
  else if (u.href.startsWith(hier) || u.href === nachbar + "daten.js" || u.href.startsWith(nachbar + "fonts/")) e.respondWith(caches.open(CACHE).then(c => c.match(e.request, { ignoreSearch: true })).then(r => r || fetch(e.request)));
});

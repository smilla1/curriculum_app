// Offline-Speicher für die App selbst (Seite, Schrift, Symbole). Erzeugt von zeichen/build/offline.py.
// Die Tondateien verwaltet offline.js in einem eigenen Speicher, damit ein App-Update sie nicht neu lädt.
const APP = "wolken-", CACHE = APP + "56462c3e";
const DATEIEN = ["./", "index.html", "app.css", "app.js", "offline.js", "manifest.json", "en.html", "manifest-en.json", "english.html", "manifest-english.json", "insel.html", "fonts/hand.woff2", "fonts/ipa.woff2", "fonts/notiz.woff2", "fonts/shs-300.woff2", "fonts/shs-400.woff2", "fonts/shs-700.woff2", "fonts/zitat.woff2", "icon-180.png", "icon-192.png", "icon-512.png"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(DATEIEN.map(d => new Request(d, { cache: "reload" })))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => { // nur eigene alte Stände löschen: alle Apps teilen sich denselben Speicher
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith(APP) && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url), ort = self.registration.scope, insel = new URL("../yunkai/insel/", ort).href; // insel: Bilder der Wolkeninsel (Wortwolken)
  if (e.request.method !== "GET" || !u.href.startsWith(ort) && !u.href.startsWith(insel) || u.href.startsWith(ort + "a/")) return;
  if (u.href.startsWith(ort + "b/") || u.href.startsWith(insel)) { // Bilder: vom Gerät, sonst aus dem Netz und dann behalten
    e.respondWith(caches.open("ton-" + APP.slice(0, -1)).then(c => c.match(e.request).then(r => r || fetch(e.request).then(n => {
      if (n.ok) c.put(e.request, n.clone()).catch(() => {});
      return n;
    }))));
    return;
  }
  e.respondWith(caches.open(CACHE).then(c => c.match(e.request, { ignoreSearch: true })).then(r => r || fetch(e.request)));
});

// Offline-Cache für die Lehrbuch-App. Wird von build_app.py erzeugt.
const CACHE = "lehrbuch-{{VERSION}}";
const DATEIEN = {{DATEIEN}};
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.keys().then(da => {
    const hat = new Set(da.map(r => r.url)); // nach Abbruch oder bei gleichem Stand nur Fehlendes laden
    return c.addAll(DATEIEN.filter(d => !hat.has(new URL(d, self.location).href)));
  })).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("lehrbuch-") && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  // Audio: Range-Anfragen aus dem Cache bedienen (Safari braucht 206 zum Spulen)
  const range = e.request.headers.get("range");
  e.respondWith(caches.match(e.request, {ignoreSearch: true}).then(async r => {
    if (!r) return fetch(e.request);
    if (!range) return r;
    const buf = await r.arrayBuffer();
    const m = /bytes=(\d*)-(\d*)/.exec(range);
    const start = m && m[1] ? +m[1] : 0, end = m && m[2] ? +m[2] : buf.byteLength - 1;
    return new Response(buf.slice(start, end + 1), {status: 206, headers: {
      "Content-Type": r.headers.get("Content-Type") || "audio/mpeg",
      "Content-Range": `bytes ${start}-${end}/${buf.byteLength}`,
      "Content-Length": String(end - start + 1), "Accept-Ranges": "bytes"}});
  }));
});

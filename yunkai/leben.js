/* Leben auf der Insel: Schleifen je Stück, Tag und Nacht nach Uhrzeit, Bewohner. welt.js ruft bild(), nach() und licht() auf.
   Gerechnet wird nur, was im Bild ist; bei „Bewegung reduzieren“ steht alles still. */
"use strict";
window.LEBEN = (() => {
  const D = window.LEBENDATEN, GB = 384, GH = 535, bilder = {}, stuecke = {}, API = { stunde: null, wer: null, daten: D };
  const quelle = API.quelle = n => window.LEBENBILD ? LEBENBILD[n] : `insel/leben/${n}.webp`, hole = n => { let b = bilder[n]; if (!b) { b = bilder[n] = new Image(); b.onerror = () => delete bilder[n]; b.src = quelle(n); } return b; }, da = b => b.complete && b.naturalWidth;
  const helle = {}, lampen = n => { // Lichtbild auf Schwarz: Helligkeit wird Deckkraft, sonst stünden am Himmel schwarze Kästen
    if (helle[n]) return helle[n]; const b = hole(n); if (!da(b)) return null; const c = leinwand(b.naturalWidth, b.naturalHeight), x = c.getContext("2d", { willReadFrequently: true }); x.drawImage(b, 0, 0); const q = x.getImageData(0, 0, c.width, c.height), p = q.data;
    for (let i = 0; i < p.length; i += 4) { const m = Math.max(p[i], p[i + 1], p[i + 2]); if (m < 8) { p[i + 3] = 0; continue; } p[i] = p[i] * 255 / m; p[i + 1] = p[i + 1] * 255 / m; p[i + 2] = p[i + 2] * 255 / m; p[i + 3] = m; } x.putImageData(q, 0, 0); const f = leinwand(c.width, c.height); f.getContext("2d").drawImage(c, 0, 0); return helle[n] = f; };
  // Punkte im Bild (Bildpunkte): Schornstein, Lampe, Fußpunkt des Bewohners
  const ORTE = { wohnung: { rauch: [245, 146], fuss: [222, 424] }, innenstadt: { fuss: [192, 430] }, schiff: { lampe: [192, 143], az: 18, fuss: [192, 424] }, spiele: { fuss: [112, 404] }, tiere: { fuss: [118, 416] } };

  /* ---------- Tageszeit ---------- */
  const TAG = [[0, 44, 58, 124, 1], [5, 50, 64, 130, 1], [6.5, 168, 138, 158, .6], [8, 255, 232, 214, 0], [10, 255, 255, 255, 0], [15.5, 255, 255, 255, 0], [17.3, 255, 218, 176, .15], [18.7, 226, 146, 126, .75], [20, 124, 98, 158, 1], [21.5, 48, 62, 128, 1], [24, 44, 58, 124, 1]];
  const stunde = API.uhr = () => { if (API.stunde != null) return API.stunde; const d = new Date(); return d.getHours() + d.getMinutes() / 60; };
  const lage = API.lage = () => { const h = stunde(); let i = 1; while (TAG[i][0] < h) i++; const a = TAG[i - 1], b = TAG[i], f = (h - a[0]) / (b[0] - a[0]), m = k => a[k] + (b[k] - a[k]) * f; return { r: m(1), g: m(2), b: m(3), licht: m(4) }; };
  API.himmel = () => { const h = stunde(); return h < 5 || h >= 21 ? "nacht" : h < 10 ? "morgen" : h < 17 ? "tag" : "abend"; };

  /* ---------- Schleifen ---------- */
  const leinwand = (b, h) => { const c = document.createElement("canvas"); c.width = b; c.height = h; return c; };
  const S = id => stuecke[id] || (stuecke[id] = { zeit: 0, vor: 0, eil: 0, t: { c: leinwand(GB, GH), i: -1 }, n: { c: leinwand(GB, GH), i: -1 } });
  function folge(id, s, art) { // Grundbild plus Ausschnitt des aktuellen Bildes, neu gesetzt nur beim Bildwechsel
    const m = D[id][art], z = s[art], tag = art === "t", nimm = n => tag ? (da(hole(n)) ? hole(n) : null) : lampen(n), g = nimm(tag ? id : id + "_n"); if (!g) return null; const at = m && nimm(id + (tag ? "_t" : "_nt")), i = at ? Math.floor(s.zeit * D[id].fps) % m.n : 0;
    if (!at) { if (z.i !== -2) { z.i = -2; const x = z.c.getContext("2d"); x.clearRect(0, 0, GB, GH); x.drawImage(g, 0, 0, GB, GH); } return z.c; }
    if (i !== z.i) { const x = z.c.getContext("2d"); if (z.i < 0) { x.clearRect(0, 0, GB, GH); x.drawImage(g, 0, 0, GB, GH); } x.clearRect(m.x, m.y, m.b, m.h); x.drawImage(at, i % m.sp * m.bw, Math.floor(i / m.sp) * m.bh, m.bw, m.bh, m.x, m.y, m.b, m.h); z.i = i; } return z.c;
  }
  let sicht = [];
  API.beginn = () => { sicht = []; };
  API.bild = (id, bild) => { // ersetzt das Standbild
    if (!D[id]) return bild; const s = S(id), jetzt = performance.now(), dt = Math.min(.1, (jetzt - s.vor) / 1000); s.vor = jetzt; if (!Himmel.ruhig.matches) { const r = Math.max(0, (s.eil - jetzt) / 2600); s.zeit += dt * (1 + 2.6 * Math.min(1, r * 2)); } return folge(id, s, "t") || bild; };
  API.tipp = id => { if (D[id]) S(id).eil = performance.now() + 2600; };
  API.nach = (x, id, px, py, s, a) => { // direkt nach dem Stück, damit Vorderes davor liegt. s = Bildschirmpunkte je Bildpunkt
    sicht.push([id, px, py, s, a]); if (id === "wohnung" && a > .9) rauch(x, px, py, s); };
  function rauch(x, px, py, s) {
    const p = hole("puff"); if (!da(p)) return; const [u, v] = ORTE.wohnung.rauch, t = S("wohnung").zeit, n = 11; x.save();
    for (let i = 0; i < n; i++) { const l = (t / 6.5 + i / n) % 1, nr = Math.floor(t / 6.5 + i / n) + i * 7, w = 26 + 74 * Math.pow(l, .7), y = v - 132 * Math.pow(l, .85), wx = u + 46 * l * l + Math.sin(l * 5 + nr) * 7 * l; x.globalAlpha = .8 * Math.min(1, l * 9) * Math.pow(1 - l, .7); x.drawImage(p, px + (wx - w / 2) * s, py + (y - w * .375) * s, w * s, w * .75 * s); }
    x.restore();
  }
  function figur(x, id, px, py, s) { // steigt hoch, winkt, solange die Sprechblase offen ist
    const b = hole(id + "_wer"); if (!da(b)) return; const t = (performance.now() - API.wer.seit) / 1000, ruhig = Himmel.ruhig.matches, e = ruhig ? 1 : Math.min(1, t / .45), g = e < 1 ? 1 + 1.7 * Math.pow(e - 1, 3) + .7 * Math.pow(e - 1, 2) : 1, i = ruhig ? 1 : (t < 3.2 || API.wer.redet && API.wer.redet()) ? Math.floor(t * 9) % 8 : 0, [u, v] = ORTE[id].fuss, h = 142, w = h * 200 / 231;
    x.save(); x.fillStyle = "rgba(16,24,48,.25)"; x.beginPath(); x.ellipse(px + u * s, py + (v - 1) * s, 25 * s * g, 10 * s * g, 0, 0, 7); x.fill(); const y = person.getContext("2d"); y.globalCompositeOperation = "copy"; y.drawImage(b, i % 4 * 200, Math.floor(i / 4) * 231, 200, 231, 0, 0, 200, 231); const n = lage().licht; if (n) { y.globalCompositeOperation = "source-atop"; y.fillStyle = `rgba(22,26,66,${.36 * n})`; y.fillRect(0, 0, 200, 231); } x.drawImage(person, px + (u - w * g / 2) * s, py + (v - h * .865 * g) * s, w * g * s, h * g * s); x.restore(); API.wer.x = px + u * s;
  }

  /* ---------- Nacht: alles einfärben, dann Lampen dazu ---------- */
  const zwei = leinwand(1, 1), licht = leinwand(1, 1), person = leinwand(200, 231), passe = (c, v) => { if (c.width !== v.width || c.height !== v.height) { c.width = v.width; c.height = v.height; } };
  API.licht = (x, d, alle) => { faerbe(x, d, alle); const q = API.wer && sicht.find(q => q[0] === API.wer.id); if (q) figur(x, q[0], q[1], q[2], q[3]); }; // der Bewohner steht vor allem anderen
  const faerbe = (x, d, alle) => { // alle: gezeichnete Stücke in Reihenfolge [Bild, x, y, Breite, Höhe]
    const l = lage(), hell = l.r + l.g + l.b > 764; if (hell && l.licht < .01) { if (sicht.some(q => q[0] === "schiff")) strahl(x, .1); return; } const c = x.canvas, y = zwei.getContext("2d"); passe(zwei, c);
    y.setTransform(1, 0, 0, 1, 0, 0); y.globalCompositeOperation = "copy"; y.drawImage(c, 0, 0); y.globalCompositeOperation = "multiply"; y.fillStyle = `rgb(${l.r | 0},${l.g | 0},${l.b | 0})`; y.fillRect(0, 0, c.width, c.height); y.globalCompositeOperation = "destination-in"; y.drawImage(c, 0, 0);
    x.save(); x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = "copy"; x.drawImage(zwei, 0, 0); x.restore(); if (l.licht < .01 || !sicht.length) return;
    passe(licht, c); const n = licht.getContext("2d"); n.setTransform(d, 0, 0, d, 0, 0); n.globalCompositeOperation = "source-over"; n.clearRect(0, 0, innerWidth, innerHeight); let kaesten = [];
    for (const q of alle) { const trifft = kaesten.some(k => q[1] < k[1] + k[3] && q[1] + q[3] > k[1] && q[2] < k[2] + k[4] && q[2] + q[4] > k[2]); if (trifft) { n.globalCompositeOperation = "destination-out"; n.drawImage(q[0], q[1], q[2], q[3], q[4]); }
      if (D[q[5]]) { const b = folge(q[5], S(q[5]), "n"); if (b) { n.globalCompositeOperation = "lighter"; n.globalAlpha = q[6]; n.drawImage(b, q[1], q[2], q[3], q[4]); n.globalAlpha = 1; kaesten.push(q); } } }
    x.save(); x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = "lighter"; x.globalAlpha = l.licht; x.drawImage(licht, 0, 0); x.restore(); strahl(x, l.licht);
  };
  let kegel = null; const kegelBild = () => { // weicher Lichtkegel, einmal gerechnet
    if (kegel) return kegel; kegel = leinwand(256, 128); const x = kegel.getContext("2d"), b = x.createImageData(256, 128); for (let i = 0; i < 256; i++) for (let j = 0; j < 128; j++) { const w = 5 + i * .21, q = Math.abs(j - 63.5) / w, a = q < 1 ? Math.pow(1 - q * q, 1.6) * Math.pow(1 - i / 255, 1.35) : 0, k = (j * 256 + i) * 4; b.data[k] = 255; b.data[k + 1] = 226; b.data[k + 2] = 150; b.data[k + 3] = 255 * a; } x.putImageData(b, 0, 0); return kegel; };
  function strahl(x, kraft) { // Leuchtturm: zwei Kegel, die über die Nachbarn wandern
    const q = sicht.find(q => q[0] === "schiff"); if (!q || !kraft || q[4] < .9) return; const [, px, py, s] = q, o = ORTE.schiff, X = px + o.lampe[0] * s, Y = py + o.lampe[1] * s, m = D.schiff, w0 = (o.az + 180 * ((S("schiff").zeit * m.fps / m.n.n) % 1)) * Math.PI / 180, R = 600, si = Math.sin(40 * Math.PI / 180);
    x.save(); x.globalCompositeOperation = "lighter";
    for (const k of [0, Math.PI]) { const w = w0 + k, vorn = -Math.sin(w), ex = Math.cos(w), ey = -Math.sin(w) * si + .08, l = Math.hypot(ex, ey); x.save(); x.translate(X, Y); x.rotate(Math.atan2(ey, ex)); x.globalAlpha = kraft * (.72 + .2 * vorn); x.drawImage(kegelBild(), 0, -R * .2 * s, R * l * s, R * .4 * s); x.restore();
      const f = Math.pow(Math.max(0, vorn), 10) * kraft; if (f > .02) { const r = 90 * s, h = x.createRadialGradient(X, Y, 0, X, Y, r); h.addColorStop(0, `rgba(255,244,205,${f})`); h.addColorStop(.25, `rgba(255,226,150,${f * .5})`); h.addColorStop(1, "rgba(255,214,120,0)"); x.globalAlpha = 1; x.fillStyle = h; x.fillRect(X - r, Y - r, 2 * r, 2 * r); } }
    x.restore();
  }
  API.lade = () => { hole("puff"); for (const id in D) { hole(id); hole(id + "_n"); if (D[id].t) hole(id + "_t"); if (D[id].n) hole(id + "_nt"); hole(id + "_wer"); } };
  return API;
})();

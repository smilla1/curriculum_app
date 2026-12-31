/* 灯海 · Dēnghǎi: ein stiller See, ringsum Laternen. Entzünden (nachsprechen), lauschen (dem Klang nachdrehen), loslassen (wiederfinden und pusten).
   Nichts ist falsch, nichts läuft ab: alle Wartezeiten hängen an der Bilduhr und warten auf den Menschen. */
"use strict";
const $ = s => document.querySelector(s), ui = $("#ui"), E = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const misch = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }, klemm = (x, a, b) => Math.max(a, Math.min(b, x)), TAU = Math.PI * 2, winkel = a => ((a + Math.PI) % TAU + TAU) % TAU - Math.PI;

/* ---------- Wörter und Lernstand ---------- */
const WORT = new Map(), THEMA = new Map();
THEMEN.forEach(t => { t.w = t.w.filter(w => [...w[1]].length < 5 && w[3].length < 5).map(([k, z, p, n, de, en, h, , , s]) => { const w = { k, z, p: p.split(" ").join(""), n: +n[0], de, en, h: h || 9, t, s }; WORT.set(k, w); return w; }); THEMA.set(t.id, t); });
const ALLE = [...WORT.values()]; let st = { lang: (navigator.language || "de").startsWith("de") ? "de" : "en", ton: true, schrift: "klar", stimme: true, stufe: 1, thema: "", w: {}, besuche: 0 };
try { Object.assign(st, JSON.parse(localStorage.getItem("dh-stand")) || {}); } catch {} const sichere = () => { try { localStorage.setItem("dh-stand", JSON.stringify(st)); } catch {} };
const heute = () => { const d = new Date(); return Math.floor((d - d.getTimezoneOffset() * 6e4) / 864e5); }, PAUSE = [1, 1, 2, 4, 8, 16, 35, 90];
function merke(w, sicher) { const a = st.w[w.k], h = heute(); if (!a) st.w[w.k] = [1, h + 1]; else if (a[1] <= h) { const b = sicher ? Math.min(7, a[0] + 1) : Math.max(1, a[0] - 1); st.w[w.k] = [b, h + PAUSE[b]]; } sichere(); }
const ANZ = 6;
function waehle() {
  const f = misch(ALLE.filter(w => st.w[w.k] && st.w[w.k][1] <= heute() && (!st.thema || w.t.id === st.thema))).slice(0, st.thema ? 4 : 3), passt = w => !st.w[w.k] && (st.stufe === 7 || w.h <= st.stufe);
  let t = THEMA.get(st.thema); if (!t) { const n = ANZ - f.length, l = misch(THEMEN); t = l.find(t => t.w.filter(passt).length >= n) || l.find(t => t.w.some(passt)) || l[0]; }
  const neu = [...misch(t.w.filter(passt)), ...misch(t.w.filter(w => !st.w[w.k] && !passt(w))).sort((a, b) => a.h - b.h), ...misch(t.w.filter(w => st.w[w.k]))]; const l = [...f]; for (const w of neu) if (l.length < ANZ && !l.some(x => x.k === w.k || x.z === w.z || x.de === w.de || x.en === w.en)) l.push(w); return misch(l);
}

const DE = { u: "Ein stiller See. Jede Laterne trägt ein Wort. Dreh dich um, hör hin, lass sie steigen.", see: "An den See", zimmer: "In meinem Zimmer", fragt: "Dein Handy fragt gleich nach Bewegung, Mikrofon oder Kamera. Ton und Bild werden nicht gespeichert und nicht verschickt.", kopf: "Am schönsten mit Kopfhörern.", lichter: n => n === 1 ? "Ein Licht am Himmel ist schon deins." : `${n} Lichter am Himmel sind schon deine.`, thema: "Thema", ueber: "Überraschung", stufe: "Stufe", stufen: ["", "HSK 1", "bis HSK 2", "bis HSK 3", "bis HSK 4", "bis HSK 5", "bis HSK 6", "alles"], stimme: "Stimme", ton: "Ton", an: "an", aus: "aus",
  dreh: r => r ? "Dreh dich langsam nach rechts." : "Dreh dich langsam nach links.", dort: "Da drüben wartet eine Laterne.", sprich: "Sprich es nach, dann geht das Licht an.", halt: "Leg den Finger auf die Laterne und sprich leise mit.", auch: "Du kannst auch den Finger auf die Laterne legen.", lausch: "Schließ kurz die Augen. Woher kommt das Wort?", lauschS: "Welche Laterne ist das?", naeher: "Schau die Laterne an oder tipp sie an.", das: "Das ist", such: "Welche Laterne trägt dieses Wort?", pust: "Puste sie sanft in den Himmel.", wisch: "Wisch nach oben, dann steigt sie.", auchW: "Du kannst auch nach oben wischen.", alle: "Alle Laternen brennen. Schau dich einmal um.", nun: "Jetzt darf eine nach der anderen steigen.",
  ende: "Sechs Lichter sind aufgestiegen.", hoch: "Schau nach oben. Jedes Licht dort ist ein Wort von dir, tipp es an.", noch: "Noch eine Runde", bleib: "Einfach hier bleiben", heim: "Zum Ufer", bleibU: "Leg das Handy hin. Der See flüstert dir deine Wörter zu.", zu: "Schließen", raus: "Den See verlassen", weiter: "Tippe, um weiterzuträumen.", keineK: "Ohne Kamera sind wir jetzt am See.", keinM: "Ohne Mikrofon geht es mit dem Finger.", ziehen: "Zieh mit dem Finger, um dich umzusehen.", neujahr: "新年快乐", neujahrU: "Xīnnián kuàilè! Frohes neues Jahr.", recht: "Die Stimme ist computererzeugt (KI, Microsoft Azure). Berge, Wasser und Musik entstehen live auf deinem Gerät. Schriften: Noto Serif SC, LXGW WenKai GB, Long Cang (OFL)." };
const EN = { u: "A quiet lake. Every lantern carries a word. Turn around, listen, let them rise.", see: "To the lake", zimmer: "In my room", fragt: "Your phone will ask for motion, microphone or camera. Sound and video are never stored or sent.", kopf: "Best with headphones.", lichter: n => n === 1 ? "One light in the sky is already yours." : `${n} lights in the sky are already yours.`, thema: "Topic", ueber: "Surprise me", stufe: "Level", stufen: ["", "HSK 1", "up to HSK 2", "up to HSK 3", "up to HSK 4", "up to HSK 5", "up to HSK 6", "everything"], stimme: "Voice", ton: "Sound", an: "on", aus: "off",
  dreh: r => r ? "Turn slowly to the right." : "Turn slowly to the left.", dort: "A lantern is waiting over there.", sprich: "Say it aloud and the light comes on.", halt: "Rest your finger on the lantern and say it softly.", auch: "You can also rest your finger on the lantern.", lausch: "Close your eyes for a moment. Where is the word coming from?", lauschS: "Which lantern is this?", naeher: "Look at the lantern or tap it.", das: "This is", such: "Which lantern carries this word?", pust: "Blow it gently into the sky.", wisch: "Swipe up and it will rise.", auchW: "You can also swipe up.", alle: "All lanterns are lit. Take a look around.", nun: "Now they may rise, one by one.",
  ende: "Six lights have risen.", hoch: "Look up. Every light there is a word of yours, tap one.", noch: "One more round", bleib: "Just stay here", heim: "Back to shore", bleibU: "Put your phone down. The lake whispers your words to you.", zu: "Close", raus: "Leave the lake", weiter: "Tap to drift on.", keineK: "No camera, so we're at the lake now.", keinM: "No microphone, your finger will do.", ziehen: "Drag with your finger to look around.", neujahr: "新年快乐", neujahrU: "Xīnnián kuàilè! Happy New Year.", recht: "The voice is computer-generated (AI, Microsoft Azure). Mountains, water and music are created live on your device. Fonts: Noto Serif SC, LXGW WenKai GB, Long Cang (OFL)." };
let L = st.lang === "de" ? DE : EN; const sinn = w => w[st.lang];
const I = { datei: '<svg viewBox="0 0 24 24"><path d="M12 4v10M8 10.500l4 4 4-4M5 16v3h14v-3"/></svg>', x: '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>', an: '<svg viewBox="0 0 24 24"><path d="M4 9.500v5h3.500L12 18V6L7.500 9.500zM15.500 9a4.500 4.500 0 010 6M18 6.500a8 8 0 010 11"/></svg>', aus: '<svg viewBox="0 0 24 24"><path d="M4 9.500v5h3.500L12 18V6L7.500 9.500zM16 9.500l5 5M21 9.500l-5 5"/></svg>' };

/* ---------- Himmel nach Uhrzeit, Mondphase und Jahreszeit ---------- */
const rgb = h => [0, 2, 4].map(i => Math.pow(parseInt(h.slice(i, i + 2), 16) / 255, 1.5)), jetztD = new Date(), HIMMEL = { nacht: [["070b26", "16244f", "34507c"], 1], daemmer: [["101744", "44396e", "b0697a"], .75], blau: [["0a1238", "223a72", "7a6f96"], .85] };
{ const h = jetztD.getHours(), [f, s] = HIMMEL[h >= 5 && h < 9 ? "daemmer" : h >= 9 && h < 18 ? "blau" : h < 21 && h >= 18 ? "daemmer" : "nacht"]; See.himmel = f.map(rgb); See.sterne = s; }
See.phase = ((jetztD - Date.UTC(2000, 0, 6, 18, 14)) / 864e5 / 29.530588853 % 1 + 1) % 1; { const a = .5, h = .42; See.mond = [Math.sin(a) * Math.cos(h), Math.sin(h), -Math.cos(a) * Math.cos(h)]; }
const JAHR = ["winter", "winter", "fruehling", "fruehling", "fruehling", "sommer", "sommer", "sommer", "herbst", "herbst", "herbst", "winter"][jetztD.getMonth()], tag = `${jetztD.getMonth() + 1}-${jetztD.getDate()}`, FEST = tag === "12-31" || tag === "1-1" || ["2027-2-6", "2028-1-26", "2029-2-13", "2030-2-3"].includes(`${jetztD.getFullYear()}-${tag}`);
const flocken = Array.from({ length: JAHR === "sommer" ? 26 : 70 }, () => ({ x: Math.random() * 16 - 8, y: Math.random() * 7, z: Math.random() * 16 - 8, s: Math.random() * TAU, v: .5 + Math.random() })), funken = [], fern = []; let naechstesFest = 3;
const streu = k => { let h = 7; for (const c of k) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return n => { h = Math.imul(h ^ h >>> 13, 1540483477 + n); return ((h ^ h >>> 15) >>> 0) / 4294967296; }; };
function himmelslichter() { fern.length = 0; for (const k in st.w) { const w = WORT.get(k); if (w) fern.push(fernlicht(w)); } }
const fernlicht = w => { const z = streu(w.k); return { w, a: z(1) * TAU, h: .24 + z(2) * 1.05, r: 30 + z(3) * 26, g: .5 + z(4) * .5, f: z(5), hell: 1 }; }, fernOrt = q => { const a = q.a + uhr * .0022; return [Math.sin(a) * Math.cos(q.h) * q.r, 1.5 + Math.sin(q.h) * q.r + Math.sin(uhr * .3 + q.f * 9) * .3, -Math.cos(a) * Math.cos(q.h) * q.r]; };
let uhr = 0;
function punkte(dt) {
  let n = 0; const setz = (x, y, z, g, r, gr, b, a) => { if (n >= See.PMAX) return; See.pos.set([x, y, z, g], n * 4); See.far.set([r, gr, b, a], n * 4); n++; };
  for (const q of fern) { const p = fernOrt(q), m = st.w[q.w.k] && st.w[q.w.k][1] <= heute() ? .4 : 1; q.hell += (1 - q.hell) * dt * .8; setz(...p, q.g * (1 + q.hell * .2), 1, .62 + q.f * .16, .24 + q.f * .18, m * (.75 + .25 * Math.sin(uhr * 1.1 + q.f * 40)) * q.hell); }
  if (!See.zimmer) for (const f of flocken) {
    if (JAHR === "sommer") { f.x += Math.sin(uhr * .5 * f.v + f.s) * dt * .4; f.z += Math.cos(uhr * .4 * f.v + f.s) * dt * .4; const y = .35 + .5 * f.v + .3 * Math.sin(uhr * .7 + f.s); setz(f.x, y, f.z, .09, .75, 1, .35, Math.pow(Math.max(0, Math.sin(uhr * .9 * f.v + f.s)), 3)); }
    else { f.y -= dt * (JAHR === "winter" ? .28 : .38) * f.v; f.x += Math.sin(uhr * .6 + f.s) * dt * .28; if (f.y < 0) { f.y = 6.5; f.x = Math.random() * 16 - 8; f.z = Math.random() * 16 - 8; } const [r, g, b] = JAHR === "winter" ? [.62, .72, .9] : JAHR === "herbst" ? [.95, .42, .14] : [.95, .5, .62]; setz(f.x, f.y, f.z, JAHR === "winter" ? .055 : .08, r, g, b, .55 * Math.min(1, f.y)); }
  }
  if (FEST && !See.zimmer) { naechstesFest -= dt; if (naechstesFest < 0) { naechstesFest = 3.5 + Math.random() * 7; const a = See.gier + (Math.random() - .5) * 2.2, h = .32 + Math.random() * .22, o = [Math.sin(a) * 42, 42 * Math.tan(h), -Math.cos(a) * 42], f = [[1, .55, .3], [1, .8, .4], [.95, .35, .45], [.45, .8, 1], [.6, 1, .65]][Math.floor(Math.random() * 5)]; for (let i = 0; i < 90; i++) { const u = Math.random() * 2 - 1, q = Math.random() * TAU, s = Math.sqrt(1 - u * u), v = 6 + Math.random() * 1.5; funken.push({ x: o[0], y: o[1], z: o[2], vx: Math.cos(q) * s * v, vy: u * v, vz: Math.sin(q) * s * v, t: 0, f }); } Klang.feuerwerk(o); } }
  for (let i = funken.length - 1; i >= 0; i--) { const q = funken[i]; q.t += dt; if (q.t > 2.8) { funken.splice(i, 1); continue; } const k = Math.pow(.3, dt); q.vx *= k; q.vy = q.vy * k - dt * 1.1; q.vz *= k; q.x += q.vx * dt; q.y += q.vy * dt; q.z += q.vz * dt; const a = Math.pow(1 - q.t / 2.8, 1.6) * (q.t > 1.4 ? .5 + .5 * Math.random() : 1); setz(q.x, q.y, q.z, .5, ...q.f, a); }
  See.punkte = n;
}

/* ---------- Laternen ---------- */
const FARBEN = [null, [1, .50, .30], [1, .66, .26], [.98, .74, .40], [1, .42, .42], [1, .60, .50]];
const SCHRIFT = { de: { klar: "Druckschrift", hand: "Handschrift", notiz: "Schnell notiert" }, en: { klar: "Printed", hand: "Handwriting", notiz: "Quick notes" } }, HAN = { klar: "NSerif", hand: "Hand", notiz: "Notiz" };
const ladeSchrift = () => { document.documentElement.dataset.schrift = st.schrift; return document.fonts.load(`700 40px ${HAN[st.schrift]}`, "学中文"); };
function papier(z) { // Papierlaterne mit senkrechter Schrift auf einem Lotusblatt
  const c = document.createElement("canvas"); c.width = 256; c.height = 384; const x = c.getContext("2d"); x.clearRect(0, 0, 256, 384);
  for (const [n, r, y, f] of [[7, 118, 338, "#8c4a5c"], [6, 100, 330, "#c8788a"]]) for (let i = 0; i < n; i++) { const a = (i / (n - 1) - .5) * 1.9; x.save(); x.translate(128 + Math.sin(a) * r * .55, y); x.rotate(a * .95); x.fillStyle = f; x.beginPath(); x.moveTo(-22, 18); x.quadraticCurveTo(-27, -24, 0, -48); x.quadraticCurveTo(27, -24, 22, 18); x.fill(); x.restore(); }
  const o = 34, u = 316; x.beginPath(); x.moveTo(42, o); x.lineTo(214, o); x.quadraticCurveTo(219, 180, 204, u); x.lineTo(52, u); x.quadraticCurveTo(37, 180, 42, o); x.closePath(); const g = x.createLinearGradient(40, 0, 216, 0); g.addColorStop(0, "#c9ae8c"); g.addColorStop(.12, "#f3dfbf"); g.addColorStop(.5, "#fff3dc"); g.addColorStop(.88, "#f3dfbf"); g.addColorStop(1, "#c9ae8c"); x.fillStyle = g; x.fill(); x.save(); x.clip();
  for (let i = 0; i < 240; i++) { x.strokeStyle = `rgba(120,80,40,${Math.random() * .07})`; x.beginPath(); const a = Math.random() * 256, b = Math.random() * 384; x.moveTo(a, b); x.lineTo(a + Math.random() * 40 - 20, b + Math.random() * 26 - 13); x.stroke(); } x.strokeStyle = "rgba(120,70,40,.30)"; x.lineWidth = 2; for (const a of [84, 172]) { x.beginPath(); x.moveTo(a, o); x.lineTo(a + (a < 128 ? 4 : -4), u); x.stroke(); } x.restore();
  x.fillStyle = "#4a2418"; x.fillRect(36, o - 9, 184, 12); x.fillRect(46, u - 4, 164, 12);
  const l = [...z], s = Math.min(118, 262 / l.length); x.fillStyle = "#200c08"; x.font = `700 ${s}px ${HAN[st.schrift]}, NSerif, 'Songti SC', serif`; x.textAlign = "center"; x.textBaseline = "middle"; l.forEach((c, i) => x.fillText(c, 128, (o + u) / 2 + (i - (l.length - 1) / 2) * s * 1.02 + s * .04)); return c;
}
const ortVon = (a, r = 4.3) => [Math.sin(a) * r, See.zimmer ? .95 : .60, -Math.cos(a) * r];
const laterne = (w, a, i) => ({ w, a, i, p: ortVon(a), gr: 1.02, neig: 0, farbe: FARBEN[w.n] || FARBEN[5], licht: 0, ziel: 0, glut: 0, sicht: 0, flug: 0, bild: papier(w.z), tex: null, fehl: 0 });
function bewege(l, dt) {
  l.sicht = Math.min(1, l.sicht + dt * .7); l.licht += (Math.max(l.ziel, l.glut) - l.licht) * Math.min(1, dt * 5); const wo = Math.sin(uhr * .55 + l.i * 2.1), q = Math.sin(uhr * .41 + l.i * 1.3);
  if (l.flug) { l.flug += dt; const t = l.flug, h = t * t * .22 + t * .3, r = 4.3 + t * t * .35; l.p = [Math.sin(l.a + t * .02) * r, (See.zimmer ? .95 : .6) + h * 1.5, -Math.cos(l.a + t * .02) * r]; l.neig = Math.sin(t * .9) * .05; if (t > 7) l.sicht = Math.max(0, 1 - (t - 7) / 2); if (t > 9) { See.vergiss(l); See.laternen = See.laternen.filter(x => x !== l); if (!fern.some(f => f.w === l.w)) fern.push({ ...fernlicht(l.w), hell: 3 }); } }
  else { const o = ortVon(l.a + q * .012); l.p = [o[0], o[1] + wo * .035, o[2]]; l.neig = q * .035; }
}

/* ---------- Umsehen: Bewegungssensor, Finger, Tasten ---------- */
const blick = { sg: null, sn: 0, g0: 0, n0: null, zg: 0, zn: -.14, vg: 0 }; let sensor = false;
addEventListener("deviceorientation", e => {
  if (e.alpha == null || e.beta == null) return; const r = Math.PI / 180, a = e.alpha * r, b = e.beta * r, g = e.gamma * r, cA = Math.cos(a), sA = Math.sin(a), cB = Math.cos(b), sB = Math.sin(b), cG = Math.cos(g), sG = Math.sin(g);
  const f = [-(cA * sG + cG * sA * sB), -(sA * sG - cA * cG * sB), -(cB * cG)], u = [-cB * sA, cA * cB], x = f[0] - f[2] * u[0], y = f[1] - f[2] * u[1], gier = Math.atan2(x, y), nick = Math.asin(klemm(f[2], -1, 1)); // bei flach gehaltenem Handy zählt die Oberkante
  if (!sensor || blick.sg === null) { sensor = true; blick.sg = gier; blick.g0 = gier; blick.gs = 0; if (blick.n0 === null) blick.n0 = nick; } blick.gs += winkel(gier - blick.sg); blick.sg = gier; blick.sn = nick;
});
function umsehen(dt) {
  blick.vg *= Math.pow(.06, dt); if (!finger.length) blick.zg += blick.vg * dt; const st0 = sensor ? blick.gs * (See.zimmer ? 1 : 1.5) : 0, ni = sensor ? blick.sn - (See.zimmer ? 0 : klemm(blick.n0, -1.2, .3)) : 0, k = Math.min(1, dt * (finger.length ? 22 : 11));
  See.gier += winkel(st0 + blick.zg - See.gier) * k; See.nick += (klemm(ni + blick.zn, -1.1, 1.4) - See.nick) * k; if (!See.zimmer) See.auge[1] = 1.5 + Math.sin(uhr * .5) * .02;
}
const neuAusrichten = () => { blick.gs = 0; blick.zg = 0; blick.vg = 0; blick.zn = See.zimmer ? 0 : -.14; blick.n0 = sensor ? blick.sn : null; See.gier = 0; };
const finger = [], cv = $("#see"); let tippe = null, wischHoch = 0, gehalten = null;
const treffer = (x, y) => { let b = null, m = 1e9; for (const l of See.laternen) { if (l.flug) continue; const q = See.zeige(l.p); if (!q) continue; const dx = Math.abs(q.x - x), dy = Math.abs(q.y - y); if (dx < q.m * .62 && dy < q.m * .88 && q.z < m) { m = q.z; b = l; } } return b; };
cv.addEventListener("pointerdown", e => { try { cv.setPointerCapture(e.pointerId); } catch {} finger.push({ id: e.pointerId, x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, t: performance.now() }); gehalten = treffer(e.clientX, e.clientY); blick.vg = 0; });
cv.addEventListener("pointermove", e => { const f = finger.find(f => f.id === e.pointerId); if (!f || finger[0] !== f) return; const dx = e.clientX - f.x, dy = e.clientY - f.y; f.x = e.clientX; f.y = e.clientY; if (Math.hypot(f.x - f.sx, f.y - f.sy) > 16) gehalten = null; if (gehalten) return; const s = See.f ? 1 / (See.f * innerHeight / 2) : .003; blick.zg -= dx * s; blick.vg = blick.vg * .7 - dx * s * 18; if (!erwarteWisch) blick.zn = klemm(blick.zn + dy * s, -1, 1.5); });
const los = e => { const i = finger.findIndex(f => f.id === e.pointerId); if (i < 0) return; const [f] = finger.splice(i, 1); gehalten = null; const dx = f.x - f.sx, dy = f.y - f.sy; if (e.type === "pointercancel") return; if (dy < -70 && Math.abs(dy) > Math.abs(dx) * 1.2) wischHoch = 1; if (Math.hypot(dx, dy) < 14 && performance.now() - f.t < 600) tipp(f.x, f.y); };
cv.addEventListener("pointerup", los); cv.addEventListener("pointercancel", los); let erwarteWisch = false;
addEventListener("keydown", e => { if (e.key === "ArrowLeft") blick.zg -= .22; else if (e.key === "ArrowRight") blick.zg += .22; else if (e.key === "ArrowUp") { if (erwarteWisch) wischHoch = 1; else blick.zn = klemm(blick.zn + .14, -1, 1.5); } else if (e.key === "ArrowDown") blick.zn = klemm(blick.zn - .14, -1, 1.5); else if (e.key === "Enter" && document.activeElement === document.body) tippe = mitte(.3); });
let mT; function marke(w, ort, d = 3200) { const m = $("#marke"); m.innerHTML = `<b lang="zh">${E(w.z)}</b><i>${E(w.p)}</i> ${E(sinn(w))}`; m.hidden = false; m.ort = ort; clearTimeout(mT); mT = setTimeout(() => { m.hidden = true; }, d); }
function tipp(x, y) {
  const l = treffer(x, y); if (l) { tippe = l; if (!lauscht) { Klang.note(l.i, l.w.n, l.p, .22); } return; }
  let b = null, m = 34; for (const q of fern) { const p = See.zeige(fernOrt(q)); if (!p) continue; const d = Math.hypot(p.x - x, p.y - y); if (d < m) { m = d; b = q; } } if (b) { b.hell = 3.5; Klang.sag(b.w.k, fernOrt(b).map(v => v * .12)); marke(b.w, () => fernOrt(b)); return; }
  const d = See.strahl(x, y); if (d[1] < -.03 && !See.zimmer) { const t = See.auge[1] / -d[1], p = [d[0] * t, 0, d[2] * t]; if (t < 40) { See.ringe.push({ x: p[0], z: p[2], t: 0, k: 1 }); if (See.ringe.length > 4) See.ringe.shift(); Klang.tropfen(p); } }
}
// waagerecht genau, senkrecht großzügig: niemand soll zielen müssen
const abstand = l => { const d = [l.p[0], l.p[1] - See.auge[1], l.p[2]], hoehe = Math.atan2(d[1], Math.hypot(d[0], d[2])) - See.nick; return Math.hypot(winkel(Math.atan2(d[0], -d[2]) - See.gier), Math.max(0, Math.abs(hoehe) - .42)); }, neig = l => { const d = [l.p[0], l.p[1] - See.auge[1], l.p[2]]; return Math.atan2(d[1], Math.hypot(d[0], d[2])) - See.nick; }, mitte = m => See.laternen.filter(l => !l.flug).map(l => [abstand(l), l]).filter(q => q[0] < m).sort((a, b) => a[0] - b[0]).map(q => q[1])[0];
const brumm = m => { if (navigator.vibrate) try { navigator.vibrate(m); } catch {} };

/* ---------- Bilduhr ---------- */
let lauf = 0, wartend = [], lauscht = false, pausiert = false; class Weg extends Error {}
const bis = f => new Promise((ok, nein) => wartend.push({ f, ok, nein, l: lauf })), ruhe = s => { let t = 0; return bis(dt => (t += dt) >= s); };
let letzte = 0, dwell = null, zeigt = null, schwach = 0;
function bild(j) {
  requestAnimationFrame(bild); const roh = Math.min(.5, (j - letzte) / 1000 || .016), dt = Math.min(.06, roh); letzte = j; if (document.hidden) return; uhr += dt; umsehen(dt); See.basis(); See.laternen.forEach(l => bewege(l, dt)); See.ringe.forEach(r => r.t += dt); See.ringe = See.ringe.filter(r => r.t < 5); punkte(dt); See.dunkel += (schwach - See.dunkel) * Math.min(1, dt * .4);
  Klang.blick(See.v, See.u, See.auge); Klang.takt(See.laternen.filter(l => l.licht > .6).length, JAHR === "sommer" && !See.zimmer);
  if (!pausiert) { const w = wartend; wartend = []; for (const x of w) { if (x.l !== lauf) { x.nein(new Weg()); continue; } let r = false; try { r = x.f(dt); } catch (e) { console.error(e); } if (r) x.ok(r); else wartend.push(x); } }
  See.male(j / 1000, roh);
  const pf = $("#pfeil"); if (zeigt && !zeigt.flug) { const d = winkel(zeigt.a - See.gier), h = neig(zeigt), quer = Math.abs(d) > .34, da = quer || Math.abs(h) > .45; pf.classList.toggle("da", da); if (quer) pf.style.transform = `translateX(${Math.sign(d) * (Math.min(innerWidth, 620) / 2 - 38)}px) scaleX(${Math.sign(d)})`; else if (da) pf.style.transform = `translateY(${-Math.sign(h) * innerHeight * .24}px) rotate(${-Math.sign(h) * 90}deg)`; } else pf.classList.remove("da");
  const m = $("#marke"); if (!m.hidden && m.ort) { const p = See.zeige(m.ort()); if (p) { m.style.left = klemm(p.x, 90, innerWidth - 90) + "px"; m.style.top = Math.max(120, p.y - (m.hoch || 14)) + "px"; } else m.hidden = true; }
}
function anschauen(dt) { // Laterne wählen: antippen oder ruhig ansehen
  if (tippe) { const l = tippe; tippe = null; dwellAus(); return l; } const l = finger.length ? null : mitte(.12), z = $("#ziel"); if (!l || l === dwell?.fertig) { if (!l) dwell = null; z.classList.remove("da"); return null; }
  if (!dwell || dwell.l !== l) dwell = { l, t: 0 }; dwell.t += dt; const p = klemm((dwell.t - .35) / 1.35, 0, 1); z.classList.toggle("da", p > 0); z.querySelector("circle").style.strokeDashoffset = 289 * (1 - p); if (p >= 1) { dwell = { l: null, t: 0, fertig: l }; z.classList.remove("da"); brumm(8); return l; } return null;
}
const dwellAus = () => { dwell = null; $("#ziel").classList.remove("da"); };

/* ---------- Ein Besuch ---------- */
const sag = h => { const w = $("#wort"); if (!w) return; w.classList.add("leer"); const nr = ++sag.n; setTimeout(() => { if (nr === sag.n && w.isConnected) { w.innerHTML = h; w.classList.toggle("leer", !h); } }, w.innerHTML ? 280 : 0); }; sag.n = 0;
const rat = t => { const r = $("#wort .rat"); if (r) r.textContent = t; }, karte = (w, r = "") => `<div class="hz" lang="zh">${E(w.z)}</div><div class="py">${E(w.p)}</div><div class="sinn">${E(sinn(w))}</div><div class="rat">${r}</div>`;
function lampen(ls) { const l = $(".lampen"); if (l) l.innerHTML = ls.map(x => `<i class="${x.oben ? "weg" : x.an ? "an" : ""}"></i>`).join(""); }
function raeumeLaternen() { See.laternen.forEach(See.vergiss); See.laternen = []; zeigt = null; dwellAus(); lauscht = false; erwarteWisch = false; Klang.lauscht = false; $("#marke").hidden = true; }
const mik = () => st.stimme && Klang.mikro;
async function besuch() {
  const mein = ++lauf; raeumeLaternen(); himmelslichter(); schwach = 0; neuAusrichten(); document.fonts && await Promise.all([document.fonts.load("700 80px NSerif", "灯海"), ladeSchrift()]).catch(() => {}); if (mein !== lauf) return;
  ui.innerHTML = `<div class="seite"><div class="oben"><button class="rund" id="raus" aria-label="${L.raus}">${I.x}</button><div class="lampen"></div><button class="rund" id="ton" aria-label="${L.ton}">${st.ton ? I.an : I.aus}</button></div><div id="wort" class="leer" role="status"></div></div>`; $("#raus").onclick = start; $("#ton").onclick = tonUm;
  const ws = waehle(), ls = []; ws.forEach(w => Klang.hole(w.k)); lampen(ws.map(() => ({})));
  try {
    await ruhe(1.2);
    for (let i = 0; i < ws.length; i++) { // 1 · Entzünden
      const l = laterne(ws[i], i * TAU / ws.length, i), alle = () => lampen(ws.map((_, j) => ls[j] || {})); ls.push(l); See.laternen.push(l); zeigt = l; tippe = null;
      if (i) { sag(`<div class="rat">${i < 3 ? L.dreh(winkel(l.a - See.gier) > 0) : L.dort}${i === 1 && !sensor ? "<br>" + L.ziehen : ""}</div>`); await bis(() => Math.abs(winkel(l.a - See.gier)) < .24); }
      sag(karte(l.w)); await ruhe(.5); await ruhe(await Klang.sag(l.w.k, l.p) + .35); rat(mik() ? L.sprich : L.halt); Klang.lauscht = true; let t = 0, rep = 0, geb = 0; tippe = null;
      await bis(dt => { t += dt; const v = mik() ? Klang.stimmhaft : 0; geb = Math.min(1, geb + v * dt * 4.5 + (gehalten === l ? dt * 1.15 : 0)); if (!v && gehalten !== l) geb = Math.max(0, geb - dt * .08); l.glut = Math.min(1.25, geb * .85 + v * .4); if (tippe === l) { tippe = null; if (gehalten !== l) Klang.sag(l.w.k, l.p); } if (t > 9 && mik() && !rep) { rep = 1; rat(L.auch); Klang.sag(l.w.k, l.p); } return geb >= 1; });
      Klang.lauscht = false; l.an = true; l.ziel = 1; l.glut = 0; zeigt = null; Klang.licht(i, l.p); Klang.note(i, l.w.n, l.p, .2); brumm(25); See.ringe.push({ x: l.p[0], z: l.p[2], t: 0, k: .8 }); rat(""); alle(); await ruhe(1.9);
    }
    sag(`<div class="rat">${L.alle}</div>`); await ruhe(5);
    const suche = async (l, prompt, hoer) => { // wartet, bis die richtige Laterne gewählt ist; andere stellen sich nur vor
      let t = 0, wdh = 0; lauscht = true; tippe = null; dwellAus(); sag(prompt); if (hoer) Klang.sag(l.w.k, l.p, 1.8);
      for (;;) {
        const g = await bis(dt => { t += dt; wdh += dt; if (hoer && wdh > 5.5) { wdh = 0; Klang.sag(l.w.k, l.p, 1.8); } if (t > 4 && t - dt <= 4 && l.i < 2) rat(L.naeher); if (t > 17) zeigt = l; return t > 1 && anschauen(dt); });
        if (g === l) { zeigt = null; lauscht = false; return; } l.fehl++; const m = $("#marke"); m.hoch = 120; marke(g.w, () => g.p, 2600); g.licht = 1.4; Klang.sag(g.w.k, g.p, 1.1); await ruhe(2.7); m.hoch = 0; wdh = 3.5; }
    };
    for (const l of misch(ls)) { // 2 · Lauschen
      await suche(l, `${st.ton ? "" : `<div class="py">${E(l.w.p)}</div>`}<div class="rat">${st.ton ? L.lausch : L.lauschS}</div>`, true); l.licht = 1.7; Klang.licht(l.i, l.p); brumm(20); sag(karte(l.w)); await ruhe(2.9);
    }
    sag(`<div class="rat">${L.nun}</div>`); await ruhe(3);
    for (const l of misch(ls)) { // 3 · Loslassen
      await suche(l, `<div class="sinn">${E(sinn(l.w))}</div><div class="rat">${L.such}</div>`, false); l.licht = 1.5; sag(karte(l.w)); await ruhe(.3); await ruhe(await Klang.sag(l.w.k, l.p) + .3); rat(mik() ? L.pust : L.wisch); wischHoch = 0; erwarteWisch = true; Klang.lauscht = true; let t = 0, kraft = 0, h = 0;
      await bis(dt => { t += dt; const p = mik() ? Klang.pust : 0; kraft += p * dt; l.glut = 1 + p * .6; if (t > 9 && mik() && !h) { h = 1; rat(L.auchW); } return wischHoch || kraft > .28; }); erwarteWisch = false; Klang.lauscht = false; l.glut = 0; l.ziel = 1.15; l.flug = .01; l.oben = true; merke(l.w, l.fehl === 0); Klang.steig(l.i, l.p); brumm([15, 60, 30]); lampen(ls); sag(""); const zn = blick.zn; if (!sensor) blick.zn = .3; await ruhe(3); if (!sensor && blick.zn === .3) blick.zn = Math.min(zn, 0);
    }
    st.besuche++; sichere(); await ruhe(2.5); ende(ws);
  } catch (e) { if (!(e instanceof Weg)) throw e; }
}
function ende(ws) {
  ui.innerHTML = `<div class="seite ende"><div class="oben"><span></span><button class="rund" id="raus" aria-label="${L.raus}">${I.x}</button></div><div class="unten"><h2>${L.ende}</h2><p style="margin-top:8px;text-shadow:0 1px 10px #050818">${L.hoch}</p><div class="ernte">${ws.map(w => `<button data-k="${w.k}"><b lang="zh">${E(w.z)}</b> <i>${E(w.p)}</i><span>${E(sinn(w))}</span></button>`).join("")}</div><button class="haupt" id="bleib">${L.bleib}</button><button class="neben" id="noch">${L.noch}</button></div></div>`;
  ui.querySelectorAll("[data-k]").forEach(b => b.onclick = () => Klang.sag(b.dataset.k)); $("#raus").onclick = start; $("#noch").onclick = besuch; $("#bleib").onclick = bleiben;
}
async function bleiben() { // der See flüstert gelernte Wörter, der Bildschirm wird langsam dunkler
  ++lauf; raeumeLaternen(); himmelslichter(); ui.innerHTML = `<div class="seite bleib"><div class="oben"><button class="rund" id="raus" aria-label="${L.raus}">${I.x}</button></div><div id="wort" class="leer"></div></div>`; $("#raus").onclick = start; sag(`<div class="rat">${L.bleibU}</div>`); Klang.mikroAus(); let n = 0;
  try { await ruhe(6); for (;;) { const q = fern[Math.floor(Math.random() * fern.length)]; if (!q) { await ruhe(5); continue; } const p = fernOrt(q).map((v, i) => i === 1 ? 1.6 : v * .1); q.hell = 4; sag(karte(q.w)); await ruhe(.8); await Klang.sag(q.w.k, p, 1); await ruhe(3.6); await Klang.sag(q.w.k, p, .8); await ruhe(3); sag(""); if (++n === 3) { schwach = .55; $(".bleib")?.classList.add("still"); } await ruhe(3.5 + Math.random() * 3); } } catch (e) { if (!(e instanceof Weg)) throw e; }
}

/* ---------- Aufbruch: Erlaubnisse aus dem Tipp heraus holen ---------- */
let sperre = null; const wachBleiben = () => { if (navigator.wakeLock) navigator.wakeLock.request("screen").then(s => { sperre = s; }).catch(() => {}); };
async function medien(kamera) { // Mikrofon und Kamera in einer Anfrage, iOS beendet sonst den ersten Strom
  const ton = st.stimme ? { echoCancellation: true, noiseSuppression: false, autoGainControl: false } : false, bild = kamera ? { facingMode: "environment", width: { ideal: 1280 } } : false; if (!ton && !bild || !navigator.mediaDevices) return null;
  try { return await navigator.mediaDevices.getUserMedia({ audio: ton, video: bild }); } catch { if (ton && bild) for (const w of [{ video: bild }, { audio: ton }]) try { return await navigator.mediaDevices.getUserMedia(w); } catch {} return null; }
}
async function aufbruch(kamera) {
  const mein = ++lauf; Klang.willMikro = st.stimme; const D = window.DeviceOrientationEvent, bew = D && D.requestPermission ? D.requestPermission().catch(() => "denied") : null, m = medien(kamera); Klang.wecke(); wachBleiben(); ui.innerHTML = ""; if (bew) await bew; const strom = await m; if (mein !== lauf) { if (strom) strom.getTracks().forEach(t => t.stop()); return; }
  const v = $("#kamera"), bild = strom && strom.getVideoTracks().length; See.zimmer = kamera && bild ? 1 : 0; v.hidden = !See.zimmer; if (See.zimmer) { v.srcObject = new MediaStream(strom.getVideoTracks()); v.play().catch(() => {}); } if (strom) { Klang.lausche(strom); } ort = kamera; const fehlt = kamera && !bild ? L.keineK : st.stimme && !(strom && strom.getAudioTracks().length) ? L.keinM : ""; besuch(); if (fehlt) setTimeout(() => { if ($("#wort") && !$("#wort").innerHTML) sag(`<div class="rat">${fehlt}</div>`); }, 100);
}
let ort = false; function kameraAus() { const v = $("#kamera"); if (v.srcObject) v.srcObject.getTracks().forEach(t => t.stop()); v.srcObject = null; v.hidden = true; See.zimmer = 0; }
function tonUm() { st.ton = !st.ton; sichere(); Klang.ton(st.ton); if (st.ton) Klang.wecke(); const b = $("#ton"); if (b) { if (b.classList.contains("rund")) b.innerHTML = st.ton ? I.an : I.aus; else start(); } }
Klang.an = st.ton;
document.addEventListener("visibilitychange", () => { if (document.hidden) { const lief = !!Klang.ac; Klang.zu(); if (lief && !$(".start")) { pausiert = true; if (!$(".pausiert")) ui.insertAdjacentHTML("beforeend", `<div class="seite pausiert"><p style="font-size:24px">${L.weiter}</p></div>`); $(".pausiert").onclick = weiter; } else kameraAus(); } });
async function weiter() { const p = $(".pausiert"); if (p) p.remove(); const still = !!$(".bleib"), m = still ? null : medien(ort); Klang.wecke(); wachBleiben(); const strom = await m; if (strom) { Klang.lausche(strom); const v = $("#kamera"); if (See.zimmer && strom.getVideoTracks().length) { v.srcObject = new MediaStream(strom.getVideoTracks()); v.play().catch(() => {}); } } pausiert = false; }
addEventListener("pagehide", () => { Klang.zu(); kameraAus(); }); for (const t of ["pointerdown", "pointerup"]) addEventListener(t, () => { if (!pausiert && (Klang.ac || $(".start"))) Klang.wecke(); }, true);

/* ---------- Ufer (Startseite) ---------- */
const SICHER = Sicherung("denghai", "Dēnghǎi", st, WORT, sichere, ["besuche"]);
function start() {
  ++lauf; pausiert = false; raeumeLaternen(); kameraAus(); Klang.mikroAus(); schwach = 0; sperre && sperre.release().catch(() => {}); sperre = null; document.documentElement.lang = st.lang; himmelslichter(); blick.zg = 0; blick.zn = -.01; blick.vg = 0; blick.gs = 0; if (sensor) blick.n0 = blick.sn;
  const n = fern.length; ["灯", "海", "静"].forEach((z, i) => { const l = laterne({ z, n: [1, 3, 4][i], k: z }, [-.155, .17, .015][i], i); l.ziel = 1; l.gr = [1.02, 1, 1][i]; const r = [7.6, 9.4, 13][i], o = l.a; l.p = ortVon(o, r); l.fest = r; See.laternen.push(l); });
  ui.innerHTML = `<div class="seite start"><div class="oben"><small>${FEST ? `${L.neujahrU}` : L.kopf}</small><span style="display:flex;flex:none"><button class="rund" id="sich" aria-label="${SICHER.titel}">${I.datei}</button><button class="rund" id="spr" style="width:auto;padding:0 6px">${st.lang === "de" ? "English" : "Deutsch"}</button></span></div><div class="titel"><h1 lang="zh">灯海</h1><small>Dēnghǎi</small><p>${n ? L.lichter(n) : L.u}</p></div><div class="unten"><button class="haupt" id="see1">${L.see}</button><button class="neben" id="zi">${L.zimmer}</button><div class="reihe"><button id="thema">${L.thema}: <b>${st.thema ? E(THEMA.get(st.thema)[st.lang]) : L.ueber}</b></button><button id="stufe">${L.stufe}: <b>${L.stufen[st.stufe]}</b></button><button id="stimme">${L.stimme}: <b>${st.stimme ? L.an : L.aus}</b></button><button id="ton">${L.ton}: <b>${st.ton ? L.an : L.aus}</b></button><button id="schrift">${st.lang === "de" ? "Schrift" : "Font"}: <b>${SCHRIFT[st.lang][st.schrift]}</b></button></div><p class="hin">${n ? L.kopf : L.fragt}</p></div></div>`;
  $("#see1").onclick = () => aufbruch(false); $("#zi").onclick = () => aufbruch(true); $("#ton").onclick = tonUm; $("#stimme").onclick = () => { st.stimme = !st.stimme; sichere(); start(); }; $("#spr").onclick = () => { st.lang = st.lang === "de" ? "en" : "de"; L = st.lang === "de" ? DE : EN; sichere(); start(); };
  $("#thema").onclick = () => { let b = ""; blatt(L.thema, `<button class="z" data-t="" aria-pressed="${!st.thema}"><b>海</b><span>${L.ueber}</span></button>` + THEMEN.map(t => { const k = st.lang === "de" ? t.b : t.be, h = k !== b ? `<h4>${E(k)}</h4>` : ""; b = k; return `${h}<button class="z" data-t="${t.id}" aria-pressed="${st.thema === t.id}"><b lang="zh">${t.c}</b><span>${E(t[st.lang])}</span><small>${t.w.filter(w => st.w[w.k]).length}/${t.w.length}</small></button>`; }).join("") + `<p class="hin">${L.recht}</p>`, b => { st.thema = b.dataset.t; }); };
  $("#sich").onclick = () => { blatt(SICHER.titel, "<div></div>", () => {}); const b = $(".blatt"); SICHER.zeige(b.lastElementChild, "haupt", "neben", himmelslichter); b.querySelector(".rund").onclick = start; };
  $("#schrift").onclick = () => blatt(st.lang === "de" ? "Chinesische Schrift" : "Chinese font", Object.entries(SCHRIFT[st.lang]).map(([k, n]) => `<button class="z" data-f="${k}" aria-pressed="${st.schrift === k}"><b class="probe" lang="zh" data-schrift="${k}" style="width:auto">学中文</b><span>${n}</span></button>`).join(""), b => { st.schrift = b.dataset.f; ladeSchrift().then(() => { if ($(".start")) start(); }); });
  $("#stufe").onclick = () => blatt(L.stufe, L.stufen.map((s, i) => i ? `<button class="z" data-s="${i}" aria-pressed="${st.stufe === i}"><span>${s}</span></button>` : "").join(""), b => { st.stufe = +b.dataset.s; });
}
function blatt(t, h, f) { ui.insertAdjacentHTML("beforeend", `<div class="blatt" role="dialog" aria-label="${t}"><div class="oben"><b>${t}</b><button class="rund" aria-label="${L.zu}">${I.x}</button></div>${h}</div>`); const b = $(".blatt"); b.querySelector(".rund").onclick = () => b.remove(); b.querySelectorAll(".z").forEach(z => z.onclick = () => { f(z); sichere(); start(); }); }

{ const alt = bewege; bewege = function (l, dt) { if (!l.fest) return alt(l, dt); alt(l, dt); const o = ortVon(l.a + Math.sin(uhr * .07 + l.i) * .03, l.fest); l.p = [o[0], .6 * l.gr + Math.sin(uhr * .5 + l.i * 2) * .03, o[2]]; }; }
start(); requestAnimationFrame(bild); Promise.all([document.fonts.load("700 80px NSerif", "灯海静"), ladeSchrift()]).then(() => { if ($(".start")) start(); });
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});

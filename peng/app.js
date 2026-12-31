/* 碰 · Pèng: Zeichen fallen als leuchtende Tropfen, zwei passende verschmelzen zu einem Wort. */
"use strict";
const $ = s => document.querySelector(s), ui = $("#ui"), hud = $("#hud"), tx = $("#text").getContext("2d");
const E = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`), zuf = Math.random, wahl = a => a[Math.floor(zuf() * a.length)];
const misch = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(zuf() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const ruhig = matchMedia("(prefers-reduced-motion: reduce)");

/* ---------- Wörter ---------- */
const WORT = new Map(), NACH = new Map(), MIT = new Map();
THEMEN.forEach(t => t.w.forEach(([k, z, p, n, de, en, h]) => { if (!/^[\u4e00-\u9fff]{2,3}$/.test(z) || [...z].length !== n.length) return; const w = { k, z, c: [...z], p: p.split(" "), n: [...n].map(Number), de, en, h: h || 9 }; WORT.set(k, w); (NACH.get(z) || NACH.set(z, []).get(z)).push(w); new Set(w.c).forEach(c => (MIT.get(c) || MIT.set(c, []).get(c)).push(w)); }));
const ALLE = [...WORT.values()];
let st = { lang: (navigator.language || "de").startsWith("de") ? "de" : "en", ton: true, schrift: "klar", stufe: 1, ruhe: false, w: {}, best: 0, spiele: 0 };
try { Object.assign(st, JSON.parse(localStorage.getItem("pg-stand")) || {}); } catch {}
const sichere = () => { try { localStorage.setItem("pg-stand", JSON.stringify(st)); } catch {} };
const heute = () => { const d = new Date(); return Math.floor((d - d.getTimezoneOffset() * 6e4) / 864e5); }, PAUSE = [0, 1, 2, 4, 8, 16, 35, 90];
Musik.an = st.ton;

const DE = { h: "Zwei Zeichen, ein Wort.", u: "Zieh die Tropfen zusammen, die zusammen ein Wort ergeben. Je länger deine Kette, desto lauter die Musik.", los: "Spielen", stufe: "Stufe", stufen: ["", "HSK 1", "bis HSK 2", "bis HSK 3", "bis HSK 4", "bis HSK 5", "bis HSK 6", "alles"], ruhe: "Ruhig", eil: "Mit Tempo", ruheU: "Ruhiges Spiel: Es läuft nie voll.", eilU: "Spiel mit Tempo: Lass es nicht überlaufen.", netz: "Wortnetz", ton: "Ton", an: "an", aus: "aus",
  kette: "Kette", rausch: "Rausch!", fund: "Zufallsfund!", anders: "Andersrum!", nein: "Kein Wort", familie: "Familie", zieh: "Zieh zusammen", voll: "Übergelaufen", punkte: "Punkte", best: "Neuer Rekord!", rekord: b => `Dein Rekord: ${b}`, bilanz: (n, k) => `${n} ${n === 1 ? "Wort" : "Wörter"} verschmolzen, längste Kette ${k}`, noch: "Noch mal", heim: "Start", teile: "Teilen", pause: "Pause", weiter: "Weiterspielen", ende: "Runde beenden", teilT: (p, n) => `碰! ${p} Punkte, ${n} chinesische Wörter verschmolzen. Schaffst du mehr?`, kopiert: "Kopiert. Jetzt irgendwo einfügen.", geht: "Teilen hat nicht geklappt.", netzU: (a, b) => `${a} von ${b} Wörtern entdeckt`, netzL: "Hier wächst dein Wortnetz. Verschmilz dein erstes Wort.", zu: "Schließen", neu: "neu", hoer: "Anhören", von: (a, b) => `${a} von ${b} Wörtern entdeckt`, noDa: "noch nicht entdeckt", tipp: "Tipp ein Zeichen an" };
const EN = { h: "Two characters, one word.", u: "Pull together the drops that make a word. The longer your chain, the bigger the music gets.", los: "Play", stufe: "Level", stufen: ["", "HSK 1", "up to HSK 2", "up to HSK 3", "up to HSK 4", "up to HSK 5", "up to HSK 6", "everything"], ruhe: "Relaxed", eil: "Fast", ruheU: "Relaxed game: it never fills up.", eilU: "Fast game: don't let it overflow.", netz: "Word web", ton: "Sound", an: "on", aus: "off",
  kette: "Chain", rausch: "Rush!", fund: "Lucky find!", anders: "Other way round!", nein: "Not a word", familie: "Family", zieh: "Pull together", voll: "Overflow", punkte: "points", best: "New record!", rekord: b => `Your record: ${b}`, bilanz: (n, k) => `${n} ${n === 1 ? "word" : "words"} fused, longest chain ${k}`, noch: "Play again", heim: "Home", teile: "Share", pause: "Paused", weiter: "Keep playing", ende: "End this round", teilT: (p, n) => `碰! ${p} points, ${n} Chinese words fused. Can you beat that?`, kopiert: "Copied. Paste it anywhere.", geht: "Sharing didn't work.", netzU: (a, b) => `${a} of ${b} words discovered`, netzL: "Your word web grows here. Fuse your first word.", zu: "Close", neu: "new", hoer: "Listen", von: (a, b) => `${a} of ${b} words discovered`, noDa: "not discovered yet", tipp: "Tap a character" };
let L = st.lang === "de" ? DE : EN; const sinn = w => w[st.lang];
const I = { pause: '<svg viewBox="0 0 24 24"><path d="M9 6v12M15 6v12"/></svg>', ohr: '<svg viewBox="0 0 24 24"><path d="M4 9.500v5h3.500L12 18V6L7.500 9.500zM15.500 9a4.500 4.500 0 010 6M18 6.500a8 8 0 010 11"/></svg>', x: '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>' };

/* ---------- Spielfeld ---------- */
const FARBE = [null, "ff6b6f", "ffb938", "3fe0a0", "58b0ff", "cdbdf2"].map(h => h && [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16) / 255)), css = (f, a = 1) => `rgba(${f.map(v => Math.round(v * 255)).join()},${a})`;
const PALETTEN = [["0f0826", "3a0f5c", "0a3560"], ["04182a", "0a4a5e", "3c1660"], ["1f0620", "6a1140", "2a1a78"], ["051c18", "0c5a48", "123a78"], ["200d05", "6e2c14", "541250"], ["080a2c", "1c2f94", "6a1a6a"]].map(p => p.map(h => [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16) / 255)));
let B = 0, H = 0, F = { l: 0, r: 0, u: 0, o: 0, R: 36 };
function mass() {
  B = innerWidth; H = innerHeight; const d = Math.min(2, devicePixelRatio || 1), c = tx.canvas; c.width = B * d; c.height = H * d; tx.setTransform(d, 0, 0, d, 0, 0);
  const b = Math.max(Math.min(B, 340), Math.min(B, H * .56)); F = { l: (B - b) / 2, r: (B + b) / 2, u: H - Math.max(6, parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--sab")) || 0), o: 0, R: Math.min(b * .11, H * .062) };
  F.o = Math.min(H * .29, 190 + F.R * .6); Tropfen.feld = [F.l, F.r]; if (g) g.tr.forEach(t => { t.r = F.R; t.x = Math.max(F.l + t.r, Math.min(F.r - t.r, t.x)); });
}
let g = null; // laufendes Spiel oder Vorführung auf der Startseite
const neuesSpiel = demo => ({ demo, tr: [], aktiv: [], schlange: [], kette: 0, kettenZeit: 0, maxKette: 0, punkte: 0, n: 0, woerter: new Map(), meter: 0, rausch: 0, welle: 0, t: 0, naechst: .5, fus: [], teil: [], schild: [], wahl: [], zeiger: null, voll: 0, letztes: null, familie: 0, seit: 0, aus: false, pause: false, ruck: 0, gezeigt: st.spiele > 0 });

/* ---------- Welches Wort als Nächstes ---------- */
function naechstesWort() {
  g.n++; const da = new Set(g.aktiv.map(a => a.w.k)), reif = g.schlange.filter(q => !da.has(q.w.k)).sort((a, b) => a.bei - b.bei);
  if (g.rausch > 0) { const b = [...g.woerter.values()].map(q => q.w).filter(w => !da.has(w.k)); if (b.length) { const w = wahl(b); g.schlange = g.schlange.filter(q => q.w !== w); return w; } } // im Rausch nur Bekanntes, ohne Pause
  if (!g.demo && reif.length && (reif[0].bei <= g.n || reif.length > 5)) { g.schlange.splice(g.schlange.indexOf(reif[0]), 1); return reif[0].w; }
  const geht = w => !da.has(w.k) && !g.woerter.has(w.k) && !g.schlange.some(q => q.w === w);
  if (!g.demo) { const f = ALLE.filter(w => st.w[w.k] && st.w[w.k][1] <= heute() && geht(w)); if (f.length && (zuf() < .65 || f.length > 40)) return wahl(f); }
  const passt = w => geht(w) && (st.stufe === 7 || w.h <= st.stufe) && (g.demo || !st.w[w.k]);
  if (zuf() < .62) { const nah = new Set([...g.aktiv.flatMap(a => a.w.c), ...(g.letztes ? g.letztes.c : [])]), v = [...nah].flatMap(c => MIT.get(c) || []).filter(passt); if (v.length) return wahl(v); } // Verwandte: gleiches Zeichen
  const frei = ALLE.filter(passt); if (frei.length) return wahl(frei);
  const rest = ALLE.filter(geht); if (!rest.length) return wahl(ALLE); const tief = Math.min(...rest.map(w => w.h)); return wahl(rest.filter(w => w.h === tief));
}
const zeichenTropfen = (w, i, x, y) => ({ c: w.c[i], ton: w.n[i], py: !g.demo && (!st.w[w.k] || st.w[w.k][2] < 2) ? w.p[i] : "", x, y, vx: 0, vy: 0, r: F.R, farbe: FARBE[w.n[i]], alter: 0, glut: 0 });
function bringe(w = naechstesWort()) {
  const neu = !g.demo && !st.w[w.k] && !g.woerter.has(w.k) && g.rausch <= 0, a = { w, t: g.t, neu, py: neu || !st.w[w.k] || st.w[w.k][2] < 2, hoer: !neu && st.w[w.k] && st.w[w.k][2] > 2 && Musik.an && zuf() < .35 };
  g.aktiv.push(a);
  if (neu) { // ganzes Wort zeigen und sprechen, dann reißt es auseinander
    const m = (F.l + F.r) / 2, y = F.o + F.R * 2.1; a.bis = g.t + 2.1; w.c.forEach((_, i) => { const d = zeichenTropfen(w, i, m + (i - (w.c.length - 1) / 2) * F.R * 1.75, y - 60); d.fest = a.bis; d.zy = y; d.paar = w; d.zug = (i - (w.c.length - 1) / 2) || .1; g.tr.push(d); });
    g.vorstellung = { w, bis: a.bis }; Musik.stimme.sag(w.k);
  } else {
    const x = misch([.14, .32, .5, .68, .86]); w.c.forEach((_, i) => { const d = zeichenTropfen(w, i, F.l + (F.r - F.l) * x[i] + zuf() * 8, g.demo ? demoBoden * (.15 + zuf() * .8) : -F.R * (1.2 + i * 1.5)); d.vy = g.demo ? 0 : 160; if (g.demo) { d.vx = zuf() * 60 - 30; d.vy = zuf() * 60 - 30; } g.tr.push(d); });
    if (a.hoer) Musik.stimme.sag(w.k); else Musik.stimme.hole(w.k);
  }
  hudWuensche();
}
function ordne() { // Wörter ohne ihre Zeichen streichen, übrig gebliebene Zeichen bekommen einen Partner
  const frei = g.tr.filter(t => !t.zu), nimm = c => { const i = frei.findIndex(t => t.c === c); if (i < 0) return null; return frei.splice(i, 1)[0]; };
  g.aktiv = g.aktiv.filter(a => { const l = []; for (const c of a.w.c) { const t = nimm(c); if (!t) { frei.push(...l); g.schlange.push({ w: a.w, bei: g.n + 2 }); return false; } l.push(t); } return true; });
  while (frei.length && g.tr.length < Tropfen.MAX - 2) {
    const t = frei.pop(), da = new Set(g.aktiv.map(a => a.w.k)), v = (MIT.get(t.c) || []).filter(w => !da.has(w.k)), gut = v.filter(w => st.w[w.k] || g.woerter.has(w.k)), ok = v.filter(w => st.stufe === 7 || w.h <= st.stufe), w = wahl(gut.length ? gut : ok.length ? ok : v);
    if (!w) { t.weg = true; continue; }
    g.schlange = g.schlange.filter(q => q.w !== w); g.aktiv.push({ w, t: g.t, py: !st.w[w.k] || st.w[w.k][2] < 2 }); let ueber = false;
    w.c.forEach((c, i) => { if (c === t.c && !ueber) { ueber = true; return; } const j = frei.findIndex(f => f.c === c); if (j >= 0) { frei.splice(j, 1); return; } const d = zeichenTropfen(w, i, F.l + F.R + zuf() * (F.r - F.l - 2 * F.R), g.demo ? demoBoden * .3 : -F.R * (1 + i)); g.tr.push(d); });
  }
  g.tr = g.tr.filter(t => !t.weg);
}

/* ---------- Verbinden ---------- */
const unter = (x, y, ohne = []) => { let b = null, m = 1e9; for (const t of g.tr) { if (t.zu || t.fest || ohne.includes(t)) continue; const d = Math.hypot(t.x - x, t.y - y); if (d < t.r * 1.28 && d < m) { m = d; b = t; } } return b; };
function greif(t) { g.wahl.push(t); Musik.greif(t.ton, g.wahl.length - 1); if (navigator.vibrate) navigator.vibrate(8); pruefe(); }
function pruefe() {
  const l = g.wahl, s = l.map(t => t.c).join(""); if (l.length < 2) return;
  const v = NACH.get(s), a = g.aktiv.find(a => a.w.z === s), w = a ? a.w : v && v[0]; const laenger = g.aktiv.some(a => a.w.z !== s && a.w.z.startsWith(s));
  if (w && (a || !laenger)) return verschmilz(l, w, a);
  if (laenger) return;
  const m = l.reduce((p, t) => [p[0] + t.x / l.length, p[1] + t.y / l.length], [0, 0]), um = NACH.has(l.map(t => t.c).reverse().join(""));
  for (const t of l) { const d = Math.hypot(t.x - m[0], t.y - m[1]) || 1; t.vx += (t.x - m[0]) / d * 420; t.vy += (t.y - m[1]) / d * 420 - 80; }
  g.wahl = []; Musik.dumpf(); g.ruck = 1; if (navigator.vibrate) navigator.vibrate([20, 40, 20]);
  if (!um) { g.kette = 0; g.kettenZeit = 0; g.familie = 0; hudKette(); musikStufe(); }
  g.schild.push({ t: 0, d: .95, x: m[0], y: m[1] - F.R, gr: 24, z: um ? L.anders : L.nein, farbe: "#fff" });
}
function verschmilz(l, w, a) {
  l.forEach(t => { t.zu = true; t.ax = t.x; t.ay = t.y; }); const x = l.reduce((s, t) => s + t.x, 0) / l.length, y = l.reduce((s, t) => s + t.y, 0) / l.length;
  g.fus.push({ l, w, a, t: 0, x, y }); g.wahl = []; if (a) g.aktiv.splice(g.aktiv.indexOf(a), 1);
}
function knall({ l, w, a, x, y }) {
  g.tr = g.tr.filter(t => !l.includes(t)); const kraft = g.rausch > 0 ? 1.25 : 1;
  Tropfen.wellen.push({ x, y, t: 0, k: kraft }); if (Tropfen.wellen.length > 5) Tropfen.wellen.shift();
  for (const t of g.tr) { if (t.fest) continue; const dx = t.x - x, dy = t.y - y, d = Math.hypot(dx, dy) || 1, k = Math.max(0, 1 - d / (F.R * 8)) * 620 * kraft; t.vx += dx / d * k; t.vy += dy / d * k - k * .35; }
  const n = ruhig.matches ? 8 : g.demo ? 26 : 46; for (let i = 0; i < n; i++) { const t = l[i % l.length], q = zuf() * 6.283, v = 90 + zuf() * zuf() * 760; g.teil.push({ x, y, vx: Math.cos(q) * v, vy: Math.sin(q) * v - 90, t: 0, d: .45 + zuf() * .75, r: 1.5 + zuf() * 5.5, f: t.farbe }); }
  if (g.demo) { g.schild.push({ t: 0, d: 2.1, x, y, gr: F.R * 1.5, z: w.z, p: w.p.join(""), s: sinn(w) }); return ordne(); }
  g.schild.forEach(s => s.t = Math.max(s.t, s.d - .16));
  g.kette++; g.kettenZeit = st.ruhe ? 20 : 11; g.maxKette = Math.max(g.maxKette, g.kette); g.seit = g.t; g.gezeigt = true;
  const gem = g.letztes && g.letztes !== w && w.c.find(c => g.letztes.c.includes(c)); g.familie = gem ? g.familie + 1 : 0; g.letztes = w;
  let p = 10 * w.c.length * Math.min(8, g.kette) * (g.rausch > 0 ? 3 : 1); if (gem) p += 30 * g.familie; if (!a) p += 50; g.punkte += p;
  g.schild.push({ t: 0, d: 1.75, x, y, gr: F.R * 1.65, z: w.z, p: w.p.join(""), s: sinn(w), plus: `+${p}`, extra: gem ? `${L.familie} ${gem} ×${g.familie + 1}` : a ? "" : L.fund });
  const alt = g.woerter.get(w.k) || { w, mal: 0, neu: !st.w[w.k] }; alt.mal++; g.woerter.set(w.k, alt);
  const e = st.w[w.k] || [0, 0, 0], h = heute(); if (e[1] <= h && !(a && a.hilfe && e[0] > 0)) { e[0] = Math.min(PAUSE.length - 1, e[0] + 1); e[1] = h + PAUSE[e[0]]; } e[2]++; st.w[w.k] = e; sichere();
  if (alt.neu && alt.mal < 4 && !g.schlange.some(q => q.w === w)) g.schlange.push({ w, bei: g.n + [0, 3, 7, 15][alt.mal] });
  if (g.rausch <= 0) { g.meter = Math.min(1, g.meter + (g.kette >= 5 ? .17 : g.kette > 1 ? .125 : .09)); if (g.meter >= 1) rauschAn(); }
  Musik.boom(g.kette - 1, g.rausch > 0); Musik.stimme.sag(w.k); if (navigator.vibrate) navigator.vibrate(18); musikStufe(); ordne(); hudWuensche(); hudKette(true); hudPunkte();
}
function rauschAn() { g.rausch = 11; Musik.rausch = true; Musik.steig(); g.voll = 0; g.schild.push({ t: 0, d: 1.6, x: (F.l + F.r) / 2, y: H * .5, gr: F.R * 1.9, z: L.rausch }); let n = 0; while (g.aktiv.length < 6 && g.tr.length < 30 && n++ < 6) { const b = [...g.woerter.values()].map(q => q.w).filter(w => !g.aktiv.some(a => a.w === w)); if (!b.length) break; g.schlange = g.schlange.filter(q => q.w !== b[0]); bringe(wahl(b)); } }
function rauschAus() { Musik.rausch = false; g.meter = 0; g.welle++; hudMeter(); musikStufe(); }
const musikStufe = () => { Musik.stufe = g.demo ? 0 : Math.min(4, g.kette >= 9 ? 4 : g.kette >= 5 ? 3 : g.kette >= 2 ? 2 : 1); };

/* ---------- Bewegung ---------- */
let demoBoden = 300;
function schritt(dt) {
  const boden = g.demo ? demoBoden : F.u, schwer = g.demo ? 0 : g.rausch > 0 ? -90 : 1150, tr = g.tr.filter(t => !t.zu && !t.fest);
  for (const t of tr) {
    t.vy += schwer * dt; if (g.rausch > 0 || g.demo) { t.vx += Math.sin(g.t * .9 + t.y * .02) * 26 * dt; t.vy += Math.cos(g.t * .8 + t.x * .02) * 26 * dt; }
    const br = Math.pow(g.demo ? .75 : g.rausch > 0 ? .3 : .55, dt); t.vx *= br; t.vy *= br; const v = Math.hypot(t.vx, t.vy); if (v > 1500) { t.vx *= 1500 / v; t.vy *= 1500 / v; } t.x += t.vx * dt; t.y += t.vy * dt;
  }
  const deckel = g.rausch > 0 ? F.o + 4 : g.demo ? 20 : -1e9;
  for (let k = 0; k < 3; k++) {
    for (let i = 0; i < tr.length; i++) for (let j = i + 1; j < tr.length; j++) {
      const a = tr[i], b = tr[j], dx = b.x - a.x, dy = b.y - a.y, m = (a.r + b.r) * 1.0; if (Math.abs(dx) > m || Math.abs(dy) > m) continue; const d = Math.hypot(dx, dy) || .01; if (d >= m) continue;
      const nx = dx / d, ny = dy / d, u = (m - d) * .5 * .82; a.x -= nx * u; a.y -= ny * u; b.x += nx * u; b.y += ny * u; const v = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny; if (v < 0) { const s = -v * .58; a.vx -= nx * s; a.vy -= ny * s; b.vx += nx * s; b.vy += ny * s; if (v < -260 && k === 0 && !g.demo) Musik.platsch(-v / 9000); }
    }
    for (const t of tr) { if (t.x < F.l + t.r) { t.x = F.l + t.r; t.vx = Math.abs(t.vx) * .4; } if (t.x > F.r - t.r) { t.x = F.r - t.r; t.vx = -Math.abs(t.vx) * .4; } if (t.y > boden - t.r) { t.y = boden - t.r; t.vy = -Math.abs(t.vy) * .22; t.vx *= .97; } if (t.y < deckel + t.r) { t.y += (deckel + t.r - t.y) * .2; t.vy = Math.max(t.vy, 0); } }
  }
}
function lauf(dt) {
  g.t += dt; for (let r = dt; r > 0; r -= 1 / 120) schritt(Math.min(r, 1 / 120));
  for (const t of g.tr) { t.alter += dt; t.glut *= Math.pow(.02, dt); if (t.fest) { t.y += (t.zy - t.y) * Math.min(1, dt * 9); if (g.t >= t.fest) { t.fest = 0; t.vx = t.zug * 520 + (zuf() - .5) * 90; t.vy = -190; } } }
  if (g.vorstellung && g.t >= g.vorstellung.bis) { const v = g.vorstellung; g.vorstellung = null; Musik.dumpf(); g.seit = g.t; Tropfen.wellen.push({ x: (F.l + F.r) / 2, y: F.o + F.R * 2, t: .1, k: .6 }); hudWuensche(); if (!g.gezeigt) g.finger = v.w; }
  for (const f of g.fus) { f.t += dt / .15; const e = Math.min(1, f.t), q = e * e; f.l.forEach((t, i) => { const o = (i - (f.l.length - 1) / 2) * F.R * .5; t.x = t.ax + (f.x + o - t.ax) * q; t.y = t.ay + (f.y - t.ay) * q; t.glut = q; }); }
  const reif = g.fus.filter(f => f.t >= 1); g.fus = g.fus.filter(f => f.t < 1); reif.forEach(knall);
  for (const p of g.teil) { p.t += dt; p.vy += 520 * dt; const k = Math.pow(.18, dt); p.vx *= k; p.vy *= k; p.x += p.vx * dt; p.y += p.vy * dt; } g.teil = g.teil.filter(p => p.t < p.d);
  for (const s of g.schild) s.t += dt; g.schild = g.schild.filter(s => s.t < s.d); g.ruck = Math.max(0, g.ruck - dt * 4);
  Tropfen.wellen.forEach(w => w.t += dt); Tropfen.wellen = Tropfen.wellen.filter(w => w.t < 1);
  if (g.aus) return;
  if (g.demo) { g.naechst -= dt; if (g.aktiv.length < Math.min(6, Math.round(demoBoden * (F.r - F.l) / (F.R * F.R * 26)))) bringe(); else if (g.naechst < 0 && !g.fus.length) { g.naechst = 2.5; const a = wahl(g.aktiv), l = []; for (const c of a.w.c) { const t = g.tr.find(t => t.c === c && !t.zu && !l.includes(t)); if (t) l.push(t); } if (l.length === a.w.c.length) verschmilz(l, a.w, a); } return; }
  if (g.kette && !g.vorstellung) { g.kettenZeit -= dt; if (g.kettenZeit <= 0) { g.kette = 0; g.familie = 0; hudKette(); musikStufe(); } }
  if (g.rausch > 0) { g.rausch -= dt; if (g.rausch <= 0) rauschAus(); }
  if (!g.vorstellung && g.fus.length === 0) {
    g.naechst -= dt * (g.rausch > 0 ? .4 : 1); const wenig = g.aktiv.length < (g.n < 4 ? g.n + 1 : g.rausch > 0 ? 7 : Math.min(7, 4 + g.welle)), platz = g.tr.length < Tropfen.MAX - 3 && !(st.ruhe && g.aktiv.length >= 6);
    if (platz && !(g.finger && g.aktiv.length) && ((wenig && g.t - g.seit > .35) || g.naechst <= 0)) { bringe(); g.naechst = Math.max(1.9, 6.6 - g.welle * .7 - g.n * .025); }
  }
  // Hilfe: nach einer Weile leuchten die Tropfen des ältesten Wortes
  const alt = g.aktiv[0]; if (alt && !g.vorstellung && g.t - Math.max(g.seit, alt.t) > (alt.neu ? 7 : 10)) { alt.hilfe = true; const l = [...g.tr]; for (const c of alt.w.c) { const i = l.findIndex(t => t.c === c && !t.zu && !t.fest); if (i >= 0) { l[i].glut = Math.max(l[i].glut, .5 + .5 * Math.sin(g.t * 5)); l.splice(i, 1); } } }
  if (!st.ruhe && g.rausch <= 0) { const hoch = g.tr.some(t => !t.fest && !t.zu && t.alter > 1.8 && t.y - t.r < F.o && Math.abs(t.vy) < 130); g.voll = Math.max(0, g.voll + (hoch ? dt : -dt * 1.5)); if (g.voll > 4) schluss(true); }
}

/* ---------- Zeichnen ---------- */
let letzte = 0, puls = 0;
function bild(jetzt) {
  requestAnimationFrame(bild); const roh = Math.min(.5, (jetzt - letzte) / 1000 || .016), dt = Math.min(.05, roh); letzte = jetzt; if (document.hidden || !g) return;
  if (netz) { maleNetz(dt); return; }
  if (!g.pause) lauf(dt);
  puls += (Musik.puls() - puls) * .5; const pal = PALETTEN[g.welle % PALETTEN.length]; Tropfen.farben.forEach((c, i) => c.forEach((_, k) => c[k] += (pal[i][k] - c[k]) * Math.min(1, dt * 1.3)));
  Tropfen.takt = ruhig.matches ? 0 : puls * (g.demo ? .3 : .25 + Musik.stufe * .19); Tropfen.rausch += ((g.rausch > 0 ? 1 : 0) - Tropfen.rausch) * Math.min(1, dt * 4); Tropfen.gefahr += (Math.min(1, g.voll / 4) - Tropfen.gefahr) * Math.min(1, dt * 5); Tropfen.linie = g.demo || st.ruhe || g.aus ? 0 : F.o;
  g.wahl.forEach(t => t.glut = 1); const f = []; for (let i = 1; i < g.wahl.length; i++) f.push([g.wahl[i - 1].x, g.wahl[i - 1].y, g.wahl[i].x, g.wahl[i].y]); if (g.vorstellung) { const l = g.tr.filter(t => t.fest); for (let i = 1; i < l.length; i++) f.push([l[i - 1].x, l[i - 1].y, l[i].x, l[i].y]); }
  if (g.zeiger && g.wahl.length && g.zeiger.weit) { const a = g.wahl[g.wahl.length - 1], z = g.zeiger.ziel || g.zeiger; if (g.zeiger.ziel) g.zeiger.ziel.glut = .8; f.push([a.x, a.y, z.x, z.y]); }
  Tropfen.faeden = f; Tropfen.liste = g.tr; Tropfen.male(jetzt / 1000, roh); schrift(jetzt / 1000);
  if (!g.demo) { const i = hud.querySelector(".kette i"); if (i) i.style.transform = `scaleX(${Math.max(0, g.kettenZeit / (st.ruhe ? 20 : 11))})`; if (g.rausch > 0) hudMeter(g.rausch / 11); }
}
const SCHRIFT = { de: { klar: "Druckschrift", hand: "Handschrift", notiz: "Schnell notiert" }, en: { klar: "Printed", hand: "Handwriting", notiz: "Quick notes" } }, HAN = { klar: "SHS", hand: "Hand", notiz: "Notiz" };
const ladeSchrift = () => { document.documentElement.dataset.schrift = st.schrift; return document.fonts.load(`700 40px ${HAN[st.schrift]}`, "学中文"); };
const schr = () => HAN[st.schrift] + ", SHS, 'PingFang SC', 'Microsoft YaHei', sans-serif"; // für Texte auf der Zeichenfläche
function schrift(t) {
  tx.clearRect(0, 0, B, H); tx.textAlign = "center"; tx.textBaseline = "alphabetic"; tx.lineCap = "round";
  if (!Tropfen.gl) for (const d of g.tr) { tx.fillStyle = css(d.farbe); tx.beginPath(); tx.arc(d.x, d.y, d.r, 0, 7); tx.fill(); }
  if (g.rausch > 0 && !g.aus) { tx.globalCompositeOperation = "lighter"; for (const a of g.aktiv.slice(0, 6)) { const l = [], v = [...g.tr]; for (const c of a.w.c) { const i = v.findIndex(d => d.c === c && !d.zu && !d.fest); if (i >= 0) l.push(...v.splice(i, 1)); } for (let i = 1; i < l.length; i++) { const p = l[i - 1], q = l[i], mx = (p.x + q.x) / 2 + Math.sin(t * 3 + i) * 22, my = (p.y + q.y) / 2 + Math.cos(t * 2.6) * 22; for (const [b, al] of [[7, .14], [2, .8]]) { tx.strokeStyle = `rgba(255,240,200,${al})`; tx.lineWidth = b; tx.beginPath(); tx.moveTo(p.x, p.y); tx.quadraticCurveTo(mx, my, q.x, q.y); tx.stroke(); } } } tx.globalCompositeOperation = "source-over"; }
  const wackel = g.ruck > 0 ? Math.sin(t * 70) * 3 * g.ruck : 0;
  for (const d of g.tr) { const py = d.py && d.r > 26; tx.fillStyle = "#170a28"; tx.font = `700 ${d.r * (py ? .98 : 1.12)}px ${schr()}`; tx.fillText(d.c, d.x + wackel, d.y + d.r * (py ? .28 : .41)); if (py) { tx.font = `700 ${d.r * .37}px ${schr()}`; tx.fillText(d.py, d.x + wackel, d.y + d.r * .7); } }
  tx.globalCompositeOperation = "lighter"; for (const p of g.teil) { const a = 1 - p.t / p.d; tx.fillStyle = css(p.f, a * .25); tx.beginPath(); tx.arc(p.x, p.y, p.r * 2.6 * a, 0, 7); tx.fill(); tx.fillStyle = css(p.f.map(v => v * .5 + .5), a); tx.beginPath(); tx.arc(p.x, p.y, p.r * a, 0, 7); tx.fill(); } tx.globalCompositeOperation = "source-over";
  tx.shadowColor = "rgba(10,4,26,.9)"; tx.shadowBlur = 16;
  if (g.vorstellung) { const w = g.vorstellung.w, m = (F.l + F.r) / 2, y = F.o + F.R * 4.1; tx.fillStyle = "#fff"; zeile(sinn(w), m, y, 25, 700); }
  for (const s of g.schild) {
    const e = Math.min(1, s.t / .16), a = Math.min(1, (s.d - s.t) / .35), gr = s.gr * (1 + .35 * Math.sin(e * Math.PI)) * (.4 + .6 * e); tx.globalAlpha = a; tx.fillStyle = s.farbe || "#fff"; tx.font = `700 ${gr}px ${schr()}`; const br = Math.min((F.r - F.l) / 2 - 8, Math.max(tx.measureText(s.z).width / 2 + 10, s.s ? 78 : 0)), x = Math.max(F.l + br, Math.min(F.r - br, s.x)), y = Math.max(F.o + F.R * 1.6, Math.min(H - 84, s.y)) - s.t * 16;
    tx.fillText(s.z, x, y); if (s.p) { tx.fillStyle = "#ffe3a3"; zeile(s.p, x, y + 27, 21, 700); tx.fillStyle = "#fff"; zeile(s.s, x, y + 51, 19, 700); }
    if (s.plus) { tx.fillStyle = "#ffc247"; zeile(s.extra ? `${s.plus}  ${s.extra}` : s.plus, x, y - s.gr * 1.02, 21, 700); }
  } tx.globalAlpha = 1;
  if (g.finger && !g.vorstellung) { // erster Zug: Finger zeigt, wie es geht
    const l = g.finger.c.map(c => g.tr.find(d => d.c === c && !d.zu)); if (g.gezeigt || l.some(x => !x)) g.finger = null; else if (l[0] !== l[1]) { const k = (t * .55) % 1, e = Math.min(1, Math.max(0, (k - .15) / .55)), q = e * e * (3 - 2 * e), x = l[0].x + (l[1].x - l[0].x) * q, y = l[0].y + (l[1].y - l[0].y) * q; tx.strokeStyle = "rgba(255,255,255,.8)"; tx.lineWidth = 4; tx.setLineDash([2, 11]); tx.beginPath(); tx.moveTo(l[0].x, l[0].y); tx.lineTo(x, y); tx.stroke(); tx.setLineDash([]); tx.fillStyle = "rgba(255,255,255,.9)"; tx.beginPath(); tx.arc(x, y, 13, 0, 7); tx.fill(); tx.fillStyle = "#fff"; zeile(L.zieh, (F.l + F.r) / 2, F.o + F.R * 2.6, 24, 700); }
  }
  tx.shadowBlur = 0;
}
function zeile(s, x, y, gr, d) { tx.font = `${d} ${gr}px ${schr()}`; const m = F.r - F.l - 24, b = tx.measureText(s).width; if (b > m) tx.font = `${d} ${gr * m / b}px ${schr()}`; const h = Math.min(b, m) / 2 + 8; tx.fillText(s, Math.max(F.l + h, Math.min(F.r - h, x)), y); }

/* ---------- Finger ---------- */
const flaeche = $("#text");
flaeche.addEventListener("pointerdown", e => {
  Musik.wecke(); if (netz) return netzAn(e); if (!g || g.demo || g.pause || g.aus || g.zeiger) return; const t = unter(e.clientX, e.clientY, g.wahl), selbst = !t && unter(e.clientX, e.clientY); try { flaeche.setPointerCapture(e.pointerId); } catch {}
  if (selbst) { g.wahl = []; return; } if (!t) { g.wahl = []; return; } const vorher = g.wahl.length; greif(t); g.zeiger = g.wahl.length > vorher || g.wahl.length ? { id: e.pointerId, x: e.clientX, y: e.clientY, sx: e.clientX, sy: e.clientY, weit: false, ziel: null } : null;
});
flaeche.addEventListener("pointermove", e => { if (netz) return netzZieh(e); const z = g && g.zeiger; if (!z || z.id !== e.pointerId) return; z.x = e.clientX; z.y = e.clientY; if (Math.hypot(z.x - z.sx, z.y - z.sy) > F.R * .7) z.weit = true; z.ziel = z.weit ? unter(z.x, z.y, g.wahl) : null; });
const losgelassen = e => { if (netz) return netzLos(e); const z = g && g.zeiger; if (!z || z.id !== e.pointerId) return; g.zeiger = null; if (g.aus || !g.wahl.length) return; if (z.ziel && e.type === "pointerup" && g.tr.includes(z.ziel) && !z.ziel.zu) greif(z.ziel); else if (z.weit) g.wahl = []; };
flaeche.addEventListener("pointerup", losgelassen); flaeche.addEventListener("pointercancel", losgelassen);
addEventListener("pointerdown", () => Musik.wecke(), true); addEventListener("pointerup", () => Musik.wecke(), true); // iOS entsperrt Ton erst beim Loslassen
addEventListener("keydown", e => { if (e.key === "Escape") { if (netz || !g.demo && g.aus) start(); else if (!g.demo) g.pause ? weiter() : pause(); } });
document.addEventListener("visibilitychange", () => { if (document.hidden) { Musik.zu(); if (g && !g.demo && !g.aus && !g.pause) pause(); } });
addEventListener("pagehide", () => Musik.zu()); addEventListener("resize", mass);

/* ---------- Anzeige ---------- */
function hudAn() { hud.hidden = false; hud.innerHTML = `<div class="oben"><div class="punkte">0</div><div class="kette"><span></span><i></i></div><button class="rund" aria-label="${L.pause}">${I.pause}</button></div><div class="meter"><i></i></div><div class="wuensche"></div>`; hud.querySelector(".rund").onclick = pause; }
const hudPunkte = () => { hud.querySelector(".punkte").textContent = g.punkte; hudMeter(); }, hudMeter = (r = g.meter) => { const m = hud.querySelector(".meter"); m.classList.toggle("voll", g.rausch > 0); m.firstChild.style.width = r * 100 + "%"; };
function hudKette(stoss) { const k = hud.querySelector(".kette"); if (!k) return; k.classList.toggle("da", g.kette > 1); if (g.kette > 1) k.firstChild.textContent = `${L.kette} ×${Math.min(8, g.kette) * (g.rausch > 0 ? 3 : 1)}`; if (stoss) { k.classList.remove("stoss"); k.offsetWidth; k.classList.add("stoss"); } }
function hudWuensche() {
  if (g.demo) return; const f = hud.querySelector(".wuensche"), l = g.aktiv.filter(a => !(g.vorstellung && g.vorstellung.w === a.w)).slice(0, 3), da = new Map([...f.children].map(k => [k.dataset.k, k])), soll = new Set(l.map(a => a.w.k));
  da.forEach((k, id) => { if (!soll.has(id)) k.remove(); });
  l.forEach(a => { if (da.has(a.w.k)) return; const b = document.createElement("button"), s = sinn(a.w); b.className = "wunsch" + (s.length > 17 ? " lang" : ""); b.dataset.k = a.w.k; b.setAttribute("aria-label", `${L.hoer}: ${s}`); b.innerHTML = a.hoer ? I.ohr : `<span>${E(s)}</span>${a.py ? `<small>${E(a.w.p.join(""))}</small>` : ""}`; b.onclick = () => { Musik.stimme.sag(a.w.k); if (a.hoer) { a.hoer = false; a.hilfe = true; b.innerHTML = `<span>${E(s)}</span>`; } }; f.append(b); });
}
let sT; const sagt = t => { const s = $("#sagt"); s.textContent = t; s.classList.add("da"); clearTimeout(sT); sT = setTimeout(() => s.classList.remove("da"), 2400); };
const blatt = (k, h) => { ui.innerHTML = `<div class="${k}">${h}</div>`; return ui.firstChild; }, klick = (s, f) => { const e = ui.querySelector(s); if (e) e.onclick = f; };

function start() {
  netz = null; document.documentElement.lang = st.lang; hud.hidden = true; if (!g || !g.demo) { g = neuesSpiel(true); Tropfen.wellen = []; } Musik.rausch = false; Musik.stufe = 0; Musik.laeuft = true;
  blatt("start", `<div class="name"><b lang="zh">碰</b><span>Pèng</span></div><h1>${L.h}</h1><p>${L.u}</p><button class="haupt" id="los">${L.los}</button><div class="leiste"><button id="stufe">${L.stufe}: <b>${L.stufen[st.stufe]}</b></button><button id="ruhe"><b>${st.ruhe ? L.ruhe : L.eil}</b></button></div><div class="leiste vier"><button id="schrift">${st.lang === "de" ? "Schrift" : "Font"}: <span lang="zh">学</span></button><button id="netz">${L.netz}</button><button id="sich">${SICHER.titel}</button><button id="ton">${L.ton}: ${st.ton ? L.an : L.aus}</button><button id="spr">${st.lang === "de" ? "English" : "Deutsch"}</button></div><p class="unter" style="font-size:13px;margin-top:14px">${st.lang === "de" ? "Die Stimme ist computererzeugt (KI, Microsoft Azure)." : "The voice is computer-generated (AI, Microsoft Azure)."}</p>`);
  demoBoden = Math.max(150, ui.firstChild.offsetTop - 14); klick("#los", spiele); klick("#netz", netzSeite); klick("#stufe", stufen); klick("#schrift", schriften);
  klick("#sich", sichern); klick("#ruhe", () => { st.ruhe = !st.ruhe; sichere(); start(); sagt(st.ruhe ? L.ruheU : L.eilU); }); klick("#spr", () => { st.lang = st.lang === "de" ? "en" : "de"; L = st.lang === "de" ? DE : EN; sichere(); start(); });
  klick("#ton", () => { st.ton = Musik.an = !st.ton; sichere(); if (st.ton) Musik.wecke(); else Musik.zu(); start(); });
}
const SICHER = Sicherung("peng", "Pèng", st, WORT, sichere, ["best", "spiele"]);
function sichern() { blatt("blatt", `<h2>${SICHER.titel}</h2><div style="margin-top:14px"></div><div class="leiste" style="grid-template-columns:1fr"><button id="zurueck">${L.zu}</button></div>`); SICHER.zeige(ui.querySelector("h2 + div"), "haupt", "neben"); klick("#zurueck", start); }
function schriften() {
  blatt("blatt", `<h2>${st.lang === "de" ? "Chinesische Schrift" : "Chinese font"}</h2><div class="liste">${Object.entries(SCHRIFT[st.lang]).map(([k, n]) => `<button data-f="${k}" aria-pressed="${st.schrift === k}"><b class="probe" lang="zh" data-schrift="${k}">学中文</b><span>${n}</span></button>`).join("")}</div>`);
  ui.querySelectorAll("[data-f]").forEach(b => b.onclick = () => { st.schrift = b.dataset.f; sichere(); ladeSchrift(); start(); });
}
function stufen() { blatt("blatt", `<h2>${L.stufe}</h2><div class="liste">${L.stufen.map((s, i) => i ? `<button data-s="${i}" aria-pressed="${st.stufe === i}"><b style="font-size:20px">${s}</b></button>` : "").join("")}</div>`); ui.querySelectorAll("[data-s]").forEach(b => b.onclick = () => { st.stufe = +b.dataset.s; sichere(); g = null; start(); }); }
function spiele() { ui.innerHTML = ""; g = neuesSpiel(false); Tropfen.wellen = [{ x: B / 2, y: H * .5, t: 0, k: 1 }]; Musik.laeuft = true; Musik.rausch = false; Musik.stufe = 1; hudAn(); Musik.steig(); }
function pause() { if (g.pause || g.aus) return; g.pause = true; g.wahl = []; g.zeiger = null; Musik.laeuft = false; blatt("blatt", `<h2>${L.pause}</h2><p class="unter" style="margin-bottom:22px">${g.punkte} ${L.punkte}</p><button class="haupt" id="weiter">${L.weiter}</button><div class="leiste"><button id="ende">${L.ende}</button><button id="heim">${L.heim}</button></div>`); klick("#weiter", weiter); klick("#ende", () => { g.pause = false; schluss(false); }); klick("#heim", start); }
function weiter() { ui.innerHTML = ""; g.pause = false; Musik.laeuft = true; }
function schluss(voll) {
  if (g.aus) return; g.aus = true; g.wahl = []; g.zeiger = null; g.rausch = 0; Musik.rausch = false; Musik.stufe = 0; Musik.ende(); const s = g, neu = g.punkte > st.best; if (neu) st.best = g.punkte; if (g.woerter.size) st.spiele++; sichere(); hud.hidden = true;
  const l = [...s.tr]; l.forEach((t, i) => setTimeout(() => { if (g !== s) return; s.tr = s.tr.filter(x => x !== t); for (let k = 0; k < 9; k++) { const q = zuf() * 6.28, v = 80 + zuf() * 380; s.teil.push({ x: t.x, y: t.y, vx: Math.cos(q) * v, vy: Math.sin(q) * v - 120, t: 0, d: .5 + zuf() * .6, r: 2 + zuf() * 5, f: t.farbe }); } }, 200 + i * 38));
  setTimeout(() => { if (g === s) bilanz(s, voll, neu); }, 700 + l.length * 38);
}
function bilanz(s, voll, neu) {
  let mal = 0; s.woerter.forEach(w => mal += w.mal);
  blatt("blatt", `<h2>${voll ? L.voll : L.ende.replace(/.*/, L.punkte)}</h2><div class="zahl">${s.punkte}</div><p>${neu && s.punkte ? `<b style="color:var(--gelb)">${L.best}</b>` : L.rekord(st.best)}</p><p class="unter">${L.bilanz(mal, s.maxKette)}</p><div class="liste">${[...s.woerter.values()].sort((a, b) => b.neu - a.neu).map(({ w, neu }) => wortZeile(w, neu)).join("")}</div><button class="haupt" id="noch">${L.noch}</button><div class="leiste drei"><button id="heim">${L.heim}</button><button id="netz">${L.netz}</button><button id="teile">${L.teile}</button></div>`);
  hoerbar(); klick("#noch", spiele); klick("#heim", start); klick("#netz", netzSeite); klick("#teile", () => teile(L.teilT(s.punkte, mal)));
}
const wortZeile = (w, neu) => `<button data-k="${w.k}"><b lang="zh">${E(w.z)}</b><span><i>${E(w.p.join(""))}</i>${neu ? ` <small style="display:inline;color:var(--gelb)">${L.neu}</small>` : ""}<small>${E(sinn(w))}</small></span></button>`, hoerbar = () => ui.querySelectorAll("[data-k]").forEach(b => b.onclick = () => Musik.stimme.sag(b.dataset.k));
async function teile(text) {
  const url = location.origin + location.pathname.replace(/index\.html$/, ""); if (navigator.share) try { return await navigator.share({ text, url }); } catch (e) { if (e.name === "AbortError") return; }
  try { await navigator.clipboard.writeText(`${text} ${url}`); sagt(L.kopiert); } catch { sagt(L.geht); }
}

/* ---------- Wortnetz: entdeckte Wörter verbinden ihre Zeichen ---------- */
let netz = null;
function netzSeite() {
  const w = ALLE.filter(w => st.w[w.k]), kn = new Map(), ka = []; hud.hidden = true; if (!g || !g.demo) g = neuesSpiel(true);
  w.forEach(x => x.c.forEach((c, i) => { let k = kn.get(c); if (!k) { const nach = i && kn.get(x.c[i - 1]), q = zuf() * 6.28, r = nach ? 60 : 40 + Math.sqrt(kn.size) * 52; k = { c, x: (nach ? nach.x : 0) + Math.cos(q) * r, y: (nach ? nach.y : 0) + Math.sin(q) * r, vx: 0, vy: 0, n: 0, f: FARBE[x.n[i]] }; kn.set(c, k); } k.n++; if (i && x.c[i - 1] !== c) ka.push([kn.get(x.c[i - 1]), k]); }));
  netz = { l: [...kn.values()], ka, x: 0, y: 0, s: 1, heiss: 1, f: new Map(), weg: 0, d: 0, auto: true }; for (let i = 0; i < (kn.size > 500 ? 25 : 130); i++) netzKraft();
  blatt("netzkopf", `<button class="rund" id="zu" aria-label="${L.zu}">${I.x}</button><p>${L.netz}<small>${w.length ? L.netzU(w.length, ALLE.length) : L.netzL}</small></p><span class="rund"></span>`); klick("#zu", start);
}
function netzKraft() {
  const { l, ka } = netz, h = netz.heiss; if (h < .02) return; netz.heiss *= .986; const zellen = new Map(), Z = 130; l.forEach(k => { const s = Math.floor(k.x / Z) + "," + Math.floor(k.y / Z); (zellen.get(s) || zellen.set(s, []).get(s)).push(k); });
  for (const k of l) { const i = Math.floor(k.x / Z), j = Math.floor(k.y / Z); for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) for (const q of zellen.get((i + a) + "," + (j + b)) || []) { if (q === k) continue; const dx = k.x - q.x, dy = k.y - q.y, d2 = dx * dx + dy * dy + 20; if (d2 < Z * Z) { const s = 1500 / d2; k.vx += dx * s * .1; k.vy += dy * s * .1; } } k.vx -= k.x * .0035; k.vy -= k.y * .0035; }
  for (const [a, b] of ka) { const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, s = (d - 74) * .05 / d; a.vx += dx * s; a.vy += dy * s; b.vx -= dx * s; b.vy -= dy * s; }
  for (const k of l) { k.x += k.vx * h; k.y += k.vy * h; k.vx *= .72; k.vy *= .72; }
}
function maleNetz(dt) {
  netzKraft(); const n = netz; Tropfen.liste = []; Tropfen.faeden = []; Tropfen.linie = 0; Tropfen.gefahr = 0; Tropfen.rausch *= .9; Tropfen.takt = ruhig.matches ? 0 : Musik.puls() * .15; Tropfen.male(performance.now() / 1000, dt);
  if (n.auto && n.l.length) { let a = 1e9, b = -1e9, c = 1e9, d = -1e9; n.l.forEach(k => { a = Math.min(a, k.x); b = Math.max(b, k.x); c = Math.min(c, k.y); d = Math.max(d, k.y); }); const s = Math.min(1.5, (B - 60) / (b - a + 70), (H - 190) / (d - c + 70)); n.s += (Math.max(s, n.l.length > 150 ? .42 : 0) - n.s) * .1; n.x += ((a + b) / 2 - n.x) * .1; n.y += ((c + d) / 2 - n.y) * .1; }
  tx.clearRect(0, 0, B, H); const X = k => B / 2 + (k.x - n.x) * n.s, Y = k => H / 2 + 26 + (k.y - n.y) * n.s; tx.lineCap = "round"; tx.globalCompositeOperation = "lighter";
  for (const [a, b] of n.ka) { const x1 = X(a), y1 = Y(a), x2 = X(b), y2 = Y(b); if (Math.max(x1, x2) < 0 || Math.min(x1, x2) > B || Math.max(y1, y2) < 0 || Math.min(y1, y2) > H) continue; const v = tx.createLinearGradient(x1, y1, x2, y2); v.addColorStop(0, css(a.f, .75)); v.addColorStop(1, css(b.f, .75)); tx.strokeStyle = v; tx.lineWidth = Math.max(1, 2.6 * n.s); tx.beginPath(); tx.moveTo(x1, y1); tx.lineTo(x2, y2); tx.stroke(); }
  tx.globalCompositeOperation = "source-over"; tx.textAlign = "center";
  for (const k of n.l) { const x = X(k), y = Y(k), r = (15 + Math.min(17, Math.sqrt(k.n) * 5)) * n.s; if (x < -r || x > B + r || y < -r || y > H + r) continue; tx.fillStyle = css(k.f, .2); tx.beginPath(); tx.arc(x, y, r * 1.5, 0, 7); tx.fill(); tx.fillStyle = css(k.f); tx.beginPath(); tx.arc(x, y, r, 0, 7); tx.fill(); if (r > 6) { tx.fillStyle = "#170a28"; tx.font = `700 ${r * 1.15}px ${schr()}`; tx.fillText(k.c, x, y + r * .42); } }
}
const netzZoom = (z, x, y) => { const n = netz, s = Math.max(.12, Math.min(4, n.s * z)), wx = n.x + (x - B / 2) / n.s, wy = n.y + (y - H / 2 - 26) / n.s; n.s = s; n.x = wx - (x - B / 2) / s; n.y = wy - (y - H / 2 - 26) / s; n.auto = false; };
function netzAn(e) { flaeche.setPointerCapture(e.pointerId); netz.f.set(e.pointerId, [e.clientX, e.clientY]); if (netz.f.size === 1) netz.weg = 0; netz.d = 0; }
function netzZieh(e) { const n = netz, a = n.f.get(e.pointerId); if (!a) return; const b = [e.clientX, e.clientY]; n.f.set(e.pointerId, b); n.weg += Math.hypot(b[0] - a[0], b[1] - a[1]); if (n.f.size === 1) { if (n.weg > 7) { n.auto = false; n.x -= (b[0] - a[0]) / n.s; n.y -= (b[1] - a[1]) / n.s; } } else { const [p, q] = [...n.f.values()], d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (n.d) netzZoom(d / n.d, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2); n.d = d; n.weg = 99; } }
function netzLos(e) {
  const n = netz; if (!n.f.delete(e.pointerId) || n.f.size || n.weg > 8 || e.type !== "pointerup") return; const x = n.x + (e.clientX - B / 2) / n.s, y = n.y + (e.clientY - H / 2 - 26) / n.s, k = n.l.map(k => [Math.hypot(k.x - x, k.y - y), k]).sort((a, b) => a[0] - b[0])[0]; if (!k || k[0] * n.s > 40) return;
  const v = MIT.get(k[1].c), da = v.filter(w => st.w[w.k]), zu = v.filter(w => !st.w[w.k]).sort((a, b) => a.h - b.h); blatt("blatt", `<h2 lang="zh" style="font-size:80px;color:${css(k[1].f)}">${k[1].c}</h2><p class="unter">${L.von(da.length, v.length)}</p><div class="liste">${da.map(w => wortZeile(w)).join("")}${zu.map(w => `<button class="zu" disabled><b lang="zh">${w.c.map(c => c === k[1].c ? c : "？").join("")}</b><span>${E(sinn(w))}<small>${L.noDa}</small></span></button>`).join("")}</div><button class="haupt" id="zurueck">${L.zu}</button>`); hoerbar(); klick("#zurueck", () => { const alt = netz; netzSeite(); if (alt) Object.assign(netz, { x: alt.x, y: alt.y, s: alt.s, l: alt.l, ka: alt.ka, heiss: alt.heiss, auto: alt.auto }); });
}
flaeche.addEventListener("wheel", e => { if (netz) { e.preventDefault(); netzZoom(Math.exp(-e.deltaY * .0015), e.clientX, e.clientY); } }, { passive: false });

document.documentElement.style.setProperty("--sab", "env(safe-area-inset-bottom)");
ladeSchrift(); mass(); start(); requestAnimationFrame(bild); document.fonts.load("700 40px SHS", "碰电脑"); document.fonts.load("400 17px SHS", "碰");
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});

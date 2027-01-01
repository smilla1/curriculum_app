/* Belohnungen. Schwebende Insel: jede gelöste Wolke (alle Wörter mindestens einmal gelernt) wird eine Scholle mit 3D-Motiv.
   Sind alle 73 gelöst, wählt man ein eigenes Zeichen, und alle Sterne ordnen sich dazu. Wird vor app.js geladen, benutzt dessen Funktionen erst beim Aufruf. */
"use strict";
const geloest = t => t.w.every(w => st.w[w.k]), geloeste = () => THEMEN.filter(geloest);

/* ---------- Insel ---------- */
const inselBild = id => `insel/${INSEL.ver}/${id}.webp`, inselBilder = new Map();
function holeScholle(id) { let b = inselBilder.get(id); if (!b) { b = new Image(); b.onerror = () => inselBilder.delete(id); b.src = inselBild(id); inselBilder.set(id, b); } return b; }
const INS = (() => { // feste Lage aller Plätze, von hinten nach vorn
  const e = INSEL.el * Math.PI / 180, si = Math.sin(e), co = Math.cos(e), p = THEMEN.map(t => { const [x, y] = INSEL.platz[t.id]; return { t, x, y: -y * si, tief: y, an: false, neu: 0, hub: 0, wippt: 0 }; }).sort((a, b) => b.tief - a.tief || a.x - b.x);
  p.forEach(q => { q.nah = p.filter(r => r !== q && Math.hypot(r.x - q.x, (r.tief - q.tief)) < INSEL.r * 1.9); });
  const xs = p.map(q => q.x), ys = p.map(q => q.y), l = { x0: Math.min(...xs) - INSEL.r, x1: Math.max(...xs) + INSEL.r, y0: Math.min(...ys) - 2.6, y1: Math.max(...ys) + 2.2 };
  return { p, si, co, ...l, kam: { x: 0, y: 0, s: 20, zx: 0, zy: 0, zs: 20 }, wahl: null, funken: [], lauf: 0 };
})();
function inselStand() { // Schollen, die sich berühren, schweben gemeinsam
  INS.p.forEach(q => { q.an = geloest(q.t); q.da = q.t.w.filter(w => st.w[w.k]).length / q.t.w.length; q.gruppe = null; });
  let n = 0; for (const q of INS.p) if (q.an && q.gruppe === null) { const st0 = [q]; q.gruppe = n; while (st0.length) for (const r of st0.pop().nah) if (r.an && r.gruppe === null) { r.gruppe = n; st0.push(r); } n++; }
}
const inselPasst = () => { const o = 70, u = 190, b = innerWidth, h = innerHeight - o - u, s = Math.min(b / (INS.x1 - INS.x0), h / (INS.y1 - INS.y0)); return { s, x: (INS.x0 + INS.x1) / 2, y: (INS.y0 + INS.y1) / 2 + (u - o) / 2 / s }; };
function inselSeite(neu = [], danach = null) {
  const n = geloeste().length; Himmel.farbe(); Himmel.setze(.5); regnen(0); inselStand();
  const s = seite("insel", `<div class="kopf">${danach ? '<span class="rund"></span>' : `<button class="rund" data-zurueck aria-label="${L.zurueck}">${I.zurueck}</button>`}<span>${L.inselU(n, THEMEN.length)}</span>${danach ? '<span class="rund"></span>' : `<button class="rund" id="liste" aria-label="${L.inselL}">${I.liste}</button>`}</div><div class="fuss"></div>`), f = $(".fuss", s), k = INS.kam;
  INS.wahl = INS.blase = null; INS.funken = []; if (window.LEBEN) LEBEN.wer = null; INS.fest = neu.length; const g = inselPasst(); Object.assign(k, { min: g.s * .8, s: g.s, x: g.x, y: g.y, zs: g.s, zx: g.x, zy: g.y });
  INS.p.forEach(q => { q.neu = 0; q.hub = 0; }); st.insel = geloeste().map(t => t.id); sichere();
  an(s, "#liste", () => themenBlatt(id => inselWahl(INS.p.find(q => q.t.id === id))));
  if (!neu.length) {
    const naechst = INS.p.filter(q => !q.an && q.da).sort((a, b) => b.da - a.da)[0];
    f.innerHTML = `<p>${n === THEMEN.length ? L.inselVoll : n ? L.inselHin : L.inselLeer}</p>${n === THEMEN.length ? `<button class="haupt" id="eigen">${st.eigen ? L.eigenZeig : L.eigenWahl}</button>` : naechst ? `<button class="neben" id="naechst">${L.inselNah(E(tname(naechst.t)), naechst.t.w.filter(w => !st.w[w.k]).length)}</button>` : ""}`;
    an(f, "#eigen", () => st.eigen ? gehe("#sterne") : gehe("#stern")); an(f, "#naechst", () => spiele({ art: "frei", woerter: waehle(MENGE[st.dauer], naechst.t.id) }));
  }
  const nr = ++INS.lauf, takt = () => { if (nr !== INS.lauf || $("#inselc").hidden) return; maleInsel(); requestAnimationFrame(takt); }; requestAnimationFrame(takt);
  if (neu.length) inselFest(neu, danach, f, nr);
}
async function inselFest(neu, danach, f, nr) { // neue Schollen steigen aus den Wolken auf
  const da = () => nr === INS.lauf && !$("#inselc").hidden, k = INS.kam, l = neu.map(t => INS.p.find(q => q.t === t)); l.forEach(q => { q.neu = 1; q.hub = 0; });
  if (window.LEBEN && LEBEN.gl) { l.slice(0, 4).forEach(q => LEBEN.vor(q.t.id)); await warte(250); } else await Promise.all(l.slice(0, 4).map(q => { const b = holeScholle(q.t.id); return b.decode ? b.decode().catch(() => {}) : 0; })); if (!da()) return;
  const fahre = q => { const s = Math.min(innerWidth / (INSEL.r * 5), 90); Object.assign(k, { zs: s, zx: q.x, zy: q.y + 40 / s }); };
  for (const q of l.slice(0, 3)) { // bei mehr als dreien (geladener Lernstand) kommen die übrigen zusammen
    fahre(q); f.innerHTML = ""; await warte(1900); if (!da()) return; q.neu = 0; q.start = performance.now(); q.wippt = 0; [0, 2, 4, 5, 7].forEach((g, i) => setTimeout(() => da() && glocke(g), 900 + i * 330)); setTimeout(() => { if (da()) { for (let i = 0; i < 46; i++) { const w = Math.random() * 6.28, v = 1 + Math.random() * 2.4; INS.funken.push({ x: q.x, y: q.y - .5, vx: Math.cos(w) * v, vy: Math.sin(w) * v * .7 - 1.6, t: 0, d: 1.4 + Math.random() * 1.6 }); } if (navigator.vibrate) try { navigator.vibrate(25); } catch {} } }, 2150);
    f.innerHTML = `<div class="fest"><h2>${L.inselNeu(E(tname(q.t)))}</h2><p lang="zh">${E(q.t.zh)}</p><p>${L.inselNeuU}</p></div>`; await warte(5400); if (!da()) return;
  }
  l.slice(3).forEach(q => { q.neu = 0; q.start = performance.now() + Math.random() * 900; });
  const g = inselPasst(); Object.assign(k, { zs: g.s, zx: g.x, zy: g.y }); const n = geloeste().length;
  f.insertAdjacentHTML("beforeend", `<button class="haupt" id="weiter">${n === THEMEN.length && !st.eigen ? L.eigenWahl : L.weiter}</button>`); $("#weiter", f).onclick = () => n === THEMEN.length && !st.eigen ? gehe("#stern") : danach();
}
function inselWahl(q) {
  const f = $(".insel .fuss"), k = INS.kam; if (!f) return;
  if (!q) { if (INS.wahl) { const { s, x, y } = k; inselSeite(); Object.assign(k, { s, x, y }); still(); } return; } // daneben getippt: zurück zur Übersicht
  const neu = INS.wahl !== q; INS.wahl = q; q.wippt = performance.now(); if (q.an) glocke(Math.floor(Math.random() * 6)); if (window.LEBEN) LEBEN.wer = null;
  if (q.an && window.LEBEN && LEBEN.gl) return inselRede(q, neu, f, k);
  const n = q.t.w.filter(w => st.w[w.k]).length, s = Math.max(k.zs, Math.min(innerWidth / (INSEL.r * 6.5), 80)); Object.assign(k, { zs: s, zx: q.x, zy: q.y + 45 / s });
  f.innerHTML = `<div class="fokus"><div><b>${E(tname(q.t))}</b><small lang="zh">${E(q.t.zh)}</small><small>${q.an ? L.inselDa : L.inselFehlt(q.t.w.length - n)}</small></div><button class="haupt">${L.sHin}</button></div>`; $("button", f).onclick = () => spiele({ art: "frei", woerter: waehle(MENGE[st.dauer], q.t.id) });
}
function inselRede(q, neu, f, k) { // ein Bewohner sagt einen Satz aus der Wolke, abends zuerst einen, der zum Abend passt
  if (neu) { const alle = [...new Set(q.t.w.map(w => w.s).filter(s => SAETZE[s]))], kurz = alle.filter(s => SAETZE[s][0].length < 14), nacht = LEBEN.lage().licht > .5; INS.reden = (kurz.length > 3 ? kurz : alle).map(s => [Math.random() - (nacht && /[晚灯夜睡星]|月亮/.test(SAETZE[s][0]) ? 1 : 0), s]).sort((a, b) => a[0] - b[0]).map(a => a[1]); INS.rede = 0; } else INS.rede = (INS.rede + 1) % INS.reden.length;
  const n = INS.reden[INS.rede], s = SAETZE[n], stumm = s[4] === 0, winke = v => { LEBEN.wer = { id: q.t.id, seit: performance.now() - v, redet: () => !sprecher.paused && !sprecher.ended }; }; LEBEN.tipp(q.t.id); winke(neu ? 0 : 450);
  f.innerHTML = `<div class="blase" role="status"><small>${E(tname(q.t))} <span lang="zh">${E(q.t.zh)}</span></small><p class="z" lang="zh">${E(s[0])}</p><p class="p">${E(s[1])}</p><p>${E(s[st.lang === "de" ? 2 : 3])}</p><div class="paar3">${stumm ? "" : `<button class="ton" aria-label="${L.hoer}">${I.laut}</button>`}<button id="ueben">${L.sHin}</button><button class="w" id="mehr">${L.inselMehr}</button></div></div>`;
  if (!stumm) { $(".ton", f).onclick = () => { winke(450); sprich(n); }; setTimeout(() => INS.wahl === q && INS.reden[INS.rede] === n && f.isConnected && sprich(n), neu ? 450 : 120); } else still();
  $("#ueben", f).onclick = () => spiele({ art: "frei", woerter: waehle(MENGE[st.dauer], q.t.id) }); $("#mehr", f).onclick = () => inselWahl(q);
  const b = $(".blase", f), r = b.getBoundingClientRect(), o = 74, platz = r.top - o - 14, z = Math.max(45, Math.min(innerWidth / 3.6, platz / 3.75, 150)); INS.blase = { b, links: r.left + (r.width - b.offsetWidth) / 2, breit: b.offsetWidth, sx: 0 }; Object.assign(k, { zs: z, zx: q.x, zy: q.y - .9 + (innerHeight / 2 - (o + platz / 2)) / z });
}
const ix = document.querySelector("#inselc").getContext("2d");
function maleInsel() {
  const c = ix.canvas, d = Math.min(2, devicePixelRatio || 1), b = innerWidth, h = innerHeight, k = INS.kam, jetzt = performance.now(), ruhig = Himmel.ruhig.matches, t = jetzt / 1000, dt = Math.min(.05, t - (INS.zeit || t)); INS.zeit = t; if (INS.schwung) INS.schwung(jetzt); if (c.width !== Math.round(b * d) || c.height !== Math.round(h * d)) { c.width = Math.round(b * d); c.height = Math.round(h * d); }
  const f = ruhig ? 1 : 1 - Math.pow(INS.fest ? .15 : .02, dt); k.x += (k.zx - k.x) * f; k.y += (k.zy - k.y) * f; k.s *= Math.pow(k.zs / k.s, f); const s = k.s, X = x => b / 2 + (x - k.x) * s, Y = y => h / 2 + (y - k.y) * s;
  ix.setTransform(d, 0, 0, d, 0, 0); ix.clearRect(0, 0, b, h); ix.imageSmoothingQuality = "high"; const r = INSEL.r * .95, ecke = (q, i) => [X(q.x + r * Math.sin(i * Math.PI / 3)), Y(q.y - r * Math.cos(i * Math.PI / 3) * INS.si)];
  const LE = window.LEBEN && LEBEN.gl ? LEBEN : null, liste = [], plaetze = []; // mit WebGL zeichnet leben.js, hier bleiben nur die Funken
  for (const q of INS.p) if (!q.an || q.neu || jetzt < q.start) { // leerer Platz: zarter Umriss, füllt sich mit gelernten Wörtern
    if (LE) { plaetze.push([X(q.x), Y(q.y), r * 2.065 * s, r * 2.065 * INS.si * s, .05 + .3 * q.da + (INS.wahl === q ? .12 : 0), INS.wahl === q ? .9 : .28]); continue; }
    ix.beginPath(); for (let i = 0; i < 6; i++) ix[i ? "lineTo" : "moveTo"](...ecke(q, i)); ix.closePath(); ix.fillStyle = `rgba(255,255,255,${.05 + .3 * q.da + (INS.wahl === q ? .12 : 0)})`; ix.fill(); ix.strokeStyle = `rgba(255,255,255,${INS.wahl === q ? .9 : .28})`; ix.lineWidth = INS.wahl === q ? 1.6 : 1; ix.stroke(); }
  for (const q of INS.p) { // hinten zuerst
    if (!q.an || q.neu || jetzt < q.start) continue; const bild = LE || holeScholle(q.t.id); if (!LE && (!bild.complete || !bild.naturalWidth)) continue;
    let y = q.y + (ruhig ? 0 : .07 * Math.sin(t * .7 + (q.gruppe || 0) * 1.9)), a = 1; const auf = q.start ? (jetzt - q.start) / 2800 : 2;
    if (auf < 1 && !ruhig) { const e = 1 - Math.pow(1 - auf, 3); y += 4.5 * (1 - e) - Math.sin(auf * Math.PI) * .5; a = Math.min(1, auf * 2.2); }
    const w = (jetzt - q.wippt) / 600; if (q.wippt && w < 1 && !ruhig) y -= Math.sin(w * Math.PI) * .22;
    const px = X(q.x - INSEL.b / 2), py = Y(y - INSEL.mitte * INS.co - INSEL.h / 2); if (px > b || py > h || px + INSEL.b * s < 0 || py + INSEL.h * s < 0) continue; if (LE) { liste.push({ id: q.t.id, x: px, y: py, s: s * INSEL.b / 384, a }); continue; } ix.globalAlpha = a; ix.drawImage(bild, px, py, INSEL.b * s, INSEL.h * s);
  }
  if (LE) { LE.insel(liste, plaetze); const B = INS.blase; if (B && LE.wer && LE.wer.x) { const x = Math.round(Math.max(34, Math.min(B.breit - 34, LE.wer.x - B.links))); if (x !== B.sx) B.b.style.setProperty("--sx", (B.sx = x) + "px"); } }
  ix.globalAlpha = 1; for (let i = INS.funken.length - 1; i >= 0; i--) { const q = INS.funken[i]; q.t += dt; if (q.t > q.d) { INS.funken.splice(i, 1); continue; } q.vy += 1.5 * dt; q.x += q.vx * dt; q.y += q.vy * dt; const a = 1 - q.t / q.d; ix.fillStyle = `rgba(255,214,120,${a * .3})`; ix.beginPath(); ix.arc(X(q.x), Y(q.y), 7 * a, 0, 7); ix.fill(); ix.fillStyle = `rgba(255,243,205,${a})`; ix.beginPath(); ix.arc(X(q.x), Y(q.y), 2.2, 0, 7); ix.fill(); }
}
{ // ziehen, spreizen, Rad, antippen
  const c = document.querySelector("#inselc"), f = new Map(), k = INS.kam; let weg = 0, abstand = 0, spur = []; const halt = () => { k.x = k.zx = Math.max(INS.x0, Math.min(INS.x1, k.x)); k.y = k.zy = Math.max(INS.y0, Math.min(INS.y1, k.y)); };
  const zoom = (z, x, y) => { const s = Math.max(k.min, Math.min(170, k.s * z)), wx = k.x + (x - innerWidth / 2) / k.s, wy = k.y + (y - innerHeight / 2) / k.s; k.s = k.zs = s; k.x = wx - (x - innerWidth / 2) / s; k.y = wy - (y - innerHeight / 2) / s; halt(); };
  c.addEventListener("pointerdown", e => { if ($("#weiter")) return; INS.schwung = null; spur = []; try { c.setPointerCapture(e.pointerId); } catch {} f.set(e.pointerId, [e.clientX, e.clientY]); if (f.size === 1) weg = 0; abstand = 0; });
  c.addEventListener("pointermove", e => { const a = f.get(e.pointerId); if (!a) return; const n = [e.clientX, e.clientY]; f.set(e.pointerId, n); weg += Math.hypot(n[0] - a[0], n[1] - a[1]);
    if (f.size === 1) { if (weg > 6) { k.x -= (n[0] - a[0]) / k.s; k.y -= (n[1] - a[1]) / k.s; k.zs = k.s; halt(); spur.push([e.timeStamp, ...n]); if (spur.length > 24) spur.shift(); } } else { spur = []; const [p, q] = [...f.values()], d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (abstand) zoom(d / abstand, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2); abstand = d; weg = 99; } });
  const gleite = los => { // nach dem Loslassen mit gleichem Tempo weiter und weich auslaufen, nach 1,5 Sekunden steht die Insel
    const T = 1500, l = spur.filter(p => los - p[0] < 90), a = l[0], z = l[l.length - 1]; spur = []; if (l.length < 2 || los - z[0] > 70 || Himmel.ruhig.matches || INS.fest) return;
    const d = Math.max(16, z[0] - a[0]) / 1000, v = Math.hypot(z[1] - a[1], z[2] - a[2]) / d, g = Math.min(1, 4000 / v) / d / k.s, ab = Math.max(z[0], performance.now() - 34); if (v < 40) return;
    const achse = (x, v, u, o) => { const w = Math.max(u, Math.min(o, x + v * T / 3600)) - x, n = Math.abs(w) < 1e-4 ? 0 : v * T / 1000 / w; return q => n ? x + w * (1 - Math.pow(1 - q, n)) : x; }; // am Rand kürzer und früher bremsen statt anstoßen
    const X = achse(k.x, (a[1] - z[1]) * g, INS.x0, INS.x1), Y = achse(k.y, (a[2] - z[2]) * g, INS.y0, INS.y1); let x = k.x, y = k.y;
    INS.schwung = t => { if (k.zx !== x || k.zy !== y) { INS.schwung = null; return; } const q = Math.max(0, Math.min(1, (t - ab) / T)); k.x = X(q); k.y = Y(q); halt(); x = k.x; y = k.y; if (q >= 1) INS.schwung = null; };
  };
  const los = e => { if (f.size === 1 && f.has(e.pointerId) && weg > 8 && e.type === "pointerup") gleite(e.timeStamp); spur = []; if (!f.delete(e.pointerId) || e.type !== "pointerup" || weg > 8 || f.size || $(".fest")) return; const x = k.x + (e.clientX - innerWidth / 2) / k.s, y = k.y + (e.clientY - innerHeight / 2) / k.s;
    const nah = q => Math.hypot(q.x - x, (q.y - y) / INS.si); let q = [...INS.p].sort((a, b) => nah(a) - nah(b))[0]; if (nah(q) > INSEL.r) q = null; const oben = [...INS.p].reverse().find(p => p.an && Math.abs(p.x - x) < .8 && y > p.y - 1.5 && y < p.y + .3); if (oben) q = oben; inselWahl(q); }; // Tipp auf das Motiv zählt zu seiner Scholle
  c.addEventListener("pointerup", los); c.addEventListener("pointercancel", los); c.addEventListener("wheel", e => { e.preventDefault(); INS.schwung = null; zoom(Math.exp(-e.deltaY * .0015), e.clientX, e.clientY); }, { passive: false });
}

/* ---------- Eigenes Sternbild ---------- */
let stricheLaden = null; const holeStriche = () => window.STRICHE ? Promise.resolve() : stricheLaden || (stricheLaden = new Promise((ok, nein) => { const s = document.createElement("script"); s.src = "zeichen.js"; s.onload = ok; s.onerror = () => { stricheLaden = null; s.remove(); nein(); }; document.head.append(s); }));
const EIG = { text: "", linien: [], ziel: [], flug: 0, start: 0, gr: 960 }, LOCH = 720;
function eigenBau(text) { // Striche des Zeichens und gleichmäßig verteilte Sterne in Himmelskoordinaten um (0, 0)
  const z = [...text], n = z.length, g = EIG.gr / (n === 1 ? 1 : n === 2 ? 1.9 : 2.85), w = c => { const k = c.charCodeAt(0); return (k > 92 ? k - 1 : k) - 35; }; EIG.text = text; EIG.linien = [];
  z.forEach((c, i) => STRICHE[c].split(" ").forEach(s => { const l = []; for (let j = 0; j < s.length; j += 2) l.push([(w(s[j]) / 85 - .5 + i - (n - 1) / 2) * g, (w(s[j + 1]) / 85 - .5) * g]); EIG.linien.push(l); }));
  const len = EIG.linien.map(l => l.slice(1).reduce((a, p, i) => a + Math.hypot(p[0] - l[i][0], p[1] - l[i][1]), 0)), ges = len.reduce((a, b) => a + b), N = ALLE.length; EIG.ziel = []; let si = 0, vor = 0, zuf = saat(z.reduce((a, c) => a * 31 + c.codePointAt(0) | 0, 7));
  for (let i = 0; i < N; i++) { const m = (i + .5) / N * ges; while (si < len.length - 1 && m > vor + len[si]) vor += len[si++]; let r = m - vor; const l = EIG.linien[si]; let j = 1; for (; j < l.length - 1; j++) { const d = Math.hypot(l[j][0] - l[j - 1][0], l[j][1] - l[j - 1][1]); if (r <= d) break; r -= d; } const a = l[j - 1], b = l[j], d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, q = Math.min(1, r / d), br = g * .02 * (zuf() + zuf() - 1) * 1.5, nx = -(b[1] - a[1]) / d, ny = (b[0] - a[0]) / d; EIG.ziel.push([a[0] + (b[0] - a[0]) * q + nx * br, a[1] + (b[1] - a[1]) * q + ny * br, zuf()]); }
}
const ORT0 = ORT_LAGE => ORT_LAGE.map(o => [o.x, o.y]); let ortAlt = null, ortOffen = 0;
function oeffne(z) { // 0 = Sternbilder wie immer, 1 = Platz in der Mitte
  ortAlt = ortAlt || ORT0(ORT); ortOffen = z; ORT.forEach((o, i) => { const [x, y] = ortAlt[i], r = Math.hypot(x, y), n = Math.sqrt(r * r * 1.12 + LOCH * LOCH), f = 1 + (n / r - 1) * z; o.x = x * f; o.y = y * f; });
}
async function eigenBereit() { if (!st.eigen) { if (ortOffen) oeffne(0); return EIG.text = ""; } try { await holeStriche(); if (EIG.text !== st.eigen) eigenBau(st.eigen); } catch { EIG.text = ""; } if (ortOffen !== 1 && !EIG.flug) oeffne(1); }
function maleEigen(x, X, Y, s, t) { // auf die Himmelskarte
  if (!EIG.text) return; const flug = EIG.flug, p = flug ? Math.max(0, (performance.now() - EIG.start) / 1000) : 99, fertig = Math.max(0, Math.min(1, (p - 7.5) / 2.5));
  if (fertig) { x.beginPath(); for (const l of EIG.linien) l.forEach((q, i) => x[i ? "lineTo" : "moveTo"](X(q[0]), Y(q[1]))); x.strokeStyle = `rgba(255,205,110,${.16 * fertig})`; x.lineWidth = Math.max(3, 46 * s / Math.sqrt([...EIG.text].length)); x.stroke(); x.lineWidth *= .4; x.stroke(); }
  if (flug && p < 6) oeffne(sanft(p, .5, 5));
  x.fillStyle = "#fff3cf"; const gr = Math.max(1, Math.min(3.4, 2.6 * s * 1.6));
  for (let i = 0; i < EIG.ziel.length; i++) { const z = EIG.ziel[i]; let a = z[0], b = z[1], m = 1;
    if (p < 9) { const q = sanft(p, .8 + z[2] * 3.2, 4.2 + z[2] * 3.6), v = EIG.von[i]; if (q <= 0) continue; const w = (1 - q) * 1.7, r = 1 + Math.sin(q * Math.PI) * .25, ex = v[0] + (a - v[0]) * q, ey = v[1] + (b - v[1]) * q; a = (ex * Math.cos(w * q) - ey * Math.sin(w * q)) * r; b = (ex * Math.sin(w * q) + ey * Math.cos(w * q)) * r; m = 1.25; }
    const u = X(a), o = Y(b); if (u < -3 || o < -3 || u > innerWidth + 3 || o > innerHeight + 3) continue; x.globalAlpha = .55 + .45 * Math.sin(t * 1.5 + z[2] * 40 + i); const g = gr * m * (.7 + z[2] * .6); x.fillRect(u - g / 2, o - g / 2, g, g); }
  x.globalAlpha = 1;
}
const VORSCHLAG = ["家", "爱", "梦", "福", "龙", "月", "乐", "和", "勇", "星", "朋友", "加油"];
function eigenSeite() {
  if (geloeste().length < THEMEN.length) return gehe("#insel"); Himmel.farbe("nacht"); Himmel.setze(.1); regnen(0);
  const s = seite("stern eigen", `${kopfZurueck()}<div class="mitte"><h2>${L.eigenH}</h2><p class="unter">${L.eigenU(ALLE.length)}</p><label for="ez">${L.eigenE}</label><input type="text" id="ez" lang="zh" maxlength="12" autocomplete="off" autocapitalize="off" value="${E(st.eigen || "")}"><p id="emeld" role="status"></p><div class="wahlz">${VORSCHLAG.map(z => `<button lang="zh" data-z="${z}">${z}</button>`).join("")}</div></div><button class="haupt" id="eok">${L.eigenOk}</button>`), e = $("#ez", s), m = $("#emeld", s); holeStriche().catch(() => {});
  s.querySelectorAll("[data-z]").forEach(b => b.onclick = () => { e.value = b.dataset.z; m.textContent = ""; });
  $("#eok", s).onclick = async () => { const z = [...e.value.trim()]; try { await holeStriche(); } catch { m.textContent = L.eigenNetz; return; } if (!z.length || z.length > 3) { m.textContent = L.eigenLang; return; } const f = z.filter(c => !STRICHE[c]); if (f.length) { m.textContent = L.eigenFehlt(f.join(" ")); return; } eigenFlug(z.join("")); };
}
function eigenFlug(text) {
  if (ortOffen) oeffne(0); EIG.von = []; for (const w of ALLE) { const o = ORT.find(o => o.t === w.t), q = sterne(w.t)[w.t.w.indexOf(w)]; EIG.von.push([o.x + (q.x / 1024 - .5) * GR, o.y + (q.y / 1024 - .5) * GR]); } // jeder Stern fliegt von seinem Wort los
  st.eigen = text; sichere(); eigenBau(text); EIG.flug = 1; EIG.start = performance.now() + 900; if (Himmel.ruhig.matches) EIG.start -= 12000; history.replaceState(null, "", "#sterne"); sternSeite(); const nr = sternLauf, da = () => nr === sternLauf && !$("#karte").hidden;
  const f = $(".sterne .fuss"); f.innerHTML = ""; for (let i = 0; i < 22; i++) setTimeout(() => da() && glocke([0, 2, 4, 1, 3, 5, 7, 4, 6, 8][i % 10]), 1500 + i * 330);
  setTimeout(() => { EIG.flug = 0; oeffne(1); if (!da()) return; const k = Math.min(innerWidth, innerHeight * .6) / (EIG.gr * 1.12); Object.assign(kam, { zx: 0, zy: 30 / k, zs: k }); [0, 2, 4, 7, 9].forEach((g, i) => setTimeout(() => da() && glocke(g), i * 120)); eigenFuss(); }, Himmel.ruhig.matches ? 300 : 10600);
}
function eigenFuss() { const f = $(".sterne .fuss"); if (!f) return; fokus = null; f.innerHTML = `<div class="fest"><h2>${L.eigenDa}</h2><p>${L.eigenDaU(ALLE.length)}</p></div><div class="paar"><button class="neben" id="eneu">${L.eigenAnders}</button><button class="haupt" id="eteil">${L.eigenTeil}</button></div>`; $("#eneu", f).onclick = () => gehe("#stern"); $("#eteil", f).onclick = teileEigen; }
async function teileEigen() { // Hochformat 1080 × 1920, auch als Hintergrundbild
  const c = document.createElement("canvas"); c.width = 1080; c.height = 1920; const x = c.getContext("2d"), g = x.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, "#050918"); g.addColorStop(.7, "#101c42"); g.addColorStop(1, "#2a3566"); x.fillStyle = g; x.fillRect(0, 0, 1080, 1920); const z = saat(9); for (let i = 0; i < 520; i++) { x.fillStyle = `rgba(210,222,255,${z() * .6})`; const r = 1 + z() * 2; x.fillRect(z() * 1080, z() * 1920, r, r); }
  const s = 900 / EIG.gr; x.translate(540, 860); x.lineCap = x.lineJoin = "round"; x.beginPath(); for (const l of EIG.linien) l.forEach((q, i) => x[i ? "lineTo" : "moveTo"](q[0] * s, q[1] * s)); x.strokeStyle = "rgba(255,205,110,.16)"; x.lineWidth = 46 / Math.sqrt([...EIG.text].length); x.stroke(); x.lineWidth *= .4; x.stroke(); for (const q of EIG.ziel) { x.fillStyle = `rgba(255,243,207,${.55 + q[2] * .45})`; x.beginPath(); x.arc(q[0] * s, q[1] * s, 1.4 + q[2] * 2.2, 0, 7); x.fill(); }
  const blob = await new Promise(ok => c.toBlob(ok, "image/jpeg", .92)), d = new File([blob], "yunkai_sternbild.jpg", { type: "image/jpeg" }); if (navigator.canShare && navigator.canShare({ files: [d] })) try { await navigator.share({ files: [d], text: `${L.eigenText(ALLE.length)} ${HIER}` }); return; } catch (e) { if (e.name === "AbortError") return; }
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = d.name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
}

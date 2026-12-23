{
const $ = id => document.getElementById(id);
const body = document.body;
const speicher = {
  get(k, d) { try { const v = localStorage.getItem("ww-" + k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem("ww-" + k, JSON.stringify(v)); } catch {} }
};

/* ---------- Audio: eine MP3 pro Thema, Clips per Offset (Web Audio) ---------- */
let ctx = null, quelle = null;
const puffer = {};
function kontext() {
  if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
  if (ctx.state === "suspended") ctx.resume();
  return ctx;
}
function lade(zid) {
  if (!puffer[zid]) puffer[zid] = fetch("a/" + zid + ".mp3").then(r => r.arrayBuffer())
    .then(b => new Promise((ok, fehler) => kontext().decodeAudioData(b, ok, fehler)))
    .catch(e => { delete puffer[zid]; throw e; });
  return puffer[zid];
}
function stopp() { if (quelle) { quelle.onended = null; try { quelle.stop(); } catch {} quelle = null; } }
async function clip(ref) {
  const [zid, i] = ref.split(":"), o = (window.AUDIO[zid] || [])[+i];
  if (!o) return;
  const k = kontext(), buf = await lade(zid);
  stopp();
  return new Promise(fertig => {
    const s = k.createBufferSource(); s.buffer = buf; s.connect(k.destination);
    s.onended = () => { if (quelle === s) quelle = null; fertig(); };
    quelle = s; s.start(0, o[0], o[1] + 0.05);
  });
}

let zeile = null, lauf = 0, alleBtn = null;
function markiere(el) { if (zeile) zeile.classList.remove("akt"); zeile = el; if (el) el.classList.add("akt"); }
function alleAus() { if (alleBtn) { alleBtn.classList.remove("on"); alleBtn.querySelector("span").textContent = "alle hören"; alleBtn = null; } }
async function spiele(ref, el) {
  const n = ++lauf; alleAus(); markiere(el);
  try { await clip(ref); } catch {}
  if (n === lauf) markiere(null);
}
async function spieleListe(btn) {
  const n = ++lauf; alleAus();
  alleBtn = btn; btn.classList.add("on"); btn.querySelector("span").textContent = "stopp";
  const gruppe = btn.closest(".gruppe");
  for (const ref of btn.dataset.liste.split(" ")) {
    markiere(gruppe.querySelector(`li[data-a="${ref}"]`));
    try { await clip(ref); } catch { break; }
    if (n !== lauf) return;
    await new Promise(r => setTimeout(r, 600));
    if (n !== lauf) return;
  }
  markiere(null); alleAus();
}
document.addEventListener("click", e => {
  const alle = e.target.closest(".alle");
  if (alle) {
    kontext();
    if (alle === alleBtn) { lauf++; stopp(); alleAus(); markiere(null); return; }
    spieleListe(alle); return;
  }
  const auf = e.target.closest(".vz.auf");
  if (auf) {                                   // Wort links: Einzelzeichen auf-/zuklappen, kein Ton
    const zl = auf.closest("li").querySelector(".zerl");
    zl.hidden = !zl.hidden;
    auf.setAttribute("aria-expanded", String(!zl.hidden));
    auf.closest("li").classList.toggle("offen", !zl.hidden);
    return;
  }
  if (e.target.closest(".zerl")) return;       // Klick in die Erklärzeile spielt nichts
  const w = e.target.closest(".wort");
  if (w) { zeigeKarte(w); return; }
  const t = e.target.closest("[data-a]");
  if (t) { kontext(); spiele(t.dataset.a, t.closest("li")); }
});

/* ---------- Wolke: Wörter dicht um die Mitte legen ----------
   Kandidatenpunkte werden nach Abstand zur Mitte (Ellipse) sortiert; jedes Wort nimmt den ersten freien Platz.
   Große Wörter zuerst. Ohne Zufall, damit jede Wolke bei jedem Öffnen gleich aussieht. */
const GRAD = [0, 21, 26, 33, 44]; // Schriftgrad in px je data-s
function lege(el, breite, luft, flach = 0) {
  const teile = [...el.children].map((e, i) => ({ e, i, w: e.offsetWidth + luft, h: e.offsetHeight + luft }))
    .sort((a, b) => b.w * b.h - a.w * a.h || a.i - b.i);
  if (!teile.length || !breite) return;
  const flaeche = teile.reduce((s, t) => s + t.w * t.h, 0);
  const hoehe = flach || Math.max(breite * .6, flaeche * 1.45 / breite);
  const ax = breite / 2, ay = hoehe / 2, schritt = breite > 500 ? 6 : 4, punkte = [];
  const grenze = flach ? ay : hoehe * 1.5; // mit fester Höhe (flach) fällt weg, was nicht passt
  for (let y = -grenze; y <= grenze; y += schritt) for (let x = -ax; x <= ax; x += schritt) punkte.push([x, y, Math.hypot(x / ax, y / ay)]);
  punkte.sort((a, b) => a[2] - b[2]);
  const frei = (l, o, t, fest) => fest.every(f => l >= f.r || l + t.w <= f.l || o >= f.u || o + t.h <= f.o);
  const fest = [];
  for (const t of teile) for (const [x, y] of punkte) {
    const l = x - t.w / 2, o = y - t.h / 2;
    if (l < -ax || l + t.w > ax || (flach && (o < -ay || o + t.h > ay)) || !frei(l, o, t, fest)) continue;
    fest.push({ l, o, r: l + t.w, u: o + t.h, e: t.e }); break;
  }
  const oben = Math.min(...fest.map(f => f.o)), unten = Math.max(...fest.map(f => f.u));
  for (const f of fest) f.e.style.transform = `translate(${Math.round(f.l + ax + luft / 2)}px,${Math.round(f.o - oben + luft / 2)}px)`;
  if (!flach) { el.style.height = Math.ceil(unten - oben) + "px"; return; }
  for (const t of teile) if (!fest.some(f => f.e === t.e)) t.e.remove();
  el.style.setProperty("--dy", Math.round((el.clientHeight - (unten - oben)) / 2) + "px");
}
const neuEl = (tag, klasse, text) => { const e = document.createElement(tag); if (klasse) e.className = klasse; if (text) e.textContent = text; return e; };
const reihen = v => [...v.querySelectorAll(".vok li[data-s]")];
function baueWolke(v) {
  const el = v.querySelector(".wolke");
  if (!el.children.length) for (const li of reihen(v)) {
    const b = neuEl("button", "wort g" + li.closest(".gruppe").dataset.g);
    b.append(neuEl("span", "wz zh", li.querySelector(".vz").textContent), neuEl("span", "wp", li.querySelector(".vm .py").textContent),
      neuEl("span", "wd", li.querySelector(".vd").textContent.replace(/\s*\([^)]*\)/g, "").split(/[;,]/)[0]));
    b.style.setProperty("--gr", GRAD[+li.dataset.s] * (innerWidth > 700 ? 1.3 : 1) + "px");
    b.li = li; el.append(b);
  }
  lege(el, el.clientWidth, innerWidth > 700 ? 14 : 9);
}
function wolkeNeu() { const v = document.querySelector(".zk:not([hidden])"); if (v && sicht === "wolke") baueWolke(v); }
let breiteAlt = innerWidth;
addEventListener("resize", () => {
  if (innerWidth === breiteAlt) return;
  breiteAlt = innerWidth;
  document.querySelectorAll(".wolke").forEach(w => w.replaceChildren());
  document.querySelectorAll(".mini").forEach(w => w.replaceChildren());
  karteZu(); wolkeNeu(); miniWolken(); zeichneStand();
});
if (document.fonts) document.fonts.ready.then(() => wolkeNeu());

/* Übersichten: kleine Wolke je Bereich oder Thema aus den größten Wörtern */
function miniWolken() {
  document.querySelectorAll(".view:not([hidden]) .tk").forEach(k => {
    const m = k.querySelector(".mini"); if (m.children.length) return;
    const id = k.hash.slice(1), v = $("v-" + id); // Bereich: je Wolke eine Farbe, Wolke: je Untergruppe
    const teile = v.classList.contains("bk") ? THEMEN.filter(x => x.b === id).slice(0, 5).map(x => x.v) : [...v.querySelectorAll(".gruppe")];
    const pro = teile.map(g => [...g.querySelectorAll(".vok li")].sort((a, b) => b.dataset.s - a.dataset.s).slice(0, 3));
    for (let i = 0; i < 3; i++) pro.forEach((g, n) => {
      if (!g[i]) return;
      const s = neuEl("span", "zh g" + (n + 1), g[i].querySelector(".vz").textContent);
      s.style.fontSize = [25, 17, 13][i] + "px"; m.append(s);
    });
    lege(m, m.clientWidth, 5, m.clientHeight);
  });
}

/* Karte zum angetippten Wort */
let karteWort = null;
function karteZu() { $("karte").hidden = true; body.classList.remove("mit-karte"); if (karteWort) karteWort.classList.remove("an"); karteWort = null; }
function zeigeKarte(w, ton = true) {
  if (karteWort) karteWort.classList.remove("an");
  karteWort = w; w.classList.add("an");
  const li = w.li, hz = li.querySelector(".vz").textContent, inhalt = $("karte-in");
  const knopf = (el, ref) => { el.dataset.a = ref; return el; };
  const kopf = knopf(neuEl("button", "kk"), li.dataset.a), text = neuEl("span", "kt"), py = neuEl("span", "kp1");
  py.innerHTML = li.querySelector(".vm .py").innerHTML;
  text.append(py, neuEl("span", "kd1", li.querySelector(".vd").textContent));
  kopf.append(neuEl("span", "kz zh", hz), text);
  inhalt.replaceChildren(kopf);
  const meta = neuEl("div", "kmeta1"); meta.append(li.querySelector(".hsk").cloneNode(true), neuEl("span", "", standText(li)));
  inhalt.append(meta);
  const zl = li.querySelector(".zerl");
  if (zl) { const k = zl.cloneNode(true); k.hidden = false; k.querySelectorAll(".py").forEach(p => p.className = "kpz"); inhalt.append(k); }
  const satz = li.dataset.b && document.querySelector(`.bsp li[data-a="${li.dataset.b}"]`);
  if (satz) {
    const b = knopf(neuEl("button", "ks"), satz.dataset.a), p = neuEl("span", "kp1");
    p.innerHTML = satz.querySelector(".py").innerHTML;
    b.append(neuEl("span", "zh", satz.querySelector(".zh").textContent), p, neuEl("span", "kd1", satz.querySelector(".de").textContent));
    inhalt.append(b);
  }
  $("karte").hidden = false; body.classList.add("mit-karte"); inhalt.scrollTop = 0;
  const r = w.getBoundingClientRect(), k = $("karte").getBoundingClientRect(); // Wort nicht von der Karte verdecken lassen
  if (r.bottom > k.top - 8) scrollBy({ top: r.bottom - k.top + 16, behavior: "smooth" });
  else if (r.top < 64) scrollBy({ top: r.top - 72, behavior: "smooth" });
  if (ton) { kontext(); spiele(li.dataset.a, null); }
}
$("karte-zu").addEventListener("click", karteZu);
addEventListener("keydown", e => { if (e.key === "Escape") karteZu(); });

/* Lernstand in Wolke und Übersicht: Stufe 3 und höher gilt als „sitzt“ */
const schluessel = li => li.querySelector(".vz").textContent.trim() + "|" + li.querySelector(".vm .py").textContent.trim();
const standKey = key => { const s = vok[key]; return !s ? 0 : s[0] >= 3 ? 2 : 1; };
const stand = li => standKey(schluessel(li));
const standText = li => ["noch nicht geübt", "in Arbeit", "sitzt"][stand(li)];
function zeichneStand() {
  document.querySelectorAll(".wort").forEach(w => { const s = stand(w.li); w.classList.toggle("s1", s === 1); w.classList.toggle("s2", s === 2); });
  document.querySelectorAll(".tk").forEach(k => {
    const x = AUSWAHL[k.hash.slice(1)], st = x.w.map(w => standKey(w.key)), sitzt = st.filter(s => s === 2).length, ab = st.filter(s => s === 1).length;
    const f = x.w.filter(faellig).length;
    k.querySelector(".tkb i").style.width = sitzt / x.w.length * 100 + "%";
    k.querySelector("small").textContent = sitzt || ab ? `${sitzt} von ${x.w.length} sitzen` + (f ? ` · ${f} fällig` : "") : x.w.length + " Wörter";
  });
}

/* ---------- Ansichten: #start = Übersicht, #b-xxxx = Bereich, #t-xxxx = Wolke ---------- */
const zk = [...document.querySelectorAll(".zk")], bk = [...document.querySelectorAll(".bk")];
const bereichY = {}; // Scrollstand je Bereich, für den Rückweg aus einer Wolke
let sicht = speicher.get("sicht", "wolke");
function setzeSicht(s) {
  sicht = s; speicher.set("sicht", s);
  body.classList.toggle("in-liste", s === "liste");
  document.querySelectorAll("[data-sicht]").forEach(b => b.setAttribute("aria-pressed", b.dataset.sicht === s));
  karteZu(); schalterStand();
}
document.addEventListener("click", e => {
  const s = e.target.closest("[data-sicht]");
  if (s) { setzeSicht(s.dataset.sicht); wolkeNeu(); zeichneStand(); return; }
  const c = e.target.closest(".chip");
  if (c) hebeHervor(c.closest(".zk"), c.getAttribute("aria-pressed") === "true" ? 0 : +c.dataset.chip);
  else if (e.target.classList.contains("wolke")) karteZu();
});
function hebeHervor(v, n) { // n = Gruppe, 0 = alle
  v.querySelectorAll(".chip").forEach(c => c.setAttribute("aria-pressed", String(+c.dataset.chip === n)));
  v.dataset.nur = n || "";
  v.querySelectorAll(".gruppe").forEach(g => g.hidden = !!n && +g.dataset.g !== n);
}
function fuelle(id, el) {
  const a = $(id); a.replaceChildren();
  if (!el) { a.removeAttribute("href"); return; }
  a.href = "#" + el.id.slice(2); a.setAttribute("aria-label", el.dataset.de);
  a.append(neuEl("span", "zh", el.dataset.z));
}
function zeige() {
  const h = trainerAnsicht(location.hash.slice(1));
  const v = (h && document.getElementById("v-" + h)) || $("v-start");
  const tr = TRAINER.includes(h);
  body.classList.toggle("trainer", tr); $("vt-x").hidden = !tr;
  document.querySelectorAll(".view").forEach(x => x.hidden = x !== v);
  const i = zk.indexOf(v), an = i >= 0, inBereich = bk.includes(v);
  body.classList.toggle("auf-start", v === $("v-start")); body.classList.toggle("auf-bereich", inBereich);
  $("leiste").hidden = !an; $("bartitel").hidden = an;
  $("bartitel").textContent = v.dataset.titel;
  lauf++; stopp(); alleAus(); markiere(null); karteZu();
  if (an) {
    fuelle("l-vor", zk[i - 1]); fuelle("l-akt", v); fuelle("l-nach", zk[i + 1]);
    wolkeNeu();
    lade(v.id.slice(2)).catch(() => {});
    const u = vtZurueck === h && v.querySelector(".ueben"); vtZurueck = null;
    if (u) u.scrollIntoView({ block: "center", behavior: "instant" }); else scrollTo({ top: 0, behavior: "instant" });
    if (sucheWort) { const li = sucheWort, w = [...v.querySelectorAll(".wort")].find(x => x.li === li); sucheWort = null; if (w) zeigeKarte(w, false); }
  } else if (tr) scrollTo({ top: 0, behavior: "instant" });
  else if (inBereich) { miniWolken(); vtZurueck = null; scrollTo({ top: bereichY[h] || 0, behavior: "instant" }); }
  else { const y = speicher.get("starty", 0); miniWolken(); scrollTo({ top: y, behavior: "instant" }); }
  zeichneVok();
}
addEventListener("scroll", () => {
  if (body.classList.contains("auf-bereich")) bereichY[location.hash.slice(1)] = scrollY;
   if (body.classList.contains("auf-start")) speicher.set("starty", scrollY); }, { passive: true });
addEventListener("hashchange", zeige);

/* ---------- Suche über alle Wörter ---------- */
let sucheWort = null;
const norm = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/\s+/g, "");
$("suche").addEventListener("input", e => {
  const q = norm(e.target.value), liste = $("treffer");
  const treffer = q ? THEMEN.flatMap(x => x.w.filter(w => [w.zh, w.py, w.de].some(t => norm(t).includes(q))).map(w => ({ x, w }))) : [];
  // Wortanfang vor Fundstelle in der Mitte
  treffer.sort((a, b) => [a, b].map(t => +![t.w.zh, t.w.py, t.w.de].some(s => norm(s).startsWith(q))).reduce((m, n) => m - n));
  liste.replaceChildren(...treffer.slice(0, 40).map(({ x, w }) => {
    const li = neuEl("li"), a = neuEl("a", "tr"); a.href = "#" + x.id;
    a.append(neuEl("span", "zh", w.zh), neuEl("span", "trp", w.py), neuEl("span", "trd", w.de), neuEl("small", "", x.v.dataset.bn + " · " + x.de));
    a.addEventListener("click", () => { setzeSicht("wolke"); sucheWort = w.li; });
    li.append(a); return li;
  }));
  $("kacheln").hidden = !!q; $("keintreffer").hidden = !q || treffer.length > 0;
  if (!q) miniWolken();
});

/* ---------- Schalter: Wolke und Liste merken sich Pinyin und Deutsch getrennt ---------- */
const klassen = { py: ["py-aus", false], de: ["de-aus", false], ton: ["ton-an", true] };
const schalterName = k => k !== "ton" && sicht === "wolke" ? k + "-w" : k;
function schalterStand() {
  document.querySelectorAll("[data-sw]").forEach(b => {
    const k = b.dataset.sw, [kl, positiv] = klassen[k], an = speicher.get(schalterName(k), !(k === "de" && sicht === "wolke"));
    b.setAttribute("aria-pressed", an); body.classList.toggle(kl, positiv ? an : !an);
  });
}
document.querySelectorAll("[data-sw]").forEach(b => b.addEventListener("click", () => {
  speicher.set(schalterName(b.dataset.sw), b.getAttribute("aria-pressed") !== "true");
  schalterStand(); wolkeNeu();
}));

/* ---------- Vokabeltrainer (wie in der Zeichen-App) ----------
   Lernstand in ww-vok: { "汉字|pinyin": [Stufe, fällig am] }. Stufe 0 = zuletzt nicht gewusst. */
const TRAINER = ["trainer", "frage", "fertig"];
const ABSTAND = [1, 1, 3, 7, 16, 35]; // Tage bis zur nächsten Abfrage je Stufe
const IC_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';
const IC_PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>';
const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const tagKey = t => t.getFullYear() + "-" + String(t.getMonth() + 1).padStart(2, "0") + "-" + String(t.getDate()).padStart(2, "0");
const tagIn = n => { const t = new Date(); t.setHours(12, 0, 0, 0); t.setDate(t.getDate() + n); return tagKey(t); };
const vok = speicher.get("vok", {});
const THEMEN = zk.map(v => ({ id: v.id.slice(2), b: v.dataset.b, z: v.dataset.z, de: v.dataset.de, v, w: [...v.querySelectorAll(".vok li[data-d]")].map(li => {
  const zh = li.querySelector(".vz").textContent.trim(), py = li.querySelector(".vm .py").textContent.trim();
  return { zh, py, de: li.querySelector(".vd").firstChild.textContent, key: zh + "|" + py, li, ton: { zh: li.dataset.a, de: li.dataset.d } };
}) }));
const ALLE = [...new Map(THEMEN.flatMap(x => x.w).map(w => [w.key, w])).values()]; // jedes Wort einmal
const BEREICHE = bk.map(v => { const id = v.id.slice(2); return { id, z: v.dataset.z, de: v.dataset.de, v, w: THEMEN.filter(x => x.b === id).flatMap(x => x.w) }; });
const AUSWAHL = Object.fromEntries([...THEMEN, ...BEREICHE, { id: "alle", v: $("v-start"), w: ALLE }].map(x => [x.id, x])); // alles, was sich üben lässt
const faellig = w => !!vok[w.key] && vok[w.key][1] <= tagKey(new Date());
let vtHer = "start", vtZurueck = null, vtLauf = 0, vtHalt = false, urteil = null, runde = null;
let tipp = false; // Tipp auf den Bildschirm: Lösung sofort zeigen, ohne Audio und Mikrofon abzuwarten

// wird von zeige() bei jedem Ansichtswechsel gerufen
function trainerAnsicht(h) {
  if ((h === "frage" || h === "fertig") && !runde) h = "trainer";
  if (h !== "frage") { vtLauf++; vtStumm(); mikAus(); wachAus(); if (ctx && ctx.state === "suspended") ctx.resume(); }
  if (TRAINER.includes(h)) { $("bartitel").textContent = "Vokabeltrainer"; }
  else vtHer = h && document.getElementById("v-" + h) ? h : "start";
  if (h === "trainer") vtFormular();
  return h;
}
$("vt-x").addEventListener("click", () => { vtZurueck = vtHer; location.hash = vtHer; });
$("vt-zurueck").addEventListener("click", () => { vtZurueck = vtHer; location.hash = vtHer; });
$("vt-neu").addEventListener("click", () => location.replace("#trainer"));

/* Zähler am Button jedes Themas */
function zeichneVok() {
  for (const x of Object.values(AUSWAHL)) {
    const sp = x.v.querySelector(".ueben span"); if (!sp) continue;
    const f = x.w.filter(faellig).length, neu = x.w.filter(w => !vok[w.key]).length;
    sp.textContent = [f && f + " fällig", neu && neu + " neu"].filter(Boolean).join(" · ") || "nichts fällig";
  }
  zeichneStand();
}

/* Auswahlseite */
const vtEinst = Object.assign({ r: "de", a: "pau", anz: "20", pause: "4", max: "8", ruhe: "900", sens: "5" }, speicher.get("vt", {}));
let vtWahl = { zei: null, w: null };
document.addEventListener("click", e => {
  const b = e.target.closest("[data-ueben]");
  if (b) vtWahl = { zei: b.dataset.ueben, w: null };
});
$("vt-zei").innerHTML = `<option value="alle">Alle Themen gemischt · ${ALLE.length} Wörter</option>`
  + BEREICHE.map(b => `<optgroup label="${esc(b.z)} ${esc(b.de)}"><option value="${b.id}">Ganzer Bereich ${esc(b.de)} · ${b.w.length} Wörter</option>`
    + THEMEN.filter(x => x.b === b.id).map(x => `<option value="${x.id}">${esc(x.z)} ${esc(x.de)} · ${x.w.length} Wörter</option>`).join("") + "</optgroup>").join("");
for (const k of ["r", "a"]) document.querySelectorAll(`#vt-form [name=${k}]`).forEach(i => i.checked = i.value === vtEinst[k]);
for (const k of ["anz", "pause", "max", "ruhe", "sens"]) $("vt-" + k).value = vtEinst[k];
const vtMenge = () => {
  const w = AUSWAHL[$("vt-zei").value].w;
  return { n: w.filter(x => !vok[x.key] || faellig(x)), l: w, f: ALLE.filter(faellig) };
};
function vtFormular() {
  $("vt-zei").value = vtWahl.zei || (AUSWAHL[vtHer] ? vtHer : "alle");
  vtWahl.zei = $("vt-zei").value;
  const m = vtMenge();
  vtWahl.w = vtWahl.w && m[vtWahl.w].length ? vtWahl.w : m.n.length ? "n" : "l";
  vtZahlen();
}
function vtZahlen() {
  const m = vtMenge(), zahl = n => n === 1 ? "1 Wort" : n + " Wörter";
  if (!m[vtWahl.w].length) vtWahl.w = m.n.length ? "n" : "l";
  $("vt-zn").textContent = m.n.length ? zahl(m.n.length) + " aus dieser Auswahl" : "gerade keine in dieser Auswahl";
  $("vt-zl").textContent = zahl(m.l.length) + ", auch noch nicht fällige";
  $("vt-zf").textContent = m.f.length ? zahl(m.f.length) + " aus allen Themen" : "gerade keine";
  for (const k of ["n", "l", "f"]) { const i = $("vt-w-" + k); i.disabled = !m[k].length; i.checked = k === vtWahl.w; }
  $("vt-pause-t").textContent = vtEinst.pause + " Sekunden";
  $("vt-start").textContent = "Start · " + zahl(Math.min(m[vtWahl.w].length, +vtEinst.anz));
}
$("vt-form").addEventListener("change", e => {
  if (e.target.id === "vt-laden") return;
  const f = new FormData($("vt-form"));
  vtEinst.r = f.get("r"); vtEinst.a = f.get("a");
  for (const k of ["anz", "pause", "max", "ruhe", "sens"]) vtEinst[k] = $("vt-" + k).value;
  speicher.set("vt", vtEinst);
  vtWahl = { zei: $("vt-zei").value, w: e.target.id === "vt-zei" ? null : f.get("w") };
  if (!vtWahl.w) { const m = vtMenge(); vtWahl.w = m.n.length ? "n" : "l"; }
  vtZahlen();
});
const mische = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
$("vt-form").addEventListener("submit", e => {
  e.preventDefault();
  tonAn(); // muss im Tipp laufen (iOS)
  // bei begrenzter Runde zuerst Fälliges, dann der Rest, jeweils zufällig ausgewählt
  const w = mische([...vtMenge()[vtWahl.w]]).sort((a, b) => faellig(b) - faellig(a)).slice(0, +vtEinst.anz);
  runde = { ...vtEinst, q: mische(w), n: w.length, ok: 0, fehl: new Set() };
  location.hash = "frage";
  ablauf();
});

/* Ton: Clips aus den Sprite-MP3s (a/t-xxxx.mp3 Mandarin, a/t-xxxx-de.mp3 Deutsch) */
let vq = null;
const sitzung = t => { try { if (navigator.audioSession) navigator.audioSession.type = t; } catch {} };
const nap = ms => new Promise(r => setTimeout(r, ms));
let summen = false;
function tonAn() {
  sitzung("playback"); // auch bei Stummschalter hörbar
  const k = kontext();
  if (!summen) { // unhörbarer Dauerton hält Lautsprecher und Bluetooth wach
    const o = k.createOscillator(), g = k.createGain();
    o.frequency.value = 30; g.gain.value = .0002; o.connect(g).connect(k.destination); o.start(); summen = true;
  }
  k.resume();
}
function vtStumm() { if (vq) { try { vq.stop(); } catch {} vq = null; } }
const clipInfo = ref => { const [zid, i] = ref.split(":"); return [zid, (window.AUDIO[zid] || [])[+i]]; };
function vorladen(w) { for (const r of [w.ton.zh, w.ton.de]) lade(clipInfo(r)[0]).catch(() => {}); }
async function sprich(w, spr, id) {
  if (id !== vtLauf || urteil || tipp) return;
  const [zid, o] = clipInfo(w.ton[spr]);
  let buf;
  try { if (!o) throw 0; buf = await lade(zid); $("vt-meld").textContent = ""; }
  catch { $("vt-meld").textContent = "Ton nicht geladen. Bist du offline?"; await warte(1500, id); return; }
  if (!vtHalt && ctx.state !== "running") await Promise.race([ctx.resume().catch(() => {}), nap(800)]);
  if (id !== vtLauf || urteil || tipp) return;
  const q = ctx.createBufferSource(); let aus = false;
  q.buffer = buf; q.connect(ctx.destination); q.onended = () => aus = true; vq = q;
  q.start(ctx.currentTime + .05, o[0], o[1] + .05);
  while (id === vtLauf && !urteil && !aus) {
    if (!vtHalt && ctx.state !== "running") ctx.resume().catch(() => {}); // nach Anruf o. Ä.
    await nap(30);
  }
  if (vq === q) vtStumm();
}
// wartet, hält bei Pause an, bricht bei Urteil oder Ausstieg ab
async function warte(ms, id) { for (let t = 0; t < ms;) { if (id !== vtLauf || urteil || tipp) return; await nap(50); if (!vtHalt) t += 50; } }

/* Mikrofon: erkennt nur, ob und wie lange gesprochen wird */
let strom = null, mikQ = null;
function mikAus() {
  if (!strom) return;
  strom.getTracks().forEach(t => t.stop()); mikQ.disconnect(); strom = mikQ = null;
  sitzung("playback");
}
async function hoere(id) { // endet nach der Antwort, nach langer Stille oder bei Abbruch
  sitzung("play-and-record");
  let s;
  try { s = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true } }); }
  catch (e) { sitzung("playback"); throw e; }
  if (id !== vtLauf || urteil || tipp) { s.getTracks().forEach(t => t.stop()); sitzung("playback"); return; }
  strom = s;
  if (ctx.state !== "running" && !vtHalt) await Promise.race([ctx.resume().catch(() => {}), nap(800)]);
  mikQ = ctx.createMediaStreamSource(s);
  const an = ctx.createAnalyser(); an.fftSize = 1024; mikQ.connect(an);
  const buf = new Float32Array(an.fftSize), sens = +runde.sens;
  const pegel = () => { an.getFloatTimeDomainData(buf); let x = 0; for (const v of buf) x += v * v; return Math.sqrt(x / buf.length); };
  let grund = 0, n = 0;
  for (; n < 10; n++) { await nap(25); grund += pegel(); }
  const grenze = Math.max(grund / n * (4 - sens * .25), .012 - sens * .0009);
  vtStatus("Ich höre zu …", "hoer");
  let spricht = false, laut = 0, letzte = 0, t = 0, vorher = performance.now();
  while (id === vtLauf && !urteil && !tipp) {
    await nap(30);
    const jetzt = performance.now(), dt = jetzt - vorher; vorher = jetzt;
    if (vtHalt) { laut = 0; continue; }
    t += dt;
    const p = pegel();
    $("vt-stat").style.setProperty("--pegel", Math.min(1.8, .7 + p / grenze * .4));
    if (p > grenze) { laut += dt; letzte = t; if (laut >= 120) spricht = true; }
    else if (!spricht) laut = Math.max(0, laut - dt / 2);
    if (spricht && (t - letzte > +runde.ruhe || t > +runde.max * 1000 + 15000)) return;
    if (!spricht && t > +runde.max * 1000) return;
  }
}

/* Bildschirm wach halten */
let wach = null;
async function wachAn() { try { wach = await navigator.wakeLock.request("screen"); } catch { wach = null; } }
function wachAus() { if (wach) { wach.release().catch(() => {}); wach = null; } }
document.addEventListener("visibilitychange", () => { if (!document.hidden && location.hash === "#frage" && runde) wachAn(); });

/* Runde */
function vtStatus(t, k = "") { $("vt-stat").textContent = t; $("vt-stat").className = "vt-stat " + k; }
function vtTasten(u) { $("vt-noch").classList.toggle("an", u === "noch"); $("vt-gew").classList.toggle("an", u === "gew"); }
function vtHaltTaste() { $("vt-halt").innerHTML = vtHalt ? IC_PLAY : IC_PAUSE; $("vt-halt").setAttribute("aria-label", vtHalt ? "Fortsetzen" : "Pause"); }
function vtMerke(w, gewusst) {
  const alt = vok[w.key];
  if (!gewusst) vok[w.key] = [0, tagIn(1)];
  else if (!runde.fehl.has(w.key) && (!alt || faellig(w))) { // nur beim ersten Versuch und wenn fällig aufsteigen
    const st = Math.min(5, (alt ? alt[0] : 0) + 1);
    vok[w.key] = [st, tagIn(ABSTAND[st])];
  }
  speicher.set("vok", vok);
}
async function ablauf() {
  const id = ++vtLauf, S = runde, vonDe = S.r === "de";
  vtHalt = false; vtHaltTaste(); $("vt-meld").textContent = ""; wachAn();
  while (S.q.length) {
    const w = S.q[0], an = S.q[1]; urteil = null; tipp = false; S.frage = true;
    vorladen(w); if (an) vorladen(an);
    $("vt-zahl").textContent = S.ok + " von " + S.n; $("vt-fort").style.width = S.ok / S.n * 100 + "%";
    $("vt-f").className = S.r === "zh" ? "zh" : ""; $("vt-f").textContent = vonDe ? w.de : S.r === "zh" ? w.zh : "Was hörst du?";
    $("vt-l").innerHTML = ""; vtTasten(null); vtStatus("Frage");
    await sprich(w, vonDe ? "de" : "zh", id);
    if (!vonDe) { await warte(700, id); await sprich(w, "zh", id); } // Mandarin in der Frage zweimal
    if (id === vtLauf && !urteil) {
      let mik = S.a === "mic";
      if (mik) {
        vtStatus("Mikrofon …");
        try { await hoere(id); mikAus(); await nap(250); }
        catch { mik = false; if (id === vtLauf) $("vt-meld").textContent = "Mikrofon nicht verfügbar, ich warte stattdessen " + S.pause + " s."; }
      }
      if (!mik) { vtStatus("Deine Antwort"); await warte(+S.pause * 1000, id); }
    }
    mikAus(); vtStumm();
    if (id !== vtLauf) return;
    tipp = false; S.frage = false;
    // Lösung: weiter geht es erst, wenn „Nochmal“ oder „Gewusst“ getippt wurde
    const frueh = urteil; urteil = null;
    vtTasten(frueh);
    $("vt-f").className = ""; $("vt-f").textContent = vonDe ? w.de : "";
    $("vt-l").innerHTML = `<b class="zh">${esc(w.zh)}</b><i>${esc(w.py)}</i>` + (vonDe ? "" : `<span>${esc(w.de)}</span>`);
    vtStatus("Lösung", "lsg");
    await sprich(w, vonDe ? "zh" : "de", id);
    if (frueh) await warte(1800, id); // schon vor der Lösung entschieden: Zeit zum Ansehen und Ändern
    else {
      await warte(500, id); await sprich(w, "zh", id);
      if (id === vtLauf && !urteil) vtStatus("Gewusst?", "lsg");
      while (id === vtLauf && !urteil) await nap(50);
    }
    if (id !== vtLauf) return;
    const gewusst = (urteil || frueh) === "gew";
    vtMerke(w, gewusst);
    S.q.shift();
    if (gewusst) S.ok++; else { S.fehl.add(w.key); S.q.push(w); }
  }
  const g = S.n - S.fehl.size, f = S.fehl.size;
  $("vt-satz").textContent = `${g} von ${S.n} ${S.n === 1 ? "Wort" : "Wörtern"} auf Anhieb gewusst`;
  $("vt-ebalken").style.width = g / S.n * 100 + "%";
  $("vt-wann").textContent = f ? (f === 1 ? "1 Wort kommt" : f + " Wörter kommen") + " morgen wieder." : "Die Wörter kommen in wachsenden Abständen wieder.";
  $("vt-zurueck").textContent = zk.includes($("v-" + vtHer)) ? "Zurück zur Wolke" : "Zurück";
  location.replace("#fertig");
}
$("vt-bild").addEventListener("click", () => {
  if (!runde || !runde.frage || urteil || tipp) return;
  tipp = true; vtStumm();
  if (vtHalt) { vtHalt = false; vtHaltTaste(); }
  ctx.resume();
});
$("vt-halt").addEventListener("click", () => { vtHalt = !vtHalt; vtHaltTaste(); vtHalt ? ctx.suspend() : ctx.resume(); });
for (const [id, u] of [["vt-noch", "noch"], ["vt-gew", "gew"]]) $(id).addEventListener("click", () => {
  urteil = u; vtTasten(u);
  if (vtHalt) { vtHalt = false; vtHaltTaste(); }
  ctx.resume();
});

/* Lernstand als Datei sichern und wieder laden */
$("vt-sichern").addEventListener("click", async () => {
  const name = "Wortwolken_Lernstand_" + tagKey(new Date()) + ".json";
  const datei = new File([JSON.stringify({ app: "wolken", version: 1, vok })], name, { type: "application/json" });
  try {
    if (navigator.canShare && navigator.canShare({ files: [datei] }) && matchMedia("(pointer: coarse)").matches) await navigator.share({ files: [datei] });
    else {
      const a = document.createElement("a"); a.href = URL.createObjectURL(datei); a.download = name; a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 60000);
    }
    $("vt-smeld").textContent = "Datei erstellt: " + name;
  } catch (e) { $("vt-smeld").textContent = e.name === "AbortError" ? "Abgebrochen." : "Speichern hat nicht geklappt."; }
});
$("vt-laden").addEventListener("change", async e => {
  const f = e.target.files[0]; if (!f) return;
  try {
    const d = JSON.parse(await f.text()), tag = x => typeof x === "string" && /^\d{4}-\d\d-\d\d$/.test(x);
    if (d.app !== "wolken" || !d.vok) throw 0;
    let n = 0; // zusammenführen: je Wort der weiter in der Zukunft liegende Termin
    for (const [k, v] of Object.entries(d.vok)) if (Array.isArray(v) && Number.isInteger(v[0]) && v[0] >= 0 && v[0] <= 5 && tag(v[1]) && (!vok[k] || v[1] > vok[k][1])) { vok[k] = [v[0], v[1]]; n++; }
    speicher.set("vok", vok); vtZahlen(); zeichneVok();
    $("vt-smeld").textContent = `Geladen: ${n} ${n === 1 ? "Eintrag" : "Einträge"} übernommen.`;
  } catch { $("vt-smeld").textContent = "Das ist keine Sicherungsdatei der Wortwolken-App."; }
  e.target.value = "";
});

setzeSicht(sicht);
zeige();
}

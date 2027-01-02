{
const $ = id => document.getElementById(id);
const body = document.body;
// en.html nutzt dieselbe Datei: Englisch lernen für Chinesen. Felder dort: zh = englisches Wort, py = Lautschrift, de = chinesische Übersetzung
const SPRACHE = document.documentElement.lang, EN = SPRACHE === "zh-CN", L = (de, zh, en = de) => EN ? zh : SPRACHE === "en" ? en : de; // EN: Englisch lernen (en.html)
const APP = L("wolken", "wolken-en"), VOR = L("ww-", "we-"); // Lernstand und Einstellungen getrennt
const zeichenbreite = t => EN ? Math.max(...t.split(" ").map(x => x.length)) * .56 : t.length; // längstes Stück in Hanzi-Breiten
const anzahl = n => n === 1 ? L("1 Wort", "1个单词", "1 word") : n + L(" Wörter", "个单词", " words");
const speicher = {
  get(k, d) { try { const v = localStorage.getItem(VOR + k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem(VOR + k, JSON.stringify(v)); } catch {} }
};

/* ---------- Audio: eine MP3 pro Thema, Clips per Offset ---------- */
/* Die Sprite-MP3s haben feste Rahmen (48 kbit/s, 24 kHz, mono): 144 Byte = 24 ms, deshalb genügt Kopieren ohne Dekodieren. */
const RB = 144, RS = .024, VERZUG = 1105 / 24000; // Rahmenbytes, Rahmendauer, Encoder-Verzug
const roh = {};
function ladeRoh(zid) { // Bytes ab dem ersten Tonrahmen (ohne ID3 und Info-Rahmen)
  if (!roh[zid]) roh[zid] = tonDatei(zid).then(b => {
    const u = new Uint8Array(b); let p = 0;
    if (u[0] === 0x49 && u[1] === 0x44 && u[2] === 0x33) p = 10 + (u[6] << 21 | u[7] << 14 | u[8] << 7 | u[9]);
    const kbit = [0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160][u[p + 2] >> 4];
    if (/Info|Xing/.test(String.fromCharCode(...u.subarray(p, p + 40)))) p += 3 * kbit + (u[p + 2] >> 1 & 1);
    return u.subarray(p);
  }).catch(e => { delete roh[zid]; throw e; });
  return roh[zid];
}
function schnitt(u, [start, dauer]) { // 3 Rahmen Vorlauf (Stille im Sprite): spätere Rahmen greifen auf Bytes davor zurück
  const von = Math.max(0, Math.floor((start + VERZUG) / RS) - 3), bis = Math.ceil((start + dauer + VERZUG) / RS) + 1;
  return u.subarray(von * RB, Math.min(bis * RB, u.length - u.length % RB));
}

let ctx = null; // Web Audio nur für das Mikrofon im Trainer
const gesch = { a: new Audio(), v: null, z: null, url: null }; // Geschichte einer Wolke, siehe unten
function kontext() {
  if (!ctx || ctx.state === "closed") ctx = new (window.AudioContext || window.webkitAudioContext)();
  if (ctx.state !== "running") ctx.resume().catch(() => {});
  return ctx;
}
function kontextZu() { if (ctx && ctx.state !== "closed") ctx.close().catch(() => {}); ctx = null; }
/* Wörter und Sätze laufen über ein <audio>-Element, nicht über Web Audio: Web Audio bleibt auf dem iPhone nach einem
   App-Wechsel oft stumm. Aus dem Sprite wird dafür das Stück MP3 des Clips kopiert. Das Element muss im Tipp
   starten; fehlt die Datei noch, spielt es so lange Stille. */
const sp = new Audio(), fertigeRoh = {};
let quelle = null, spUrl = null, spLos = null;
const leer = n => { const u = new Uint8Array(n * RB); for (let i = 0; i < n; i++) u.set([0xff, 0xf3, 0x64, 0xc4], i * RB); return u; }; // leere Rahmen = Stille
function spQuelle(...stuecke) {
  if (spUrl) URL.revokeObjectURL(spUrl);
  sp.src = spUrl = URL.createObjectURL(stuecke[0] instanceof Blob ? stuecke[0] : new Blob(stuecke, { type: "audio/mpeg" }));
  return sp.play();
}
function stopp() { gesch.a.pause(); quelle = null; spLos = null; sp.pause(); }
const vorholen = async zid => { fertigeRoh[zid] = await ladeRoh(zid); };
async function clip(ref) {
  const [zid, i] = ref.split(":"), o = (window.AUDIO[zid] || [])[+i];
  stopp();
  if (!o) return;
  const ich = quelle = {}; // wird ersetzt, sobald etwas anderes spielt
  try {
    if (!fertigeRoh[zid]) { sp.loop = true; spQuelle(leer(40)).catch(() => {}); await vorholen(zid); }
    if (quelle !== ich) return new Promise(() => {});
    sp.loop = false;
    const ende = new Promise(r => spLos = r);
    await spQuelle(leer(4), schnitt(fertigeRoh[zid], o), leer(4));
    await ende;
  } catch (e) { if (quelle !== ich) return new Promise(() => {}); stopp(); throw e; }
}
sp.addEventListener("ended", () => { if (spLos) { quelle = null; spLos(); spLos = null; } });
sp.addEventListener("pause", () => { // von iOS angehalten, z. B. beim App-Wechsel
  if (quelle && spLos && sp.paused && !sp.ended) { lauf++; stopp(); alleAus(); markiere(null); }
});

let zeile = null, lauf = 0, alleBtn = null;
function markiere(el) { if (zeile) zeile.classList.remove("akt"); zeile = el; if (el) el.classList.add("akt"); }
function alleAus() { if (alleBtn) { alleBtn.classList.remove("on"); alleBtn.querySelector("span").textContent = L("alle hören", "播放全部", "play all"); alleBtn = null; } }
async function spiele(ref, el) {
  const n = ++lauf; alleAus(); markiere(el);
  try { await clip(ref); } catch {}
  if (n === lauf) markiere(null);
}
async function spieleListe(btn) {
  const n = ++lauf; alleAus();
  alleBtn = btn; btn.classList.add("on"); btn.querySelector("span").textContent = L("stopp", "停止", "stop");
  const gruppe = btn.closest(".gruppe");
  for (const ref of btn.dataset.liste.split(" ")) {
    const li = gruppe.querySelector(`li[data-a="${ref}"]`);
    if (li.classList.contains("raus")) continue; // HSK-Filter
    markiere(li);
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
  const g = e.target.closest("[data-gesch]");
  if (g) { geschichteTaste(g.closest(".gesch")); return; }
  const auf1 = e.target.closest("[data-gauf]");
  if (auf1) { // Pfeil neben „Geschichte anhören“: zurück zu den Reitern
    gesch.folgt = false; // beim Weiterspielen nicht gleich wieder zum Satz springen
    const s = auf1.closest(".zk").querySelector(".sicht");
    scrollTo({ top: scrollY + s.getBoundingClientRect().top - document.querySelector(".bar").offsetHeight - 10, behavior: "smooth" }); return;
  }
  const w = e.target.closest(".wort, .gw");
  if (w && !w.li) w.li = reihen(w.closest(".zk")).find(li => li.querySelector(".vz").textContent === (w.dataset.w || w.textContent));
  if (w) { zeigeKarte(w); return; }
  const t = e.target.closest("[data-a]");
  if (t) spiele(t.dataset.a, t.closest("li"));
});

/* ---------- Wolke: Wörter dicht um die Mitte legen ----------
   Kandidatenpunkte werden nach Abstand zur Mitte (Ellipse) sortiert; jedes Wort nimmt den ersten freien Platz.
   Große Wörter zuerst. Ohne Zufall, damit jede Wolke bei jedem Öffnen gleich aussieht. */
const GRAD = L([0, 21, 26, 33, 44], [0, 17, 20, 24, 29]); // Schriftgrad in px je data-s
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
    const b = neuEl("button", "wort g" + li.closest(".gruppe").dataset.g + (li.classList.contains("raus") ? " raus" : ""));
    b.append(neuEl("span", "wz zh", li.querySelector(".vz").textContent), neuEl("span", "wp", li.querySelector(".vm .py").textContent),
      neuEl("span", "wd", li.querySelector(".vd").textContent.replace(/\s*\([^)]*\)|（[^）]*）/g, "").split(/[;,；]/)[0]));
    b.style.setProperty("--gr", GRAD[+li.dataset.s] * (innerWidth > 700 ? 1.3 : 1) + "px");
    b.li = li; el.append(b);
  }
  lege(el, el.clientWidth, innerWidth > 700 ? 14 : 9);
}
function wolkeNeu() {
  const v = document.querySelector(".zk:not([hidden])"); if (!v) return;
  if (sicht === "wolke") baueWolke(v);
  if (sicht === "mosaik" && !v.querySelector(".mosaik").children.length) baueMosaik(v.querySelector(".mosaik"), gefiltert(AUSWAHL[v.id.slice(2)]));
  if (sicht === "geschichte") {
    const g = v.querySelector(".gesch"), o = window.AUDIO[g.dataset.g].at(-1), s = Math.round(o[0] + o[1]);
    g.querySelector(".hoer span").textContent = Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
    geschichteLade(g).catch(() => {});
  }
}

/* ---------- Geschichte: läuft als ganze MP3 über <audio>, damit sie auf dem iPhone bei gesperrtem Bildschirm weiterspielt ---------- */
async function geschichteLade(el) { // beim Öffnen der Ansicht, damit play() später direkt auf das Antippen folgt
  const z = el.dataset.g; if (gesch.z === z) return;
  const url = URL.createObjectURL(new Blob([await tonDatei(z)], { type: "audio/mpeg" }));
  if (gesch.z === z) { URL.revokeObjectURL(url); return; }
  gesch.a.pause(); if (gesch.url) URL.revokeObjectURL(gesch.url);
  if (gesch.v) gesch.v.querySelector("[data-gesch] b").textContent = L("Geschichte anhören", "听故事", "Listen to the story"); // vorige Geschichte beginnt wieder vorn
  Object.assign(gesch, { z, url, v: el }); gesch.a.src = url;
}
async function geschichteTaste(el) {
  if (gesch.z === el.dataset.g && !gesch.a.paused) { gesch.a.pause(); return; }
  const n = ++lauf; stopp(); alleAus(); markiere(null); gesch.folgt = true; el.querySelector(".gm").textContent = "";
  try { await geschichteLade(el); if (n === lauf) await gesch.a.play(); }
  catch (e) { if (n === lauf && e.name !== "AbortError") el.querySelector(".gm").textContent = L("Ton nicht geladen. Bist du offline?", "发音加载失败，是否没有网络？", "Audio did not load. Are you offline?"); }
}
function geschichteStand() {
  const an = !gesch.a.paused, b = gesch.v.querySelector("[data-gesch]");
  b.classList.toggle("on", an); b.querySelector("svg").outerHTML = an ? IC_PAUSE : IC_PLAY;
  b.querySelector("b").textContent = an ? L("Pause", "暂停", "Pause") : gesch.a.currentTime && !gesch.a.ended ? L("Weiter anhören", "继续听", "Continue") : L("Geschichte anhören", "听故事", "Listen to the story");
  if (!an) { if (gesch.v.contains(zeile)) markiere(null); return; }
  const i = window.AUDIO[gesch.z].findLastIndex(o => o[0] <= gesch.a.currentTime + .05), li = gesch.v.querySelectorAll("li")[Math.max(0, i)];
  if (li === zeile) return;
  const vor = zeile && zeile.getBoundingClientRect(), folgt = !vor || gesch.folgt && vor.bottom > 0 && vor.top < innerHeight; // wer weggescrollt hat, bleibt dort
  markiere(li);
  const r = li.getBoundingClientRect();
  if (folgt && (r.top < 120 || r.bottom > innerHeight - 80)) scrollBy({ top: r.top - innerHeight * .3, behavior: "smooth" });
}
function geschichteMedien(k) {
  if (!gesch.z) return;
  if (k === "play") return gesch.a.play().catch(() => {});
  if (k === "pause") return gesch.a.pause();
  const o = window.AUDIO[gesch.z], i = o.findLastIndex(x => x[0] <= gesch.a.currentTime + .05) + (k === "nexttrack" ? 1 : -1);
  if (i < o.length) gesch.a.currentTime = o[Math.max(0, i)][0];
}
for (const x of ["play", "pause", "timeupdate", "ended"]) gesch.a.addEventListener(x, () => {
  if (x === "play" && "mediaSession" in navigator && window.MediaMetadata) navigator.mediaSession.metadata = new MediaMetadata({ title: gesch.v.querySelector("h3 .zh").textContent, artist: gesch.v.querySelector(".gt").textContent });
  geschichteStand();
});

/* ---------- Mosaik: Bilder in Dreierreihen; Tippen deckt auf, nochmal tippen deckt wieder zu ---------- */
const HELL = new Set(window.HELL); // dunkle Motive bekommen eine helle Karte
function baueMosaik(el, woerter) {
  if (!woerter.length) { el.replaceChildren(neuEl("p", "klein", KEINE)); return; }
  const zahl = neuEl("span"), zu = neuEl("button", "", L("alle zudecken", "全部盖住", "cover all")), kopf = neuEl("div", "mo-kopf"), feld = neuEl("div", "mo-feld");
  const offen = () => feld.querySelectorAll(".auf").length;
  const zaehle = () => { zahl.textContent = L(`${offen()} von ${woerter.length} aufgedeckt`, `已翻开 ${offen()}/${woerter.length}`, `${offen()} of ${woerter.length} revealed`); zu.hidden = !offen(); };
  const decke = (k, auf) => { k.classList.toggle("auf", auf); k.setAttribute("aria-pressed", auf); };
  zu.type = "button"; zu.addEventListener("click", () => { feld.querySelectorAll(".auf").forEach(k => decke(k, false)); lauf++; stopp(); zaehle(); });
  for (const w of woerter) {
    const k = neuEl("button", "mk g" + w.li.closest(".gruppe").dataset.g + (HELL.has(w.bild) ? " hell" : "")), img = neuEl("img");
    k.type = "button"; k.setAttribute("aria-pressed", "false"); k.setAttribute("aria-label", w.de);
    img.alt = ""; img.loading = "lazy"; img.decoding = "async"; img.src = bildAdresse(w.bild);
    img.addEventListener("error", () => k.classList.add("ohne"));
    const vorn = neuEl("span", "mv", w.de), hinten = neuEl("span", "mh"), zh = neuEl("span", "mz zh", w.zh);
    vorn.lang = L("de", "zh-CN", "en");
    zh.style.setProperty("--n", L(Math.min(5, Math.max(2, w.zh.length)), Math.max(3.2, zeichenbreite(w.zh))));
    const de = neuEl("span", "md", w.de); de.lang = L("de", "zh-CN", "en");
    const py = neuEl("span", "mp"); py.innerHTML = w.li.querySelector(".vm .py").innerHTML; // mit Tonfarben
    hinten.append(zh, py, de);
    k.append(img, vorn, hinten);
    k.addEventListener("click", () => {
      const auf = !k.classList.contains("auf"); decke(k, auf); zaehle();
      if (auf) spiele(w.ton.zh, null); else { lauf++; stopp(); }
    });
    feld.append(k);
  }
  kopf.append(zahl, zu); el.replaceChildren(kopf, feld); zaehle();
}
let mosaikWahl = null; // Auswahl aus dem Trainer
function mosaikAnsicht() {
  $("mo-name").innerHTML = mosaikWahl.z ? `<span class="zh">${esc(mosaikWahl.z)}</span>` + (mosaikWahl.gr ? " " + esc(mosaikWahl.gr) : "") : L("Alle Bereiche", "所有主题", "All topics");
  if (mosaikWahl.neu) { baueMosaik($("mo-feld"), mosaikWahl.w); mosaikWahl.neu = false; }
}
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
  document.querySelectorAll(".view:not([hidden]) .tk:not(.ik)").forEach(k => {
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
  if (ton) spiele(li.dataset.a, null);
}
$("karte-zu").addEventListener("click", karteZu);
addEventListener("keydown", e => { if (e.key === "Escape") karteZu(); });

/* Umschalter Deutsch / English: die Wahl gilt auch beim nächsten Start (siehe Kopf von index.html) */
if (!EN) $("fassung").addEventListener("click", e => { const a = e.target.closest("a"); if (a) speicher.set("sprache", a.lang); });

/* Lernstand: eine Farbregel für Diagramm, Wolke, Wortkarte und Kacheln */
const schluessel = li => li.querySelector(".vz").textContent.trim() + "|" + li.querySelector(".vm .py").textContent.trim() + (li.dataset.k ? "|" + li.dataset.k : ""); // data-k: gleiches englisches Wort, andere Bedeutung
const stand = li => ampel({ key: schluessel(li) });
const ampel = w => { const s = vok[w.key]; return !s ? "neu" : s[2] ? "halb" : s[0] ? "ja" : "nein"; }; // grün gewusst, gelb unsicher, rot nicht gewusst, grau noch nicht geübt
/* Tortendiagramm auf Startseite und Bereichsseiten */
const AMPEL = [["ja", L("Gewusst", "已掌握", "Known")], ["halb", L("Unsicher", "不确定", "Unsure")], ["nein", L("Nicht gewusst", "不认识", "Not known")], ["neu", L("Noch nicht geübt", "未练习", "Not practiced yet")]];
function torte(teile, n) { // teile = [[Art, Anzahl]]; sehr kleine Stücke mindestens 1,5 % breit, damit man sie sieht (die Zahlen daneben sind genau)
  const da = teile.filter(t => t[1]).map(([k, z]) => [k, Math.max(z / n, .015)]), summe = da.reduce((s, t) => s + t[1], 0);
  if (da.length === 1) return `<circle class="${da[0][0]}" cx="50" cy="50" r="49"/>`;
  const p = a => (50 + 49 * Math.sin(a * 2 * Math.PI)).toFixed(2) + " " + (50 - 49 * Math.cos(a * 2 * Math.PI)).toFixed(2);
  let ab = 0;
  return da.map(([k, t]) => { const bis = ab + t / summe, d = `M50 50L${p(ab)}A49 49 0 ${bis - ab > .5 ? 1 : 0} 1 ${p(bis)}Z`; ab = bis; return `<path class="${k}" d="${d}"/>`; }).join("");
}
function zeichneTorten() {
  document.querySelectorAll(".view:not([hidden]) [data-torte]").forEach(el => {
    const w = gefiltert(AUSWAHL[el.dataset.torte]), zahl = { ja: 0, halb: 0, nein: 0, neu: 0 };
    el.hidden = !w.length; if (!w.length) return;
    for (const x of w) zahl[ampel(x)]++;
    const pz = zahl.ja / w.length * 100, pt = !pz ? "0" : pz < 1 ? "< 1" : String(Math.floor(pz));
    el.innerHTML = `<svg viewBox="0 0 100 100" aria-hidden="true">${torte(AMPEL.map(([k]) => [k, zahl[k]]), w.length)}</svg><div class="to-t">`
      + `<h2>${L(`${pt} % gelernt`, `已掌握 ${pt}%`, `${pt}% learned`)}</h2><ul>${AMPEL.map(([k, t]) => `<li class="${k}"><span>${t}</span><b>${zahl[k]}</b></li>`).join("")}</ul></div>`
      + (zahl.halb || zahl.nein ? `<div class="to-u">${[["u", "halb", L("Unsichere üben", "练习不确定的", "Practice unsure")], ["r", "nein", L("Nicht gewusste üben", "练习不认识的", "Practice not known")]]
        .map(([k, a, t]) => `<a class="${a}" ${zahl[a] ? `href="#trainer" data-ueben="${el.dataset.torte}" data-w="${k}"` : 'role="link" aria-disabled="true"'}>${t}</a>`).join("")}</div>` : "");
  });
}
const standText = li => AMPEL.find(([k]) => k === stand(li))[1];
function zeichneStand() {
  document.querySelectorAll(".wort").forEach(w => { w.dataset.st = stand(w.li); });
  document.querySelectorAll(".tk:not(.ik)").forEach(k => {
    const x = AUSWAHL[k.hash.slice(1)], gewusst = x.w.filter(w => ampel(w) === "ja").length, geuebt = x.w.some(w => vok[w.key]);
    const f = x.w.filter(faellig).length;
    k.querySelector(".tkb i").style.width = gewusst / x.w.length * 100 + "%";
    k.querySelector("small").textContent = geuebt ? L(`${gewusst} von ${x.w.length} gewusst`, `已掌握 ${gewusst}/${x.w.length}`, `${gewusst} of ${x.w.length} known`) + (f ? ` · ${f} ` + L("fällig", "待复习", "due") : "") : anzahl(x.w.length);
  });
  zeichneTorten(); zeichneInselKachel();
}

/* ---------- Ansichten: #start = Übersicht, #b-xxxx = Bereich, #t-xxxx = Wolke ---------- */
const zk = [...document.querySelectorAll(".zk")], bk = [...document.querySelectorAll(".bk")];
const bereichY = {}; // Scrollstand je Bereich, für den Rückweg aus einer Wolke
let sicht = speicher.get("sicht", "wolke");
function setzeSicht(s) {
  if (sicht === "geschichte" && s !== sicht) { lauf++; stopp(); markiere(null); }
  sicht = s; speicher.set("sicht", s); body.classList.toggle("in-gesch", s === "geschichte");
  body.classList.toggle("in-liste", s === "liste"); body.classList.toggle("in-mosaik", s === "mosaik");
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
  hoZeiten(); zeichneVok(); // Anhören und Trainer gelten für die hervorgehobene Gruppe
}
function fuelle(id, el) {
  const a = $(id); a.replaceChildren();
  if (!el) { a.removeAttribute("href"); return; }
  a.href = "#" + el.id.slice(2);
  a.append(neuEl("span", "", el.dataset.de)); // Navigation immer in der Sprache der Oberfläche
}
function zeige() {
  const h = trainerAnsicht(location.hash.slice(1));
  const v = (h && document.getElementById("v-" + h)) || $("v-start");
  const tr = TRAINER.includes(h);
  body.classList.toggle("trainer", tr); $("vt-x").hidden = !tr || ["#hoeren", "#insel"].includes(location.hash); // Hörmodus: Pfeil unten links, Insel: eigener Kopf
  document.querySelectorAll(".view").forEach(x => x.hidden = x !== v);
  const i = zk.indexOf(v), an = i >= 0, inBereich = bk.includes(v);
  body.classList.toggle("auf-start", v === $("v-start")); body.classList.toggle("auf-bereich", inBereich);
  $("leiste").hidden = !an; $("bartitel").hidden = an;
  $("bartitel").textContent = v.dataset.titel;
  lauf++; if (h !== "frage") stopp(); alleAus(); markiere(null); karteZu();
  if (an) {
    $("hoch").href = "#" + v.dataset.b; $("hoch").setAttribute("aria-label", L("Zurück zum Bereich ", "返回主题 ", "Back to topic ") + v.dataset.bn);
    fuelle("l-vor", zk[i - 1]); fuelle("l-akt", v); fuelle("l-nach", zk[i + 1]);
    if (sicht === "geschichte" && !v.querySelector(".gesch")) setzeSicht("wolke"); // noch nicht jede Wolke hat eine
    wolkeNeu();
    vorholen(clipInfo(v.querySelector(".vok li").dataset.a)[0]).catch(() => {});
    const u = vtZurueck === h && v.querySelector(".ueben"); vtZurueck = null;
    if (u) u.scrollIntoView({ block: "center", behavior: "instant" }); else scrollTo({ top: 0, behavior: "instant" });
    if (sucheWort) { const li = sucheWort, w = [...v.querySelectorAll(".wort")].find(x => x.li === li); sucheWort = null; if (w) zeigeKarte(w, false); }
  } else if (tr) scrollTo({ top: 0, behavior: "instant" });
  else if (inBereich) { miniWolken(); vtZurueck = null; scrollTo({ top: bereichY[h] || 0, behavior: "instant" }); }
  else { const y = speicher.get("starty", 0); miniWolken(); scrollTo({ top: y, behavior: "instant" }); }
  zeichneVok();
  if (h === "insel") inselAuf(); else inselZu();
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
  $("kacheln").hidden = !!q; document.querySelector("#v-start [data-torte]").classList.toggle("weg", !!q); $("keintreffer").hidden = !q || treffer.length > 0;
  if (!q) miniWolken();
});

/* ---------- Chinesische Schrift: Druckschrift, Handschrift (LXGW WenKai GB), Schnell notiert (Long Cang) ---------- */
const SCHRIFTEN = { klar: L("Druckschrift", "印刷体", "Printed"), hand: L("Handschrift", "手写体", "Handwriting"), notiz: L("Schnell notiert", "随手写", "Quick notes") };
function setzeSchrift(k) { if (!SCHRIFTEN[k]) k = "klar"; document.documentElement.dataset.schrift = k; return k; }
setzeSchrift(document.documentElement.lang === "zh-CN" ? "klar" : speicher.get("schrift", "klar")); // en.html: dort wird Englisch gelernt
if (document.documentElement.lang !== "zh-CN") {
  const s = document.createElement("section"); s.className = "schriftw"; s.setAttribute("role", "radiogroup"); s.setAttribute("aria-label", L("Chinesische Schrift", "中文字体", "Chinese font"));
  s.innerHTML = `<h2>${L("Chinesische Schrift", "中文字体", "Chinese font")}</h2><div>${Object.entries(SCHRIFTEN).map(([k, n]) => `<button type="button" role="radio" data-wahl="${k}"><b data-schrift="${k}" lang="zh-CN">学中文</b>${n}</button>`).join("")}</div>`;
  const zeig = k => s.querySelectorAll("button").forEach(b => b.setAttribute("aria-checked", b.dataset.wahl === k));
  s.addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    speicher.set("schrift", b.dataset.wahl); zeig(setzeSchrift(b.dataset.wahl));
    document.fonts.ready.then(() => { document.querySelectorAll(".mini").forEach(m => m.replaceChildren()); miniWolken(); }); // andere Breite, neu legen
  });
  zeig(document.documentElement.dataset.schrift);
  $("offline").before(s);
}

/* ---------- Schalter: Wolke und Liste merken sich Pinyin und Deutsch getrennt ---------- */
const klassen = { py: ["py-aus", false], de: ["de-aus", false], ton: ["ton-an", true] };
const schalterName = k => k !== "ton" && sicht === "wolke" ? k + "-w" : k !== "ton" && sicht === "mosaik" ? k + "-m" : k;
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
   Lernstand in ww-vok: { "汉字|pinyin": [Stufe, fällig am] }. Stufe 0 = zuletzt nicht gewusst.
   Dritter Wert 1 = unsicher (gelb). Jeder Fehler geht eine Farbe zurück (grün → gelb → rot), jede Runde auf Anhieb eine vor. */
const TRAINER = ["trainer", "frage", "fertig", "hoeren", "mosaik", "insel"]; // Ansichten mit ✕ statt Themenleiste
const ABSTAND = [1, 1, 3, 7, 16, 35]; // Tage bis zur nächsten Abfrage je Stufe
const IC_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';
const IC_PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>';
const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const tagKey = t => t.getFullYear() + "-" + String(t.getMonth() + 1).padStart(2, "0") + "-" + String(t.getDate()).padStart(2, "0");
const tagIn = n => { const t = new Date(); t.setHours(12, 0, 0, 0); t.setDate(t.getDate() + n); return tagKey(t); };
const vok = speicher.get("vok", {});
const STUFEN = L(["1", "2", "3", "4", "5", "6", "7+"], ["A1", "A2", "B1", "B2", "C1", "C2"]); // HSK oder CEFR
const hskStufe = li => EN ? STUFEN.indexOf(li.querySelector(".hsk").textContent) + 1 : +(li.querySelector(".hsk").textContent.match(/\d$/) || [0])[0]; // „HSK 4“ und „3.0·4“ → 4, „–“ → 0
const THEMEN = zk.map(v => ({ id: v.id.slice(2), b: v.dataset.b, z: v.dataset.z, de: v.dataset.de, v, w: [...v.querySelectorAll(".vok li[data-d]")].map(li => {
  const zh = li.querySelector(".vz").textContent.trim(), py = li.querySelector(".vm .py").textContent.trim();
  return { zh, py, de: li.querySelector(".vd").firstChild.textContent, key: schluessel(li), li, bild: li.dataset.i, h: hskStufe(li), ton: { zh: li.dataset.a, de: li.dataset.d } };
}) }));
const ALLE = [...new Map(THEMEN.flatMap(x => x.w).map(w => [w.key, w])).values()]; // jedes Wort einmal
const BEREICHE = bk.map(v => { const id = v.id.slice(2); return { id, z: v.dataset.z, de: v.dataset.de, v, w: THEMEN.filter(x => x.b === id).flatMap(x => x.w) }; });
const AUSWAHL = Object.fromEntries([...THEMEN, ...BEREICHE, { id: "alle", v: $("v-start"), w: ALLE }].map(x => [x.id, x])); // alles, was sich üben lässt

/* ---------- Wolkeninsel ----------
   Sind alle Wörter einer Wolke gleichzeitig grün, gibt es ein Inselteil; es bleibt, auch wenn ein Wort wieder unsicher wird. Zählt immer die ganze Wolke, ohne HSK-Filter.
   ww-insel: { da: [Wolken], neu: [verdient, auf der Insel noch nicht gezeigt] }. Die Insel selbst läuft in einem Rahmen (insel.html, gebaut aus Yúnkāi). */
const kurzId = x => x.id.slice(2), INSELALLE = new Set(THEMEN.map(kurzId)), inselVorschau = /[?&]vorschau\b/.test(location.search); // ?vorschau#insel zeigt alle Teile, ohne etwas zu speichern
const insel = (d => ({ da: ((d && d.da) || []).filter(i => INSELALLE.has(i)), neu: ((d && d.neu) || []).filter(i => INSELALLE.has(i)) }))(speicher.get("insel", null));
function inselPruefe(melden) { // gibt die gerade verdienten Wolken zurück
  const neu = THEMEN.filter(x => !insel.da.includes(kurzId(x)) && x.w.every(w => ampel(w) === "ja"));
  if (!neu.length) return neu;
  insel.da.push(...neu.map(kurzId)); if (melden) insel.neu.push(...neu.map(kurzId));
  speicher.set("insel", insel); return neu;
}
inselPruefe(false); // schon vor dem Einbau der Insel Gelerntes zählt mit
const inselDa = () => inselVorschau ? [...INSELALLE] : insel.da;
const inselBilder = new Map();
function inselBild(id) { // kleines Standbild, erst geladen, wenn das Teil da ist
  if (!inselBilder.has(id)) inselBilder.set(id, new Promise(r => { const b = new Image(); b.onload = () => r(b); b.onerror = () => { inselBilder.delete(id); r(null); }; b.src = bildAdresse("insel-" + id); }));
  return inselBilder.get(id);
}
let inselMal = 0;
async function zeichneInselKachel() {
  const k = $("insel-k"), da = inselDa(), n = THEMEN.length;
  k.querySelector("small").textContent = L(`${da.length} von ${n} Teilen`, `${da.length}/${n} 块`, `${da.length} of ${n} pieces`);
  k.querySelector(".tkb i").style.width = da.length / n * 100 + "%";
  const c = k.querySelector("canvas"), b = c.clientWidth, h = c.clientHeight, d = Math.min(3, devicePixelRatio || 1), nr = ++inselMal; if (!b) return;
  const { platz, r, el, b: bb, h: bh, mitte } = window.INSEL, si = Math.sin(el * Math.PI / 180), co = Math.cos(el * Math.PI / 180), alle = [...INSELALLE].filter(i => platz[i]).map(i => ({ i, x: platz[i][0], y: -platz[i][1] * si, an: da.includes(i) })).sort((p, q) => p.y - q.y);
  const bilder = new Map(await Promise.all(alle.filter(p => p.an).map(async p => [p.i, await inselBild(p.i)]))); if (nr !== inselMal) return;
  const im = alle.filter(p => p.an), mitt = im.find(p => p.i === da[da.length - 1]) || alle[36], s = im.length ? 22 : 15; // Ausschnitt rund um das neueste Teil
  const X = x => b / 2 + (x - mitt.x) * s, Y = y => h / 2 + (y - mitt.y + (im.length ? .9 : 0)) * s;
  c.width = b * d; c.height = h * d; const g = c.getContext("2d"); g.scale(d, d); g.imageSmoothingQuality = "high";
  const f = g.createLinearGradient(0, 0, 0, h); f.addColorStop(0, "#2f5f9f"); f.addColorStop(1, "#9fb9df"); g.fillStyle = f; g.fillRect(0, 0, b, h);
  g.strokeStyle = "rgba(255,255,255,.4)"; g.fillStyle = "rgba(255,255,255,.1)";
  for (const p of alle) if (!p.an) { g.beginPath(); for (let i = 0; i < 6; i++) g.lineTo(X(p.x + r * .95 * Math.sin(i * Math.PI / 3)), Y(p.y - r * .95 * Math.cos(i * Math.PI / 3) * si)); g.closePath(); g.fill(); g.stroke(); }
  for (const p of im) { const q = bilder.get(p.i); if (q) g.drawImage(q, X(p.x - bb / 2), Y(p.y - mitte * co - bh / 2), bb * s, bh * s); }
}
function inselMeldung(neu) { // am Ende einer Runde, nur wenn eine Wolke fertig wurde
  const k = $("vt-insel"); k.hidden = !neu.length; if (!neu.length) return;
  const namen = neu.map(x => x.de), eins = neu.length === 1;
  k.querySelector("b").textContent = eins ? L(`Neues Inselteil: ${namen[0]}`, `岛屿新增一块：${namen[0]}`, `New island piece: ${namen[0]}`) : L(`${neu.length} neue Inselteile`, `岛屿新增 ${neu.length} 块`, `${neu.length} new island pieces`);
  k.querySelector("small").textContent = eins ? L(`Alle ${neu[0].w.length} Wörter gewusst.`, `${neu[0].w.length} 个单词全部掌握。`, `All ${neu[0].w.length} words known.`) : namen.join(L(", ", "、"));
  k.querySelector("img").src = bildAdresse("insel-" + kurzId(neu[0]));
}
function inselAuf() {
  if ($("v-insel").querySelector("iframe")) return;
  const f = neuEl("iframe"); f.title = L("Wolkeninsel", "云岛", "Cloud Island"); f.src = window.INSELSEITE; $("v-insel").append(f);
}
function inselZu() { const f = $("v-insel").querySelector("iframe"); if (f) f.remove(); }
for (const i of ["insel-k", "vt-insel"]) $(i).addEventListener("click", () => { sp.loop = false; spQuelle(leer(8)).catch(() => {}); }); // im Tipp: danach darf die Insel auf dem iPhone sprechen
window.INSELBRUECKE = { // ruft insel.js im Rahmen
  daten() {
    const da = inselDa(), neu = inselVorschau ? [] : insel.neu, rand = $("insel-rand");
    const d = { sprache: SPRACHE, schrift: document.documentElement.dataset.schrift, neu, rand: [rand.offsetHeight, rand.offsetWidth], themen: THEMEN.map(x => {
      const id = kurzId(x), alle = [...x.v.querySelectorAll(".bsp li.dz")], eigene = alle.filter(l => !l.closest(".gesch")), zeilen = eigene.length > 5 ? eigene : alle; // wenige Beispielsätze: Sätze der Geschichte dazu
      const t = (l, k) => { const e = l.querySelector(k); return e ? e.textContent.trim() : ""; };
      return { id, de: x.de, zh: x.z, b: x.v.dataset.bn, n: x.w.length, ok: x.w.filter(w => ampel(w) === "ja").length, da: da.includes(id), bild: "../wolken/" + bildAdresse("insel-" + id),
        saetze: [...new Map(zeilen.map(l => [l.dataset.a, [l.dataset.a, t(l, ".zh"), t(l, ".py"), t(l, ".de")]])).values()] }; }) };
    if (insel.neu.length && !inselVorschau) { insel.neu = []; speicher.set("insel", insel); }
    return d;
  },
  sprich: ref => spiele(ref, null), still() { lauf++; stopp(); }, redet: () => !!quelle,
  zu() { $("vt-x").click(); }, wolke(id) { location.hash = "t-" + id; }
};
const gruppeVon = id => +AUSWAHL[id].v.dataset.nur || 0; // in der Wolke hervorgehobene Untergruppe, 0 = alle
function teilwahl(id, g) { // Bereich oder Wolke, mit g nur diese Untergruppe der Wolke
  const x = AUSWAHL[id], chip = x && g && x.v.querySelector(`.chip[data-chip="${g}"]`);
  return chip ? { ...x, gr: chip.textContent, de: x.de + " · " + chip.textContent, w: x.w.filter(w => +w.li.closest(".gruppe").dataset.g === g) } : x;
}
function beschrifte(knopf, x, tun) { // Knopftext nennt die gewählte Untergruppe
  const t = knopf.querySelector("b"); t.dataset.alle ||= t.textContent;
  t.textContent = x.gr ? L(`Nur „${x.gr}“ ${tun}`, `只${tun}“${x.gr}”`, `${tun} “${x.gr}” only`) : t.dataset.alle;
}

/* HSK-Filter „von – bis“: eine Einstellung für Trainer, Mosaik, Liste und Anhören. Stufe 7 = HSK 3.0, Stufen 7–9 */
const HMAX = STUFEN.length, KEINE = L("Keine Wörter in diesen HSK-Stufen.", "这些级别没有单词。", "No words at these HSK levels.");
const hsk = Object.assign({ von: 1, bis: HMAX, ohne: true }, speicher.get("hsk", {})); // ohne: auch Wörter ohne HSK-Stufe
const hskVoll = () => hsk.von === 1 && hsk.bis === HMAX;
const hskAn = () => !hskVoll() || !hsk.ohne;
const passt = w => w.h ? w.h >= hsk.von && w.h <= hsk.bis : hsk.ohne;
const gefiltert = x => x.w.filter(passt);
const hskFelder = [...document.querySelectorAll(".hf")];
for (const f of hskFelder) {
  const wahl = k => `<select data-hsk="${k}" aria-label="${L("HSK", "级别")} ${L(k, k === "von" ? "从" : "到", k === "von" ? "from" : "to")}">` + Array.from({ length: HMAX }, (_, i) => `<option value="${i + 1}">${STUFEN[i]}</option>`).join("") + "</select>";
  f.innerHTML = `<div class="hfz"><span>${L("HSK", "级别")}</span>${wahl("von")}<span>${L("bis", "到", "to")}</span>${wahl("bis")}${L('<button type="button" data-hsk="ohne">ohne Stufe</button>', "", '<button type="button" data-hsk="ohne">no level</button>')}</div>`
    + `<p class="klein" hidden><span aria-live="polite"></span><button type="button" data-hsk="alle">${L("Filter aus", "取消筛选", "Clear filter")}</button></p>`;
}
function zeichneHsk() {
  for (const f of hskFelder) {
    f.querySelector("[data-hsk=von]").value = hsk.von; f.querySelector("[data-hsk=bis]").value = hsk.bis;
    const o = f.querySelector("[data-hsk=ohne]"); if (o) o.setAttribute("aria-pressed", hsk.ohne);
    const x = f.closest("#v-hoeren") ? teilwahl(ho.id, ho.g) : f.dataset.hf ? AUSWAHL[f.dataset.hf] : vtAuswahl();
    f.classList.toggle("an", hskAn()); f.querySelector("p").hidden = !hskAn();
    if (x) f.querySelector("p span").textContent = L(`${gefiltert(x).length} von ${x.w.length} Wörtern`, `${gefiltert(x).length}/${x.w.length}个单词`, `${gefiltert(x).length} of ${x.w.length} words`);
  }
}
function hskMarken() { // Wörter außerhalb des Filters: in der Wolke blass, in der Liste ausgeblendet
  for (const x of THEMEN) for (const w of x.w) w.li.classList.toggle("raus", !passt(w));
  document.querySelectorAll(".wort").forEach(b => b.classList.toggle("raus", b.li.classList.contains("raus")));
  document.querySelectorAll(".gruppe").forEach(g => g.classList.toggle("leer", !g.querySelector(".vok li:not(.raus)")));
}
function hskSetze(neu) {
  Object.assign(hsk, neu); speicher.set("hsk", hsk);
  if (alleBtn) { lauf++; stopp(); alleAus(); markiere(null); }
  hskMarken();
  document.querySelectorAll(".zk .mosaik").forEach(m => m.replaceChildren()); wolkeNeu();
  vtThemen(); if (vtWahl.w) vtZahlen();
  zeichneHsk(); hoZeiten(); zeichneVok();
  if (location.hash === "#hoeren") hoNeu(true);
}
document.addEventListener("change", e => {
  const k = e.target.dataset.hsk; if (!k) return;
  const n = { ...hsk, [k]: +e.target.value }, voll = hskVoll();
  if (n.von > n.bis) n[k === "von" ? "bis" : "von"] = n[k];
  // Wer Stufen eingrenzt, will zunächst nur diese; der volle Bereich nimmt alle Wörter wieder auf
  const jetztVoll = n.von === 1 && n.bis === HMAX;
  if (voll !== jetztVoll) n.ohne = jetztVoll;
  hskSetze(n);
});
document.addEventListener("click", e => {
  const b = e.target.closest("button[data-hsk]"); if (!b) return;
  hskSetze(b.dataset.hsk === "ohne" ? { ohne: !hsk.ohne } : { von: 1, bis: HMAX, ohne: true });
});
const faellig = w => !!vok[w.key] && vok[w.key][1] <= tagKey(new Date());
let vtHer = "start", vtZurueck = null, vtLauf = 0, vtHalt = false, urteil = null, runde = null;
let nochmal = false; // Tipp auf die umgedrehte Bildkarte: Wort noch einmal sprechen
let tipp = false; // Tipp auf den Bildschirm: Lösung sofort zeigen, ohne Audio und Mikrofon abzuwarten

// wird von zeige() bei jedem Ansichtswechsel gerufen
function trainerAnsicht(h) {
  if ((h === "frage" || h === "fertig") && !runde || h === "mosaik" && !mosaikWahl) h = "trainer";
  if (h !== "frage") { vtLauf++; vtStumm(); mikAus(); wachAus(); sp.pause(); kontextZu(); }
  if (h !== "hoeren") hoAus();
  if (TRAINER.includes(h)) { /* vtHer bleibt: dorthin führt ✕ zurück */ }
  else vtHer = h && document.getElementById("v-" + h) ? h : "start";
  if (h === "trainer") vtFormular();
  if (h === "hoeren") hoZeige();
  if (h === "mosaik") mosaikAnsicht();
  return h;
}
$("vt-x").addEventListener("click", () => { vtZurueck = location.hash === "#hoeren" ? null : vtHer; location.hash = vtHer; });
$("ho-zu").addEventListener("click", () => $("vt-x").click());
$("vt-zurueck").addEventListener("click", () => { vtZurueck = vtHer; location.hash = vtHer; });
$("vt-neu").addEventListener("click", () => location.replace("#trainer"));

/* Zähler am Button jedes Themas */
function zeichneVok() {
  for (const id of Object.keys(AUSWAHL)) {
    const x = teilwahl(id, gruppeVon(id));
    const sp = x.v.querySelector(".ueben span"); if (!sp) continue;
    beschrifte(sp.parentNode, x, L("trainieren", "练习", "Practice"));
    const m = gefiltert(x), f = m.filter(faellig).length, neu = m.filter(w => !vok[w.key]).length;
    sp.textContent = !m.length ? L("keine Wörter", "没有单词", "no words") : [f && f + L(" fällig", "个待复习", " due"), neu && neu + L(" neu", "个新词", " new")].filter(Boolean).join(" · ") || L("nichts fällig", "暂无待复习", "nothing due");
  }
  zeichneStand();
}

/* ---------- Hörmodus: Deutsch, Pause, zweimal Mandarin, nächstes Wort ----------
   Alle Wörter der Auswahl werden zu einer einzigen MP3 zusammengesetzt und über <audio> abgespielt. Nur so läuft der Ton
   auf dem iPhone bei gesperrtem Bildschirm weiter; Web Audio und Timer hält iOS dann an.
   Kopiert wird ohne Dekodieren, siehe schnitt(). */
const HO = { vor: .4, zwischen: 1, nach: 1.2 };  // Stille in s: vor dem Wort, zwischen den beiden Mandarin-Clips, danach
const hoEinst = Object.assign({ pause: "2", folge: "reihe", ende: "neu" }, speicher.get("ho", {}));
const ho = { id: speicher.get("ho-id", null), g: speicher.get("ho-g", 0), a: new Audio(), teile: [], url: null, bau: 0, i: -1, ab: null, bereit: false };
const rahmen = s => Math.round(s / RS);
async function hoBaue(woerter, pause) { // → { blob, teile: [{ w, t: Beginn, z: Beginn Mandarin }] }
  const zids = [...new Set(woerter.flatMap(w => [clipInfo(w.ton.de)[0], clipInfo(w.ton.zh)[0]]))];
  const daten = Object.fromEntries(await Promise.all(zids.map(async z => [z, await ladeRoh(z)])));
  const kopf = daten[zids[0]].slice(0, 4), still = new Uint8Array(RB); still.set(kopf); still[2] &= 0xfd; // leerer Rahmen = Stille
  const stuecke = [], teile = []; let n = 0;
  const dazu = u => { stuecke.push(u); n += u.length / RB; };
  const stille = s => { const k = rahmen(s), u = new Uint8Array(k * RB); for (let i = 0; i < k; i++) u.set(still, i * RB); dazu(u); };
  for (const w of woerter) {
    const [dz, d] = clipInfo(w.ton.de), [mz, m] = clipInfo(w.ton.zh);
    if (!d || !m) continue;
    const teil = { w, t: n * RS }, mandarin = schnitt(daten[mz], m);
    stille(HO.vor); dazu(schnitt(daten[dz], d)); stille(pause);
    teil.z = n * RS;
    dazu(mandarin); stille(HO.zwischen); dazu(mandarin); stille(HO.nach);
    teile.push(teil);
  }
  return { blob: new Blob(stuecke, { type: "audio/mpeg" }), teile };
}
const hoDauer = x => { // geschätzte Länge als Text
  const m = gefiltert(x); if (!m.length) return L("keine Wörter", "没有单词", "no words");
  const s = m.reduce((s, w) => { const d = clipInfo(w.ton.de)[1], m = clipInfo(w.ton.zh)[1]; return d && m ? s + d[1] + 2 * m[1] + .3 : s; }, 0)
    + m.length * (+hoEinst.pause + HO.vor + HO.zwischen + HO.nach);
  return Math.max(1, Math.round(s / 60)) + L(" min", "分钟");
};
function hoZeiten() {
  document.querySelectorAll("[data-hoeren]").forEach(b => {
    const id = b.dataset.hoeren, x = teilwahl(id, gruppeVon(id));
    beschrifte(b, x, L("anhören", "听", "Listen to"));
    b.querySelector("span").textContent = hoDauer(x);
  });
}
function hoAus() { ho.bau++; ho.a.pause(); ho.bereit = false; ho.i = -1; if ("mediaSession" in navigator) navigator.mediaSession.metadata = null; }
function hoZeige() {
  if (!AUSWAHL[ho.id]) ho.id = BEREICHE[0].id;
  const x = teilwahl(ho.id, ho.g);
  $("ho-name").innerHTML = `<span class="zh">${esc(x.z)}</span> ${esc(x.de)}`;
  if (!ho.teile.length || ho.i < 0) { const n = gefiltert(x).length; $("ho-zahl").textContent = n ? anzahl(n) + " · " + hoDauer(x) : KEINE; $("ho-fort").style.width = 0; }
  zeichneHsk(); hoTaste();
}
function hoTaste() {
  const an = !ho.a.paused;
  $("ho-halt").innerHTML = an ? IC_PAUSE : IC_PLAY; $("ho-halt").setAttribute("aria-label", an ? "Pause" : L("Abspielen", "播放", "Play"));
}
const hoLeer = () => { $("ho-de").textContent = $("ho-zh").textContent = $("ho-py").textContent = $("ho-meld").textContent = ""; };
/* Neu zusammensetzen, möglichst beim aktuellen Wort weiter; angehalten: erst bei Play */
function hoNeu(weiter) {
  const ab = weiter ? ho.bereit ? ho.teile[ho.i].w : ho.ab : null, still = ho.a.paused;
  if (!still) { hoStart(ab); return; }
  ho.bau++; ho.bereit = false; ho.i = -1; ho.ab = ab; hoLeer(); hoZeige();
}
/* Muss im Tipp beginnen: iOS erlaubt play() nach dem Laden nur, wenn das Element schon im Tipp gestartet wurde. */
let stummUrl = null;
function hoFrei() {
  if (!stummUrl) { const k = 20, u = new Uint8Array(k * RB); for (let i = 0; i < k; i++) u.set([0xff, 0xf3, 0x64, 0xc4], i * RB); stummUrl = URL.createObjectURL(new Blob([u], { type: "audio/mpeg" })); }
  ho.a.loop = true; ho.a.src = stummUrl; ho.a.play().catch(() => {});
}
async function hoStart(ab = null) { // ab: Wort, bei dem es weitergeht
  const id = ++ho.bau, x = teilwahl(ho.id, ho.g), m = gefiltert(x);
  ho.bereit = false; ho.i = -1; ho.ab = null;
  if (!m.length) { ho.a.pause(); hoLeer(); hoZeige(); return; }
  lauf++; stopp(); sitzung("playback"); hoFrei();
  if (ctx) ctx.suspend().catch(() => {});
  $("ho-meld").textContent = L("Lädt …", "正在加载……", "Loading …");
  const w = hoEinst.folge === "misch" ? mische(m) : m;
  let neu;
  try { neu = await hoBaue(w, +hoEinst.pause); }
  catch { if (id === ho.bau) { ho.a.pause(); $("ho-meld").textContent = L("Ton nicht geladen. Bist du offline?", "发音加载失败，是否没有网络？", "Audio did not load. Are you offline?"); hoTaste(); } return; }
  if (id !== ho.bau) return;
  if (ho.url) URL.revokeObjectURL(ho.url);
  ho.url = URL.createObjectURL(neu.blob); ho.teile = neu.teile;
  ho.a.src = ho.url; ho.a.loop = hoEinst.ende === "neu"; ho.bereit = true;
  const i = ab ? ho.teile.findIndex(t => t.w === ab) : 0;
  if (i > 0) ho.a.currentTime = ho.teile[i].t;
  $("ho-meld").textContent = ""; hoWort(Math.max(0, i));
  try { await ho.a.play(); } catch { if (id === ho.bau) hoTaste(); }
}
function hoWort(i) { // Anzeige in der App und auf dem Sperrbildschirm
  ho.i = i;
  const { w } = ho.teile[i], x = teilwahl(ho.id, ho.g);
  $("ho-zahl").textContent = `${i + 1} ${L("von", "/", "of")} ${ho.teile.length}`; $("ho-fort").style.width = (i + 1) / ho.teile.length * 100 + "%";
  $("ho-de").textContent = w.de; $("ho-zh").textContent = w.zh; $("ho-py").textContent = w.py;
  $("ho-m").classList.remove("da");
  if ("mediaSession" in navigator && window.MediaMetadata) navigator.mediaSession.metadata = new MediaMetadata({ title: w.de, artist: w.zh + " " + w.py, album: x.de });
}
function hoTakt() {
  if (!ho.bereit) return;
  const t = ho.a.currentTime; let i = ho.teile.findLastIndex(x => x.t <= t + .01); if (i < 0) i = 0;
  if (i !== ho.i) hoWort(i);
  $("ho-m").classList.toggle("da", t >= ho.teile[i].z);
}
function hoSprung(d) {
  if (!ho.bereit) return;
  hoTakt();
  const n = ho.teile.length;
  if (d < 0 && ho.a.currentTime - ho.teile[ho.i].t > 2.5) d = 0; // erst zum Anfang des Wortes, dann eins zurück
  const i = (ho.i + d + n) % n;
  ho.a.currentTime = ho.teile[i].t; hoWort(i);
}
function hoHalt() { if (!ho.bereit) hoStart(ho.ab); else if (ho.a.paused) { sitzung("playback"); ho.a.play().catch(() => {}); } else ho.a.pause(); }
for (const e of ["play", "pause", "ended"]) ho.a.addEventListener(e, hoTaste);
for (const e of ["timeupdate", "seeked"]) ho.a.addEventListener(e, hoTakt);
if ("mediaSession" in navigator) for (const [k, f] of [["play", () => ho.a.paused && hoHalt()], ["pause", () => ho.a.pause()], ["previoustrack", () => hoSprung(-1)], ["nexttrack", () => hoSprung(1)]].map(([k, f]) => // Tasten auf dem Sperrbildschirm
  [k, () => location.hash === "#hoeren" ? f() : geschichteMedien(k)]))
  try { navigator.mediaSession.setActionHandler(k, f); } catch {}
document.addEventListener("click", e => {
  const b = e.target.closest("[data-hoeren]"); if (!b) return;
  ho.id = b.dataset.hoeren; ho.g = gruppeVon(ho.id); speicher.set("ho-id", ho.id); speicher.set("ho-g", ho.g);
  hoLeer(); hoStart();
});
$("ho-halt").addEventListener("click", hoHalt);
$("ho-vor").addEventListener("click", () => hoSprung(-1));
$("ho-nach").addEventListener("click", () => hoSprung(1));
for (const k of ["pause", "folge", "ende"]) {
  const s = $("ho-" + k); s.value = hoEinst[k];
  s.addEventListener("change", () => {
    hoEinst[k] = s.value; speicher.set("ho", hoEinst); hoZeiten();
    if (k === "ende") { if (ho.bereit) ho.a.loop = s.value === "neu"; }
    else if (ho.bereit) {
      const ab = k === "pause" && hoEinst.folge === "reihe" ? ho.teile[ho.i].w : null;
      if (ho.a.paused) { ho.bereit = false; ho.ab = ab; } else hoStart(ab); // angehalten: erst bei Play neu zusammensetzen
    } else hoZeige();
  });
}

/* Auswahlseite */
const vtEinst = Object.assign({ r: "de", a: "pau", anz: "20", pause: "4", max: "8", ruhe: "900", sens: "5" }, speicher.get("vt", {}));
let vtWahl = { zei: null, w: null };
let vtTeil = null; // in der Wolke gewählte Untergruppe als „t-xxxx:Gruppe“, steht zusätzlich in der Auswahlliste
const vtAuswahl = (zei = $("vt-zei").value) => { const [id, g] = zei.split(":"); return teilwahl(id, +g || 0); };
document.addEventListener("click", e => {
  const b = e.target.closest("[data-ueben]");
  if (!b) return;
  const id = b.dataset.ueben, g = gruppeVon(id);
  vtTeil = g ? id + ":" + g : null;
  vtWahl = { zei: vtTeil || id, w: b.dataset.w || null };
  vtThemen();
});
function vtThemen() { // Auswahlliste mit den Wortzahlen nach HSK-Filter
  const alt = $("vt-zei").value, zahl = x => anzahl(gefiltert(x).length);
  const teil = x => `<option value="${vtTeil}">${esc(x.z)} ${esc(x.de)} · ${zahl(x)}</option>`;
  $("vt-zei").innerHTML = `<option value="alle">${L("Alle Themen gemischt", "所有主题混合", "All topics mixed")} · ${zahl(AUSWAHL.alle)}</option>`
  + BEREICHE.map(b => `<optgroup label="${esc(b.z)} ${esc(b.de)}"><option value="${b.id}">${L("Ganzer Bereich", "整个主题：", "Whole topic:")} ${esc(b.de)} · ${zahl(b)}</option>`
    + THEMEN.filter(x => x.b === b.id).map(x => `<option value="${x.id}">${esc(x.z)} ${esc(x.de)} · ${zahl(x)}</option>` + (vtTeil && vtTeil.startsWith(x.id + ":") ? teil(vtAuswahl(vtTeil)) : "")).join("") + "</optgroup>").join("");
  if (alt) $("vt-zei").value = alt;
  if (!$("vt-zei").value) $("vt-zei").value = "alle"; // frühere Untergruppe steht nicht mehr in der Liste
}
vtThemen();
for (const k of ["r", "a"]) document.querySelectorAll(`#vt-form [name=${k}]`).forEach(i => i.checked = i.value === vtEinst[k]);
for (const k of ["anz", "pause", "max", "ruhe", "sens"]) $("vt-" + k).value = vtEinst[k];
const vtMenge = () => {
  const w = gefiltert(vtAuswahl());
  return { n: w.filter(x => !vok[x.key] || faellig(x)), l: w, u: w.filter(x => ampel(x) === "halb"), r: w.filter(x => ampel(x) === "nein"), f: ALLE.filter(w => passt(w) && faellig(w)) };
};
const HINWEIS = $("vt-hin").textContent;
function vtFormular() {
  $("vt-zei").value = vtWahl.zei || (AUSWAHL[vtHer] ? vtHer : "alle");
  vtWahl.zei = $("vt-zei").value;
  const m = vtMenge();
  vtWahl.w = vtWahl.w && m[vtWahl.w].length ? vtWahl.w : m.n.length ? "n" : "l";
  vtZahlen();
}
function vtZahlen() {
  const m = vtMenge(), zahl = anzahl;
  if (!m[vtWahl.w].length) vtWahl.w = m.n.length ? "n" : "l";
  zeichneHsk();
  $("vt-zn").textContent = m.n.length ? zahl(m.n.length) + L(" aus dieser Auswahl", "，来自所选范围", " from this selection") : L("gerade keine in dieser Auswahl", "所选范围内暂时没有", "none in this selection right now");
  $("vt-zl").textContent = m.l.length ? zahl(m.l.length) + L(", auch noch nicht fällige", "，包括还不用复习的", ", including those not due yet") : L("keine in diesen HSK-Stufen", "这些级别没有单词", "none at these HSK levels");
  for (const k of ["u", "r"]) $("vt-z" + k).textContent = m[k].length ? zahl(m[k].length) + L(" aus dieser Auswahl", "，来自所选范围", " from this selection") : L("gerade keine in dieser Auswahl", "所选范围内暂时没有", "none in this selection right now");
  $("vt-zf").textContent = m.f.length ? zahl(m.f.length) + L(" aus allen Themen", "，来自所有主题", " from all topics") : L("gerade keine", "暂时没有", "none right now");
  for (const k of ["n", "u", "r", "l", "f"]) { const i = $("vt-w-" + k); i.disabled = !m[k].length; i.checked = k === vtWahl.w; }
  $("vt-pause-t").textContent = vtEinst.pause + L(" Sekunden", "秒", " seconds");
  const mosaik = vtEinst.r === "mo", bild = vtEinst.r === "bi";
  $("vt-wann-f").hidden = mosaik || bild; // bei Bildern deckt immer der Tipp auf
  $("vt-hin").textContent = mosaik ? L("Tippen deckt eine Karte auf, nochmal tippen deckt sie wieder zu. Das Mosaik ändert deinen Lernstand nicht.", "点击翻开卡片，再点一次盖住。图片墙不影响学习进度。", "Tap a card to reveal it, tap again to cover it. The mosaic does not change your progress.")
    : bild ? L("Die Reihenfolge ist immer zufällig. Tippen dreht die Karte um. Wörter mit „Nochmal“ kommen in derselben Runde wieder.", "顺序总是随机的。点击翻面。点了“再来”的单词，本轮还会出现。", "The order is always random. Tap to flip the card. Words marked “Again” come back in the same round.") : HINWEIS;
  $("vt-start").disabled = !m[vtWahl.w].length;
  $("vt-start").textContent = $("vt-start").disabled ? L("Keine Wörter", "没有单词", "No words") : mosaik ? L("Mosaik öffnen", "打开图片墙", "Open mosaic") + " · " + zahl(m[vtWahl.w].length) : L("Start", "开始") + " · " + zahl(Math.min(m[vtWahl.w].length, +vtEinst.anz));
}
$("vt-form").addEventListener("change", e => {
  if (e.target.id === "vt-laden" || e.target.dataset.hsk) return;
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
  if (vtEinst.r === "mo") {
    mosaikWahl = { z: vtWahl.w === "f" ? "" : vtAuswahl().z, gr: vtAuswahl().gr, w: vtMenge()[vtWahl.w], neu: true };
    location.hash = "mosaik"; return;
  }
  // bei begrenzter Runde zuerst Fälliges, dann der Rest, jeweils zufällig ausgewählt
  const w = mische([...vtMenge()[vtWahl.w]]).sort((a, b) => faellig(b) - faellig(a)).slice(0, +vtEinst.anz);
  runde = { ...vtEinst, q: mische(w), n: w.length, ok: 0, fehl: new Set(), insel: [] };
  stopp(); tonAn(); // muss im Tipp laufen (iOS)
  location.hash = "frage";
  ablauf();
});

/* Ton: Clips aus den Sprite-MP3s (a/t-xxxx.mp3 Mandarin, a/t-xxxx-de.mp3 Deutsch) */
let vq = null;
const sitzung = t => { try { if (navigator.audioSession) navigator.audioSession.type = t; } catch {} };
const nap = ms => new Promise(r => setTimeout(r, ms));
const brumm = (() => { // 1 s unhörbarer Dauerton (30 Hz) als WAV: hält zwischen den Clips Lautsprecher und Bluetooth wach
  const n = 8000, d = new DataView(new ArrayBuffer(44 + 2 * n)), t = (p, x) => [...x].forEach((c, i) => d.setUint8(p + i, c.charCodeAt(0)));
  t(0, "RIFF"); d.setUint32(4, 36 + 2 * n, true); t(8, "WAVEfmt "); d.setUint32(16, 16, true); d.setUint16(20, 1, true); d.setUint16(22, 1, true);
  d.setUint32(24, n, true); d.setUint32(28, 2 * n, true); d.setUint16(32, 2, true); d.setUint16(34, 16, true); t(36, "data"); d.setUint32(40, 2 * n, true);
  for (let i = 0; i < n; i++) d.setInt16(44 + 2 * i, Math.round(7 * Math.sin(2 * Math.PI * 30 * i / n)), true);
  return new Blob([d], { type: "audio/wav" });
})();
function brummen() { sp.loop = true; spQuelle(brumm).catch(() => {}); }
function tonAn() { // im Tipp rufen (iOS): beim Start, nach Pause und nach App-Wechsel
  if (!strom) sitzung("playback"); // auch bei Stummschalter hörbar
  if (vq) sp.play().catch(() => {}); else if (sp.paused || !sp.loop) brummen();
  if (runde && runde.a === "mic") mikKontext();
}
function mikKontext() {
  const neu = !ctx || ctx.state === "closed", k = kontext();
  if (neu) { const o = k.createOscillator(), g = k.createGain(); o.frequency.value = 30; g.gain.value = .0002; o.connect(g).connect(k.destination); o.start(); }
  return k;
}
function vtStumm() { if (vq) { vq.aus = true; vq = null; brummen(); } }
sp.addEventListener("ended", () => { if (vq) vq.aus = true; });
/* App verlassen: Trainer hält an und gibt Ton und Mikrofon frei. Weiter geht es mit einem Tipp, nur dann erlaubt iOS den Ton sicher. */
document.addEventListener("visibilitychange", () => {
  if (!document.hidden || location.hash !== "#frage" || !runde) return;
  vtHalt = true; vtHaltTaste(); sp.pause(); mikAus(); kontextZu();
});
const clipInfo = ref => { const [zid, i] = ref.split(":"); return [zid, (window.AUDIO[zid] || [])[+i]]; };
function vorladen(w) { for (const r of [w.ton.zh, w.ton.de]) vorholen(clipInfo(r)[0]).catch(() => {}); }
async function sprich(w, spr, id) {
  if (id !== vtLauf || urteil || tipp) return;
  const [zid, o] = clipInfo(w.ton[spr]);
  try { if (!o) throw 0; if (!fertigeRoh[zid]) await vorholen(zid); $("vt-meld").textContent = ""; }
  catch { $("vt-meld").textContent = L("Ton nicht geladen. Bist du offline?", "发音加载失败，是否没有网络？", "Audio did not load. Are you offline?"); await warte(1500, id); return; }
  while (vtHalt && id === vtLauf && !urteil && !tipp) await nap(50);
  if (id !== vtLauf || urteil || tipp) return;
  const q = vq = { aus: false };
  sp.loop = false; spQuelle(leer(4), schnitt(fertigeRoh[zid], o), leer(4)).catch(() => {});
  for (let n = 1; id === vtLauf && !urteil && !q.aus && !sp.error; n++) {
    if (!vtHalt && sp.paused && !sp.ended && n % 15 === 0) sp.play().catch(() => {}); // nach Anruf o. Ä.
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
  strom.getTracks().forEach(t => t.stop()); if (mikQ) mikQ.disconnect(); strom = mikQ = null;
  sitzung("playback");
}
async function hoere(id) { // endet nach der Antwort, nach langer Stille oder bei Abbruch
  sitzung("play-and-record");
  let s;
  try { s = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true } }); }
  catch (e) { sitzung("playback"); throw e; }
  if (id !== vtLauf || urteil || tipp) { s.getTracks().forEach(t => t.stop()); sitzung("playback"); return; }
  strom = s;
  const neustart = async () => { // Mikrofon war weg (App-Wechsel): nach der Pause von vorn zuhören
    if (strom === s) mikAus(); else s.getTracks().forEach(t => t.stop());
    while (vtHalt && id === vtLauf && !urteil && !tipp) await nap(50);
    if (id === vtLauf && !urteil && !tipp) return hoere(id);
  };
  if (vtHalt) return neustart();
  if (mikKontext().state !== "running") await Promise.race([ctx.resume().catch(() => {}), nap(800)]);
  if (strom !== s || vtHalt) return neustart();
  if (ctx.state !== "running") throw new Error("Tonausgabe steht");
  mikQ = ctx.createMediaStreamSource(s);
  const an = ctx.createAnalyser(); an.fftSize = 1024; mikQ.connect(an);
  const buf = new Float32Array(an.fftSize), sens = +runde.sens;
  const pegel = () => { an.getFloatTimeDomainData(buf); let x = 0; for (const v of buf) x += v * v; return Math.sqrt(x / buf.length); };
  let grund = 0, n = 0;
  for (; n < 10; n++) { await nap(25); grund += pegel(); }
  const grenze = Math.max(grund / n * (4 - sens * .25), .012 - sens * .0009);
  vtStatus(L("Ich höre zu …", "正在听……", "Listening …"), "hoer");
  let spricht = false, laut = 0, letzte = 0, t = 0, vorher = performance.now();
  while (id === vtLauf && !urteil && !tipp) {
    await nap(30);
    if (strom !== s) return neustart();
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
function vtFertig(w, gewusst) { // merken; Wörter mit „Nochmal“ kommen am Ende der Runde wieder
  vtMerke(w, gewusst); runde.q.shift();
  if (gewusst) runde.ok++; else { runde.fehl.add(w.key); runde.q.push(w); }
}
function vtStatus(t, k = "") { $("vt-stat").textContent = t; $("vt-stat").className = "vt-stat " + k; }
function vtTasten(u) { $("vt-noch").classList.toggle("an", u === "noch"); $("vt-gew").classList.toggle("an", u === "gew"); }
function vtHaltTaste() { $("vt-halt").innerHTML = vtHalt ? IC_PLAY : IC_PAUSE; $("vt-halt").setAttribute("aria-label", vtHalt ? L("Fortsetzen", "继续", "Resume") : "Pause"); }
function vtMerke(w, gewusst) {
  const alt = vok[w.key], farbe = ampel(w);
  if (!gewusst) vok[w.key] = farbe === "ja" ? [0, tagIn(1), 1] : [0, tagIn(1)]; // grün → gelb, sonst rot
  else if (!runde.fehl.has(w.key)) { // nur beim ersten Versuch der Runde
    const auf = !alt || !alt[0] || faellig(w); // Stufe und Termin ändern sich nur, wenn das Wort neu, nicht gewusst oder fällig war
    const st = auf ? Math.min(5, (alt ? alt[0] : 0) + 1) : alt[0];
    vok[w.key] = [st, auf ? tagIn(ABSTAND[st]) : alt[1]];
    if (farbe === "nein") vok[w.key].push(1); // rot → gelb; bei gelb fällt die Markierung weg: grün
  }
  speicher.set("vok", vok);
  if (gewusst) runde.insel.push(...inselPruefe(true));
}
/* Bildkarte: Frage = Bild mit dem Wort in der Muttersprache darunter, Tippen dreht um, jeder weitere Tipp spricht das Wort erneut, dann „Nochmal“ oder „Gewusst“ */
async function bildFrage(w, an, id) {
  const k = $("vt-dreh"), url = bildAdresse(w.bild);
  k.classList.add("sofort"); k.classList.remove("um"); // zurückdrehen ohne Bewegung, sonst blitzt die neue Lösung auf
  k.classList.toggle("hell", HELL.has(w.bild));
  $("vt-img").src = $("vt-img2").src = url;
  for (const e of ["vt-izh", "vt-ipy", "vt-ide2"]) $(e).textContent = "";
  $("vt-ide").textContent = w.de;
  k.setAttribute("aria-label", w.de + L(", tippen dreht um", "，点击翻面", ", tap to flip"));
  $("vt-noch").disabled = $("vt-gew").disabled = true;
  if (an) new Image().src = bildAdresse(an.bild);
  vtStatus(L("Tippen dreht um", "点击翻面", "Tap to flip"));
  void k.offsetWidth; k.classList.remove("sofort");
  while (id === vtLauf && !tipp) await nap(30);
  if (id !== vtLauf) return;
  tipp = false; runde.frage = false; urteil = null;
  $("vt-izh").textContent = w.zh; $("vt-ipy").textContent = w.py; $("vt-ide2").textContent = w.de;
  $("vt-izh").style.setProperty("--n", Math.max(L(2, 4.5), zeichenbreite(w.zh)));
  k.classList.add("um"); k.setAttribute("aria-label", [w.zh, w.py, w.de].join(", "));
  $("vt-noch").disabled = $("vt-gew").disabled = false; vtStatus(L("Gewusst?", "认识吗？", "Did you know it?"), "lsg");
  do { nochmal = false; await sprich(w, "zh", id); while (id === vtLauf && !urteil && !nochmal) await nap(30); }
  while (id === vtLauf && !urteil);
}
async function ablauf() {
  const id = ++vtLauf, S = runde, vonDe = S.r === "de";
  vtHalt = false; vtHaltTaste(); $("vt-meld").textContent = ""; wachAn();
  const mitBild = S.r === "bi"; $("v-frage").classList.toggle("bild", mitBild); $("vt-noch").disabled = $("vt-gew").disabled = false;
  while (S.q.length) {
    const w = S.q[0], an = S.q[1]; urteil = null; tipp = false; S.frage = true;
    vorladen(w); if (an) vorladen(an);
    $("vt-zahl").textContent = S.ok + L(" von ", " / ", " of ") + S.n; $("vt-fort").style.width = S.ok / S.n * 100 + "%";
    if (mitBild) {
      vtTasten(null); await bildFrage(w, an, id); vtStumm();
      if (id !== vtLauf) return;
      vtFertig(w, urteil === "gew"); continue;
    }
    $("vt-f").className = S.r === "zh" ? "zh" : ""; $("vt-f").textContent = vonDe ? w.de : S.r === "zh" ? w.zh : L("Was hörst du?", "听到了什么？", "What do you hear?");
    $("vt-l").innerHTML = ""; vtTasten(null); vtStatus(L("Frage", "问题", "Question"));
    await sprich(w, vonDe ? "de" : "zh", id);
    if (!vonDe) { await warte(700, id); await sprich(w, "zh", id); } // Mandarin in der Frage zweimal
    if (id === vtLauf && !urteil) {
      let mik = S.a === "mic";
      if (mik) {
        vtStatus(L("Mikrofon …", "麦克风……", "Microphone …"));
        try { await hoere(id); mikAus(); await nap(250); }
        catch { mik = false; if (id === vtLauf) $("vt-meld").textContent = L("Mikrofon nicht verfügbar, ich warte stattdessen ", "麦克风不可用，改为等待 ", "Microphone not available, waiting instead for ") + S.pause + L(" s.", " 秒。"); }
      }
      if (!mik) { vtStatus(L("Deine Antwort", "请回答", "Your answer")); await warte(+S.pause * 1000, id); }
    }
    mikAus(); vtStumm();
    if (id !== vtLauf) return;
    tipp = false; S.frage = false;
    // Lösung: weiter geht es erst, wenn „Nochmal“ oder „Gewusst“ getippt wurde
    const frueh = urteil; urteil = null;
    vtTasten(frueh);
    $("vt-f").className = ""; $("vt-f").textContent = vonDe ? w.de : "";
    $("vt-l").innerHTML = `<b class="zh">${esc(w.zh)}</b><i>${esc(w.py)}</i>` + (vonDe ? "" : `<span>${esc(w.de)}</span>`);
    vtStatus(L("Lösung", "答案", "Answer"), "lsg");
    await sprich(w, vonDe ? "zh" : "de", id);
    if (frueh) await warte(1800, id); // schon vor der Lösung entschieden: Zeit zum Ansehen und Ändern
    else {
      await warte(500, id); await sprich(w, "zh", id);
      if (id === vtLauf && !urteil) vtStatus(L("Gewusst?", "认识吗？", "Did you know it?"), "lsg");
      while (id === vtLauf && !urteil) await nap(50);
    }
    if (id !== vtLauf) return;
    vtFertig(w, (urteil || frueh) === "gew");
  }
  const g = S.n - S.fehl.size, f = S.fehl.size;
  $("vt-satz").textContent = L(`${g} von ${S.n} ${S.n === 1 ? "Wort" : "Wörtern"} auf Anhieb gewusst`, `${anzahl(S.n)}中，一次答对 ${g} 个`, `${g} of ${anzahl(S.n)} known on the first try`);
  $("vt-ebalken").style.width = g / S.n * 100 + "%";
  $("vt-wann").textContent = f ? L(f === 1 ? "1 Wort kommt morgen wieder." : f + " Wörter kommen morgen wieder.", anzahl(f) + "明天再复习。", anzahl(f) + (f === 1 ? " comes" : " come") + " back tomorrow.") : L("Die Wörter kommen in wachsenden Abständen wieder.", "这些单词会以越来越长的间隔再次出现。", "The words come back at growing intervals.");
  $("vt-zurueck").textContent = zk.includes($("v-" + vtHer)) ? L("Zurück zur Wolke", "返回词云", "Back to the cloud") : L("Zurück", "返回", "Back");
  inselMeldung(S.insel);
  location.replace("#fertig");
}
$("vt-bild").addEventListener("click", () => {
  if (!runde || urteil || tipp) return;
  if (runde.frage) tipp = true; else if (runde.r === "bi") nochmal = true; else return;
  vtStumm();
  if (vtHalt) { vtHalt = false; vtHaltTaste(); }
  tonAn();
});
$("vt-halt").addEventListener("click", () => { vtHalt = !vtHalt; vtHaltTaste(); if (!vtHalt) return tonAn(); sp.pause(); if (ctx) ctx.suspend().catch(() => {}); });
for (const [id, u] of [["vt-noch", "noch"], ["vt-gew", "gew"]]) $(id).addEventListener("click", () => {
  urteil = u; vtTasten(u);
  if (vtHalt) { vtHalt = false; vtHaltTaste(); }
  tonAn();
});

/* Lernstand als Datei sichern und wieder laden */
$("vt-sichern").addEventListener("click", async () => {
  const name = L("Wortwolken_Lernstand_", "英语词云_进度_", "WordClouds_progress_") + tagKey(new Date()) + ".json";
  const datei = new File([JSON.stringify({ app: APP, version: 1, vok, insel: insel.da })], name, { type: "application/json" });
  try {
    if (navigator.canShare && navigator.canShare({ files: [datei] }) && matchMedia("(pointer: coarse)").matches) await navigator.share({ files: [datei] });
    else {
      const a = document.createElement("a"); a.href = URL.createObjectURL(datei); a.download = name; a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 60000);
    }
    $("vt-smeld").textContent = L("Datei erstellt: ", "已生成文件：", "File created: ") + name;
  } catch (e) { $("vt-smeld").textContent = e.name === "AbortError" ? L("Abgebrochen.", "已取消。", "Canceled.") : L("Speichern hat nicht geklappt.", "保存失败。", "Saving did not work."); }
});
$("vt-laden").addEventListener("change", async e => {
  const f = e.target.files[0]; if (!f) return;
  try {
    const d = JSON.parse(await f.text()), tag = x => typeof x === "string" && /^\d{4}-\d\d-\d\d$/.test(x);
    if (d.app !== APP || !d.vok) throw 0;
    let n = 0; // zusammenführen: je Wort der weiter in der Zukunft liegende Termin
    for (const [k, v] of Object.entries(d.vok)) if (Array.isArray(v) && Number.isInteger(v[0]) && v[0] >= 0 && v[0] <= 5 && tag(v[1]) && (!vok[k] || v[1] > vok[k][1])) { vok[k] = v[2] === 1 ? [v[0], v[1], 1] : [v[0], v[1]]; n++; }
    speicher.set("vok", vok);
    if (Array.isArray(d.insel)) { for (const i of d.insel) if (INSELALLE.has(i) && !insel.da.includes(i)) insel.da.push(i); speicher.set("insel", insel); }
    inselPruefe(false); vtZahlen(); zeichneVok();
    $("vt-smeld").textContent = L(`Geladen: ${n} ${n === 1 ? "Eintrag" : "Einträge"} übernommen.`, `已载入 ${n} 条记录。`, `Loaded: ${n} ${n === 1 ? "entry" : "entries"} added.`);
  } catch { $("vt-smeld").textContent = L("Das ist keine Sicherungsdatei der Wortwolken-App.", "这不是英语词云的备份文件。", "This is not a backup file from the Word Clouds app."); }
  e.target.value = "";
});

hskMarken(); zeichneHsk();
setzeSicht(sicht);
hoZeiten();
zeige();
}

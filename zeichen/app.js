{
const $ = id => document.getElementById(id);
const body = document.body;
const L = (de, en) => document.documentElement.lang === "en" ? en : de; // english.html: gleiche App mit englischer Oberfläche, gemeinsamer Lernstand
const speicher = {
  get(k, d) { try { const v = localStorage.getItem("zw-" + k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem("zw-" + k, JSON.stringify(v)); } catch {} }
};

/* ---------- Audio: eine MP3 pro Zeichen, Clips per Offset ---------- */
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
function stopp() { quelle = null; spLos = null; sp.pause(); }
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
function alleAus() { if (alleBtn) { alleBtn.classList.remove("on"); alleBtn.querySelector("span").textContent = L("alle hören", "play all"); alleBtn = null; } }
async function spiele(ref, el) {
  const n = ++lauf; alleAus(); markiere(el);
  try { await clip(ref); } catch {}
  if (n === lauf) markiere(null);
}
async function spieleListe(btn) {
  const n = ++lauf; alleAus();
  alleBtn = btn; btn.classList.add("on"); btn.querySelector("span").textContent = L("stopp", "stop");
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
  const t = e.target.closest("[data-a]");
  if (t) spiele(t.dataset.a, t.closest("li"));
});

/* ---------- Ansichten: #start = Übersicht, #z-xxxx = Zeichen ---------- */
const zk = [...document.querySelectorAll(".zk")];
function fuelle(id, el) {
  const a = $(id); a.replaceChildren();
  if (!el) { a.removeAttribute("href"); return; }
  a.href = "#" + el.id.slice(2);
  const z = document.createElement("span"); z.className = "zh"; z.textContent = el.dataset.z;
  const p = document.createElement("span"); p.className = "lp py"; p.textContent = el.dataset.py;
  a.append(z, p);
}
function zeige() {
  const h = trainerAnsicht(location.hash.slice(1));
  const v = (h && document.getElementById("v-" + h)) || $("v-start");
  const tr = TRAINER.includes(h);
  body.classList.toggle("trainer", tr); $("vt-x").hidden = !tr;
  document.querySelectorAll(".view").forEach(x => x.hidden = x !== v);
  const i = zk.indexOf(v), an = i >= 0;
  body.classList.toggle("auf-start", !an && !tr);
  $("leiste").hidden = !an; $("bartitel").hidden = an;
  $("bartitel").textContent = v.dataset.titel;
  lauf++; if (h !== "frage") stopp(); alleAus(); markiere(null);
  if (an) {
    fuelle("l-vor", zk[i - 1]); fuelle("l-akt", v); fuelle("l-nach", zk[i + 1]);
    speicher.set("zuletzt", h);
    vorholen(v.id.slice(2)).catch(() => {});
    const u = vtZurueck === h && v.querySelector(".ueben"); vtZurueck = null;
    if (u) u.scrollIntoView({ block: "center", behavior: "instant" }); else scrollTo(0, 0);
    zeichneVok();
  } else if (tr) scrollTo(0, 0);
  else {
    const y = speicher.get("starty", 0); scrollTo(0, y);
  }
}
addEventListener("scroll", () => { if (body.classList.contains("auf-start")) speicher.set("starty", scrollY); }, { passive: true });
addEventListener("hashchange", zeige);

/* ---------- Suche ---------- */
const norm = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ü/g, "u");
$("suche").addEventListener("input", e => {
  const q = norm(e.target.value.trim());
  let treffer = 0;
  document.querySelectorAll(".thema").forEach(t => {
    let n = 0;
    t.querySelectorAll(".kachel").forEach(k => {
      const ok = !q || norm(k.dataset.such).includes(q);
      k.hidden = !ok; if (ok) n++;
    });
    t.hidden = !n; treffer += n;
  });
  $("keintreffer").hidden = treffer > 0;
});

/* ---------- Chinesische Schrift: Druckschrift, Handschrift (LXGW WenKai GB), Schnell notiert (Long Cang) ---------- */
const SCHRIFTEN = { klar: L("Druckschrift", "Printed"), hand: L("Handschrift", "Handwriting"), notiz: L("Schnell notiert", "Quick notes") };
function setzeSchrift(k) { if (!SCHRIFTEN[k]) k = "klar"; document.documentElement.dataset.schrift = k; return k; }
setzeSchrift(speicher.get("schrift", "klar"));
{
  const s = document.createElement("section"); s.className = "schriftw"; s.setAttribute("role", "radiogroup"); s.setAttribute("aria-label", L("Chinesische Schrift", "Chinese font"));
  s.innerHTML = `<h2>${L("Chinesische Schrift", "Chinese font")}</h2><div>${Object.entries(SCHRIFTEN).map(([k, n]) => `<button type="button" role="radio" data-wahl="${k}"><b data-schrift="${k}" lang="zh-CN">学中文</b>${n}</button>`).join("")}</div>`;
  const zeig = k => s.querySelectorAll("button").forEach(b => b.setAttribute("aria-checked", b.dataset.wahl === k));
  s.addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    speicher.set("schrift", b.dataset.wahl); zeig(setzeSchrift(b.dataset.wahl));
  });
  zeig(document.documentElement.dataset.schrift);
  $("offline").before(s);
}

/* ---------- Umschalter Deutsch / English: Wahl merken, index.html leitet beim nächsten Start danach weiter ---------- */
$("fassung").addEventListener("click", e => { const a = e.target.closest("a"); if (a) speicher.set("sprache", a.lang); });

/* ---------- Schalter ---------- */
const klassen = { py: ["py-aus", false], de: ["de-aus", false], ton: ["ton-an", true] };
document.querySelectorAll("[data-sw]").forEach(b => {
  const k = b.dataset.sw, [kl, positiv] = klassen[k];
  const setze = an => { b.setAttribute("aria-pressed", an); body.classList.toggle(kl, positiv ? an : !an); speicher.set(k, an); };
  setze(speicher.get(k, true));
  b.addEventListener("click", () => setze(b.getAttribute("aria-pressed") !== "true"));
});

/* ---------- Vokabeltrainer (nach dem Vorbild im Lehrbuch) ----------
   Lernstand in zw-vok: { "汉字|pinyin": [Stufe, fällig am] }. Stufe 0 = zuletzt nicht gewusst. */
const TRAINER = ["trainer", "frage", "fertig"];
const ABSTAND = [1, 1, 3, 7, 16, 35]; // Tage bis zur nächsten Abfrage je Stufe
const IC_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';
const IC_PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>';
const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const tagKey = t => t.getFullYear() + "-" + String(t.getMonth() + 1).padStart(2, "0") + "-" + String(t.getDate()).padStart(2, "0");
const tagIn = n => { const t = new Date(); t.setHours(12, 0, 0, 0); t.setDate(t.getDate() + n); return tagKey(t); };
const vok = speicher.get("vok", {});
const ZEICHEN = zk.map(v => ({ id: v.id.slice(2), z: v.dataset.z, py: v.dataset.py, v, w: [...v.querySelectorAll(".vok li[data-d]")].map(li => {
  const zh = li.querySelector(".vz").textContent.trim(), py = li.querySelector(".vm .py").textContent.trim();
  return { zh, py, de: li.querySelector(".vd").firstChild.textContent, key: zh + "|" + py, ton: { zh: li.dataset.a, de: li.dataset.d } };
}) }));
const ALLE = [...new Map(ZEICHEN.flatMap(x => x.w).map(w => [w.key, w])).values()]; // jedes Wort einmal
const faellig = w => !!vok[w.key] && vok[w.key][1] <= tagKey(new Date());
let vtHer = "start", vtZurueck = null, vtLauf = 0, vtHalt = false, urteil = null, runde = null;
let tipp = false; // Tipp auf den Bildschirm: Lösung sofort zeigen, ohne Audio und Mikrofon abzuwarten

// wird von zeige() bei jedem Ansichtswechsel gerufen
function trainerAnsicht(h) {
  if ((h === "frage" || h === "fertig") && !runde) h = "trainer";
  if (h !== "frage") { vtLauf++; vtStumm(); mikAus(); wachAus(); sp.pause(); kontextZu(); }
  if (TRAINER.includes(h)) { $("bartitel").textContent = L("Vokabeltrainer", "Vocabulary trainer"); }
  else vtHer = h && document.getElementById("v-" + h) ? h : "start";
  if (h === "trainer") vtFormular();
  return h;
}
$("vt-x").addEventListener("click", () => { vtZurueck = vtHer; location.hash = vtHer; });
$("vt-zurueck").addEventListener("click", () => { vtZurueck = vtHer; location.hash = vtHer; });
$("vt-neu").addEventListener("click", () => location.replace("#trainer"));

/* Zähler am Button jedes Zeichens */
function zeichneVok() {
  for (const x of ZEICHEN) {
    const sp = x.v.querySelector(".ueben span"); if (!sp) continue;
    const f = x.w.filter(faellig).length, neu = x.w.filter(w => !vok[w.key]).length;
    sp.textContent = [f && f + L(" fällig", " due"), neu && neu + L(" neu", " new")].filter(Boolean).join(" · ") || L("nichts fällig", "nothing due");
  }
}

/* Auswahlseite */
const anzahl = n => n === 1 ? L("1 Wort", "1 word") : n + L(" Wörter", " words");
const vtEinst = Object.assign({ r: "de", a: "pau", anz: "20", pause: "4", max: "8", ruhe: "900", sens: "5" }, speicher.get("vt", {}));
let vtWahl = { zei: null, w: null };
document.addEventListener("click", e => {
  const b = e.target.closest("[data-ueben]");
  if (b) vtWahl = { zei: b.dataset.ueben, w: null };
});
{ // Auswahlliste nach Themen gruppiert
  let html = "", thema = null;
  for (const x of ZEICHEN) {
    const t = x.v.querySelector(".kthema").textContent;
    if (t !== thema) { html += (thema ? "</optgroup>" : "") + `<optgroup label="${esc(t)}">`; thema = t; }
    html += `<option value="${x.id}">${esc(x.z)} ${esc(x.py)} · ${anzahl(x.w.length)}</option>`;
  }
  $("vt-zei").innerHTML = html + "</optgroup>";
}
for (const k of ["r", "a"]) document.querySelectorAll(`#vt-form [name=${k}]`).forEach(i => i.checked = i.value === vtEinst[k]);
for (const k of ["anz", "pause", "max", "ruhe", "sens"]) $("vt-" + k).value = vtEinst[k];
const vtMenge = () => {
  const w = ZEICHEN.find(x => x.id === $("vt-zei").value).w;
  return { n: w.filter(x => !vok[x.key] || faellig(x)), l: w, f: ALLE.filter(faellig) };
};
function vtFormular() {
  $("vt-zei").value = vtWahl.zei || (zk.includes($("v-" + vtHer)) ? vtHer : ZEICHEN[0].id);
  vtWahl.zei = $("vt-zei").value;
  const m = vtMenge();
  vtWahl.w = vtWahl.w && m[vtWahl.w].length ? vtWahl.w : m.n.length ? "n" : "l";
  vtZahlen();
}
function vtZahlen() {
  const m = vtMenge(), zahl = anzahl;
  if (!m[vtWahl.w].length) vtWahl.w = m.n.length ? "n" : "l";
  $("vt-zn").textContent = m.n.length ? zahl(m.n.length) + L(" aus dieser Wortfamilie", " from this word family") : L("gerade keine bei diesem Zeichen", "none for this character right now");
  $("vt-zl").textContent = zahl(m.l.length) + L(", auch noch nicht fällige", ", including those not due yet");
  $("vt-zf").textContent = m.f.length ? zahl(m.f.length) + L(" aus allen Zeichen", " from all characters") : L("gerade keine", "none right now");
  for (const k of ["n", "l", "f"]) { const i = $("vt-w-" + k); i.disabled = !m[k].length; i.checked = k === vtWahl.w; }
  $("vt-pause-t").textContent = vtEinst.pause + L(" Sekunden", " seconds");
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
  // bei begrenzter Runde zuerst Fälliges, dann der Rest, jeweils zufällig ausgewählt
  const w = mische([...vtMenge()[vtWahl.w]]).sort((a, b) => faellig(b) - faellig(a)).slice(0, +vtEinst.anz);
  runde = { ...vtEinst, q: mische(w), n: w.length, ok: 0, fehl: new Set() };
  stopp(); tonAn(); // muss im Tipp laufen (iOS)
  location.hash = "frage";
  ablauf();
});

/* Ton: Clips aus den Sprite-MP3s (a/z-xxxx.mp3 Mandarin, a/z-xxxx-de.mp3 Deutsch) */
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
  catch { $("vt-meld").textContent = L("Ton nicht geladen. Bist du offline?", "Audio did not load. Are you offline?"); await warte(1500, id); return; }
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
  vtStatus(L("Ich höre zu …", "Listening …"), "hoer");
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
function vtStatus(t, k = "") { $("vt-stat").textContent = t; $("vt-stat").className = "vt-stat " + k; }
function vtTasten(u) { $("vt-noch").classList.toggle("an", u === "noch"); $("vt-gew").classList.toggle("an", u === "gew"); }
function vtHaltTaste() { $("vt-halt").innerHTML = vtHalt ? IC_PLAY : IC_PAUSE; $("vt-halt").setAttribute("aria-label", vtHalt ? L("Fortsetzen", "Resume") : "Pause"); }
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
    $("vt-zahl").textContent = S.ok + L(" von ", " of ") + S.n; $("vt-fort").style.width = S.ok / S.n * 100 + "%";
    $("vt-f").className = S.r === "zh" ? "zh" : ""; $("vt-f").textContent = vonDe ? w.de : S.r === "zh" ? w.zh : L("Was hörst du?", "What do you hear?");
    $("vt-l").innerHTML = ""; vtTasten(null); vtStatus(L("Frage", "Question"));
    await sprich(w, vonDe ? "de" : "zh", id);
    if (!vonDe) { await warte(700, id); await sprich(w, "zh", id); } // Mandarin in der Frage zweimal
    if (id === vtLauf && !urteil) {
      let mik = S.a === "mic";
      if (mik) {
        vtStatus(L("Mikrofon …", "Microphone …"));
        try { await hoere(id); mikAus(); await nap(250); }
        catch { mik = false; if (id === vtLauf) $("vt-meld").textContent = L("Mikrofon nicht verfügbar, ich warte stattdessen ", "Microphone not available, waiting instead for ") + S.pause + " s."; }
      }
      if (!mik) { vtStatus(L("Deine Antwort", "Your answer")); await warte(+S.pause * 1000, id); }
    }
    mikAus(); vtStumm();
    if (id !== vtLauf) return;
    tipp = false; S.frage = false;
    // Lösung: weiter geht es erst, wenn „Nochmal“ oder „Gewusst“ getippt wurde
    const frueh = urteil; urteil = null;
    vtTasten(frueh);
    $("vt-f").className = ""; $("vt-f").textContent = vonDe ? w.de : "";
    $("vt-l").innerHTML = `<b class="zh">${esc(w.zh)}</b><i>${esc(w.py)}</i>` + (vonDe ? "" : `<span>${esc(w.de)}</span>`);
    vtStatus(L("Lösung", "Answer"), "lsg");
    await sprich(w, vonDe ? "zh" : "de", id);
    if (frueh) await warte(1800, id); // schon vor der Lösung entschieden: Zeit zum Ansehen und Ändern
    else {
      await warte(500, id); await sprich(w, "zh", id);
      if (id === vtLauf && !urteil) vtStatus(L("Gewusst?", "Did you know it?"), "lsg");
      while (id === vtLauf && !urteil) await nap(50);
    }
    if (id !== vtLauf) return;
    const gewusst = (urteil || frueh) === "gew";
    vtMerke(w, gewusst);
    S.q.shift();
    if (gewusst) S.ok++; else { S.fehl.add(w.key); S.q.push(w); }
  }
  const g = S.n - S.fehl.size, f = S.fehl.size;
  $("vt-satz").textContent = L(`${g} von ${S.n} ${S.n === 1 ? "Wort" : "Wörtern"} auf Anhieb gewusst`, `${g} of ${anzahl(S.n)} known on the first try`);
  $("vt-ebalken").style.width = g / S.n * 100 + "%";
  $("vt-wann").textContent = f ? L(f === 1 ? "1 Wort kommt morgen wieder." : f + " Wörter kommen morgen wieder.", anzahl(f) + (f === 1 ? " comes" : " come") + " back tomorrow.") : L("Die Wörter kommen in wachsenden Abständen wieder.", "The words come back at growing intervals.");
  $("vt-zurueck").textContent = zk.includes($("v-" + vtHer)) ? L("Zurück zum Zeichen", "Back to the character") : L("Zurück", "Back");
  location.replace("#fertig");
}
$("vt-bild").addEventListener("click", () => {
  if (!runde || !runde.frage || urteil || tipp) return;
  tipp = true; vtStumm();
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
  const name = L("Zeichen_Lernstand_", "Characters_progress_") + tagKey(new Date()) + ".json";
  const datei = new File([JSON.stringify({ app: "zeichen", version: 1, vok })], name, { type: "application/json" });
  try {
    if (navigator.canShare && navigator.canShare({ files: [datei] }) && matchMedia("(pointer: coarse)").matches) await navigator.share({ files: [datei] });
    else {
      const a = document.createElement("a"); a.href = URL.createObjectURL(datei); a.download = name; a.click();
      setTimeout(() => URL.revokeObjectURL(a.href), 60000);
    }
    $("vt-smeld").textContent = L("Datei erstellt: ", "File created: ") + name;
  } catch (e) { $("vt-smeld").textContent = e.name === "AbortError" ? L("Abgebrochen.", "Canceled.") : L("Speichern hat nicht geklappt.", "Saving did not work."); }
});
$("vt-laden").addEventListener("change", async e => {
  const f = e.target.files[0]; if (!f) return;
  try {
    const d = JSON.parse(await f.text()), tag = x => typeof x === "string" && /^\d{4}-\d\d-\d\d$/.test(x);
    if (d.app !== "zeichen" || !d.vok) throw 0;
    let n = 0; // zusammenführen: je Wort der weiter in der Zukunft liegende Termin
    for (const [k, v] of Object.entries(d.vok)) if (Array.isArray(v) && Number.isInteger(v[0]) && v[0] >= 0 && v[0] <= 5 && tag(v[1]) && (!vok[k] || v[1] > vok[k][1])) { vok[k] = [v[0], v[1]]; n++; }
    speicher.set("vok", vok); vtZahlen(); zeichneVok();
    $("vt-smeld").textContent = L(`Geladen: ${n} ${n === 1 ? "Eintrag" : "Einträge"} übernommen.`, `Loaded: ${n} ${n === 1 ? "entry" : "entries"} added.`);
  } catch { $("vt-smeld").textContent = L("Das ist keine Sicherungsdatei der Zeichen-App.", "This is not a backup file from the characters app."); }
  e.target.value = "";
});

zeige();
}

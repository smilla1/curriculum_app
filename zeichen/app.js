{
const $ = id => document.getElementById(id);
const body = document.body;
const speicher = {
  get(k, d) { try { const v = localStorage.getItem("zw-" + k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem("zw-" + k, JSON.stringify(v)); } catch {} }
};

/* ---------- Audio: eine MP3 pro Zeichen, Clips per Offset (Web Audio) ---------- */
let ctx = null, quelle = null;
const puffer = {};
function kontext() {
  if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
  if (ctx.state !== "running") ctx.resume().catch(() => {}); // iOS kennt neben "suspended" auch "interrupted"
  return ctx;
}
/* Nach einem App-Wechsel bleibt der Ton auf dem iPhone oft stumm, auch nach resume(). Deshalb beim nächsten Tipp eine
   neue Tonausgabe öffnen; die geladenen Clips gelten weiter. Nur aus einem Tipp heraus rufen, sonst sperrt iOS den Ton. */
let warWeg = false, summen = false;
document.addEventListener("visibilitychange", () => { if (document.hidden) warWeg = true; });
function weckeTon() {
  if (ctx && !strom && (warWeg || ctx.state === "interrupted")) { ctx.close().catch(() => {}); ctx = null; }
  if (!strom) warWeg = false; // bei offenem Mikrofon erst beim nächsten Tipp
  const neu = !ctx, k = kontext();
  if (neu && summen) summe();
  return k;
}
function summe() { // unhörbarer Dauerton hält Lautsprecher und Bluetooth wach
  const o = ctx.createOscillator(), g = ctx.createGain();
  o.frequency.value = 30; g.gain.value = .0002; o.connect(g).connect(ctx.destination); o.start(); summen = true;
}
function lade(zid) {
  if (!puffer[zid]) puffer[zid] = tonDatei(zid)
    .then(b => new Promise((ok, fehler) => (ctx || kontext()).decodeAudioData(b, ok, fehler)))
    .catch(e => { delete puffer[zid]; throw e; });
  return puffer[zid];
}
function stopp() { if (quelle) { quelle.onended = null; try { quelle.stop(); } catch {} quelle = null; } }
async function clip(ref) {
  const [zid, i] = ref.split(":"), o = (window.AUDIO[zid] || [])[+i];
  if (!o) return;
  kontext();
  const buf = await lade(zid), k = kontext();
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
    weckeTon();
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
  if (t) { weckeTon(); spiele(t.dataset.a, t.closest("li")); }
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
  lauf++; stopp(); alleAus(); markiere(null);
  if (an) {
    fuelle("l-vor", zk[i - 1]); fuelle("l-akt", v); fuelle("l-nach", zk[i + 1]);
    speicher.set("zuletzt", h);
    lade(v.id.slice(2)).catch(() => {});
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
  if (h !== "frage") { vtLauf++; vtStumm(); mikAus(); wachAus(); if (ctx) kontext(); }
  if (TRAINER.includes(h)) { $("bartitel").textContent = "Vokabeltrainer"; }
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
    sp.textContent = [f && f + " fällig", neu && neu + " neu"].filter(Boolean).join(" · ") || "nichts fällig";
  }
}

/* Auswahlseite */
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
    html += `<option value="${x.id}">${esc(x.z)} ${esc(x.py)} · ${x.w.length} Wörter</option>`;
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
  const m = vtMenge(), zahl = n => n === 1 ? "1 Wort" : n + " Wörter";
  if (!m[vtWahl.w].length) vtWahl.w = m.n.length ? "n" : "l";
  $("vt-zn").textContent = m.n.length ? zahl(m.n.length) + " aus dieser Wortfamilie" : "gerade keine bei diesem Zeichen";
  $("vt-zl").textContent = zahl(m.l.length) + ", auch noch nicht fällige";
  $("vt-zf").textContent = m.f.length ? zahl(m.f.length) + " aus allen Zeichen" : "gerade keine";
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

/* Ton: Clips aus den Sprite-MP3s (a/z-xxxx.mp3 Mandarin, a/z-xxxx-de.mp3 Deutsch) */
let vq = null;
const sitzung = t => { try { if (navigator.audioSession) navigator.audioSession.type = t; } catch {} };
const nap = ms => new Promise(r => setTimeout(r, ms));
function tonAn() {
  sitzung("playback"); // auch bei Stummschalter hörbar
  weckeTon();
  if (!summen) summe();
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
    if (q.context !== ctx) return sprich(w, spr, id); // Tonausgabe neu geöffnet: Clip noch einmal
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
  $("vt-zurueck").textContent = zk.includes($("v-" + vtHer)) ? "Zurück zum Zeichen" : "Zurück";
  location.replace("#fertig");
}
$("vt-bild").addEventListener("click", () => {
  if (!runde || !runde.frage || urteil || tipp) return;
  tipp = true; vtStumm();
  if (vtHalt) { vtHalt = false; vtHaltTaste(); }
  weckeTon();
});
$("vt-halt").addEventListener("click", () => { vtHalt = !vtHalt; vtHaltTaste(); vtHalt ? ctx.suspend() : weckeTon(); });
for (const [id, u] of [["vt-noch", "noch"], ["vt-gew", "gew"]]) $(id).addEventListener("click", () => {
  urteil = u; vtTasten(u);
  if (vtHalt) { vtHalt = false; vtHaltTaste(); }
  weckeTon();
});

/* Lernstand als Datei sichern und wieder laden */
$("vt-sichern").addEventListener("click", async () => {
  const name = "Zeichen_Lernstand_" + tagKey(new Date()) + ".json";
  const datei = new File([JSON.stringify({ app: "zeichen", version: 1, vok })], name, { type: "application/json" });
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
    if (d.app !== "zeichen" || !d.vok) throw 0;
    let n = 0; // zusammenführen: je Wort der weiter in der Zukunft liegende Termin
    for (const [k, v] of Object.entries(d.vok)) if (Array.isArray(v) && Number.isInteger(v[0]) && v[0] >= 0 && v[0] <= 5 && tag(v[1]) && (!vok[k] || v[1] > vok[k][1])) { vok[k] = [v[0], v[1]]; n++; }
    speicher.set("vok", vok); vtZahlen(); zeichneVok();
    $("vt-smeld").textContent = `Geladen: ${n} ${n === 1 ? "Eintrag" : "Einträge"} übernommen.`;
  } catch { $("vt-smeld").textContent = "Das ist keine Sicherungsdatei der Zeichen-App."; }
  e.target.value = "";
});

zeige();
}

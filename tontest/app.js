import { silbe, stimmlage, merkmale, erkenne } from "./kern.js";
import MODELL from "./modell.js";
import { EINMESSEN, UEBEN } from "./daten.js";

const $ = id => document.getElementById(id), nap = ms => new Promise(r => setTimeout(r, ms));
const lies = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
const merk = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
const sitzung = t => { try { if (navigator.audioSession) navigator.audioSession.type = t; } catch {} };
const TIPP = ["", "Hoch ansetzen und die Höhe halten.", "In der Mitte beginnen und deutlich nach oben ziehen.", "Tief hinunter und unten bleiben.", "Hoch beginnen und schnell fallen lassen."];

let lage = lies("tt-lage", null), log = lies("tt-log", []);
let folge = [], pos = 0, misst = false, proben = [], letzte = null; // letzte: eigene Aufnahme als AudioBuffer
let ac = null, quelle = null, bereit = null, aufnahme = null;       // aufnahme: laufende Aufnahme
const wort = () => folge[pos];

/* Ton */
function tonAn() {
  if (!ac) ac = new (window.AudioContext || window.webkitAudioContext)();
  if (ac.state !== "running") ac.resume().catch(() => {});
}
function stumm() { if (quelle) { try { quelle.stop(); } catch {} quelle = null; } }
async function spiele(buf) {
  stumm(); sitzung("playback");
  if (ac.state !== "running") await Promise.race([ac.resume().catch(() => {}), nap(800)]);
  const q = ac.createBufferSource(); q.buffer = buf; q.connect(ac.destination); quelle = q; q.start(ac.currentTime + .05);
}
const puffer = new Map();
async function hoeren() {
  tonAn(); const w = wort();
  try {
    if (!puffer.has(w.a)) {
      const r = await fetch("a/" + w.a); if (!r.ok) throw new Error(r.status);
      puffer.set(w.a, await ac.decodeAudioData(await r.arrayBuffer()));
    }
    if (w === wort() && !aufnahme) await spiele(puffer.get(w.a));
  } catch { meld("Ton nicht geladen", "Bitte die Internetverbindung prüfen.", "schlecht"); }
}

/* Aufnahme */
function auf16k(x, sr) { // Tiefpass (gefensterter Sinc) und Umtasten auf 16 kHz
  if (sr === 16000) return x;
  const v = sr / 16000, g = Math.min(1, 1 / v) * .92, R = Math.ceil(12 / g), out = new Float32Array(Math.floor(x.length / v));
  for (let i = 0; i < out.length; i++) {
    const c = i * v, a = Math.max(0, Math.ceil(c - R)), b = Math.min(x.length - 1, Math.floor(c + R)); let s = 0;
    for (let k = a; k <= b; k++) { const d = k - c, p = Math.PI * d * g; s += x[k] * (d ? Math.sin(p) / p : 1) * (.5 + .5 * Math.cos(Math.PI * d / R)) * g; }
    out[i] = s;
  }
  return out;
}
// Endet 0,5 s nach der Silbe, nach 5 s oder beim zweiten Tippen. Liefert null, wenn nichts zu hören war.
async function nimmAuf(lauf) {
  let strom, q, k, still;
  try {
    stumm(); sitzung("play-and-record");
    bereit ??= ac.audioWorklet.addModule("rekorder.js").catch(e => { bereit = null; throw e; });
    await bereit;
    strom = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } });
    if (lauf.ab) return null;
    if (ac.state !== "running") await Promise.race([ac.resume().catch(() => {}), nap(1000)]);
    q = ac.createMediaStreamSource(strom); k = new AudioWorkletNode(ac, "rekorder"); still = ac.createGain(); still.gain.value = 0;
    const teile = []; let n = 0, blockP = 0, blockN = 0; const pegel = [];
    k.port.onmessage = e => { teile.push(e.data); n += e.data.length; for (const v of e.data) blockP += v * v; blockN += e.data.length;
      if (blockN >= ac.sampleRate * .02) { pegel.push(Math.sqrt(blockP / blockN)); blockP = blockN = 0; } };
    q.connect(k).connect(still).connect(ac.destination);
    const t0 = performance.now();
    while (pegel.length < 15 && performance.now() - t0 < 3000 && !lauf.ab) await nap(20); // Anlauf und Raumgeräusch
    if (!pegel.length) { // Audiosystem hängt: beim nächsten Versuch neu aufsetzen
      ac.close().catch(() => {}); ac = bereit = null; throw new Error("kein Signal");
    }
    const grund = [...pegel.slice(5, 15)].sort((a, b) => a - b)[4] || 0, grenze = Math.max(grund * 3.5, .003), ab = 15;
    if (lauf.ab) return null;
    meld("Jetzt sprechen", wort().py, "hoer");
    let laut = 0, ende = 0;
    for (let i = ab; !lauf.ab && !lauf.stopp && i < 250;) {
      if (i >= pegel.length) { if (performance.now() - t0 > 9000) break; await nap(20); continue; }
      if (pegel[i] > grenze) { laut++; ende = i; } else if (laut < 4 && i - ende > 5) laut = 0;
      if (laut >= 4 && i - ende > 25) break;
      i++;
    }
    if (lauf.ab) return null;
    const x = new Float32Array(n); let o = 0; for (const t of teile) { x.set(t, o); o += t.length; }
    // Einschaltgeräusch weglassen
    return laut >= 4 || lauf.stopp ? { x: x.subarray(Math.min(n, Math.floor(ac.sampleRate * .1))), sr: ac.sampleRate } : null;
  } finally {
    if (strom) strom.getTracks().forEach(t => t.stop());
    if (k) { k.port.onmessage = null; k.disconnect(); q.disconnect(); still?.disconnect(); }
    sitzung("playback");
  }
}
async function sprechen() {
  if (aufnahme) { aufnahme.stopp = true; return; }
  tonAn(); const lauf = aufnahme = {}, w = wort();
  $("erg").hidden = true; tasten(); meld("Mikrofon startet …", "", "");
  try {
    const r = await nimmAuf(lauf);
    if (lauf.ab) return;
    const s = r && silbe(auf16k(r.x, r.sr));
    if (!s) { meld("Keine Silbe erkannt", "Sprich etwas lauter und näher am Mikrofon.", "halb"); return; }
    letzte = ac.createBuffer(1, r.x.length, r.sr);
    let mx = 1e-6; for (const v of r.x) mx = Math.max(mx, Math.abs(v));
    letzte.getChannelData(0).set(r.x.map(v => v / mx * .8));
    if (misst) { proben[pos] = s; meld("Aufgenommen", "Weiter mit der nächsten Silbe oder noch einmal sprechen.", "gut"); }
    else werte(w, s);
  } catch (e) {
    if (lauf.ab) return;
    if (e.name === "NotAllowedError") meld("Kein Zugriff auf das Mikrofon", "In Safari links in der Adresszeile auf das Seitenmenü tippen, dann Website-Einstellungen, Mikrofon: Erlauben.", "schlecht");
    else if (e.name === "NotFoundError" || !navigator.mediaDevices) meld("Kein Mikrofon gefunden", "", "schlecht");
    else meld("Aufnahme fehlgeschlagen", "Bitte noch einmal versuchen. Hilft das nicht: Seite neu laden. (" + (e.message || e.name) + ")", "schlecht");
  } finally { if (aufnahme === lauf) { aufnahme = null; tasten(); } }
}

/* Auswertung */
function werte(w, s) {
  const f = merkmale(s, lage), p = erkenne(f, MODELL), t = w.t, best = p.indexOf(Math.max(...p)) + 1;
  if (p[t - 1] >= .5) meld(`Ton ${t} erkannt`, "", "gut");
  else if (p[t - 1] < .25) meld(`Klingt eher nach Ton ${best}`, `Ton ${t}: ${TIPP[t]}`, "schlecht");
  else { const [a, b] = [0, 1, 2, 3].sort((i, j) => p[j] - p[i]); meld(`Nicht eindeutig, zwischen Ton ${Math.min(a, b) + 1} und Ton ${Math.max(a, b) + 1}`, `Ton ${t}: ${TIPP[t]}`, "halb"); }
  $("proz").innerHTML = p.map((v, i) => `<div class="${i + 1 === t ? "ziel" : ""}">Ton ${i + 1}<b>${Math.round(v * 100)} %</b></div>`).join("");
  zeichne(f.slice(0, 16), w.k); $("erg").hidden = false;
  log.push({ zh: w.zh, py: w.py, t, best, p: p.map(v => Math.round(v * 100)), k: f.slice(0, 16).map(v => +v.toFixed(1)), d: +s.dauer.toFixed(2) });
  if (log.length > 400) log.shift();
  merk("tt-log", log); bilanz();
}
function zeichne(ich, sie) {
  const X = i => 16 + i * 288 / 15, Y = v => 85 - Math.max(-1.9, Math.min(1.9, v)) * 38;
  const pfad = k => k.map((v, i) => (i ? "L" : "M") + X(i).toFixed(1) + " " + Y(v).toFixed(1)).join("");
  $("kurve").innerHTML = [-1.5, -.75, 0, .75, 1.5].map(v => `<path d="M16 ${Y(v)}H304" stroke="#3a332b"/>`).join("")
    + `<path d="${pfad(sie)}" fill="none" stroke="#a89f92" stroke-width="3" stroke-dasharray="7 6" stroke-linejoin="round"/>`
    + `<path d="${pfad(ich)}" fill="none" stroke="#e6b866" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`;
}
function bilanz() {
  $("bilanz").hidden = !log.length || misst; if (!log.length) return;
  $("tab").innerHTML = "<thead><tr><th>Verlangt</th>" + [1, 2, 3, 4].map(t => `<th>gehört ${t}</th>`).join("") + "</tr></thead><tbody>"
    + [1, 2, 3, 4].map(a => `<tr><th>Ton ${a}</th>` + [1, 2, 3, 4].map(b => `<td class="${a === b ? "ok" : ""}">${log.filter(l => l.t === a && l.best === b).length}</td>`).join("") + "</tr>").join("") + "</tbody>";
}
function alsText() {
  const g = log.filter(l => l.t === l.best).length;
  return [`Tontest ${new Date().toLocaleDateString("de-DE")}: ${g} von ${log.length} wie verlangt erkannt`,
    lage ? `Stimmlage ${Math.round(100 * 2 ** (lage.mitte / 12))} Hz, Spanne ${lage.spanne.toFixed(1)} Halbtöne` : "", navigator.userAgent, "",
    ...log.map(l => `${l.zh} ${l.py} | Ton ${l.t} | gehört ${l.best} | ${l.p.join("/")} % | ${l.d} s | ${l.k.join(" ")}`)].join("\n");
}

/* Ablauf */
function meld(a, b, k) { const e = $("meld"); e.className = k; e.innerHTML = "<b></b><span></span>"; e.children[0].textContent = a; e.children[1].textContent = b; }
function tasten() {
  $("mik").textContent = aufnahme ? "Stopp" : "Nachsprechen"; $("mik").classList.toggle("an", !!aufnahme);
  $("hoeren").disabled = !!aufnahme; $("weiter").disabled = !!aufnahme || (misst && !proben[pos]);
}
function zeige() {
  const w = wort(); $("zh").textContent = w.zh; $("py").textContent = `${w.py} · Ton ${w.t}`; $("de").textContent = w.de;
  $("stand").textContent = `${misst ? "Einmessen" : "Üben"} ${pos + 1} von ${folge.length}`;
  $("erg").hidden = true; letzte = null; meld("", "Erst anhören, dann nachsprechen.", ""); tasten();
}
function misch(a) { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
function abbruch() { if (aufnahme) { aufnahme.ab = true; aufnahme = null; } stumm(); }
function beginne(messen) {
  abbruch(); tonAn(); misst = messen; proben = []; folge = messen ? EINMESSEN : misch(UEBEN); pos = 0;
  $("start").hidden = true; $("test").hidden = $("tasten").hidden = false; bilanz(); zeige(); scrollTo(0, 0); hoeren();
}
function weiter() {
  stumm();
  if (pos < folge.length - 1) { pos++; zeige(); hoeren(); return; }
  if (!misst) { beginne(false); return; }
  lage = stimmlage(proben); merk("tt-lage", lage); beginne(false);
  meld("Einmessen fertig", lage.spanne < 2.5 ? "Deine Tonhöhe hat sich dabei wenig bewegt. Übertreibe die Töne ruhig etwas und miss notfalls neu ein." : "Ab jetzt wird dein Ton ausgewertet.", lage.spanne < 2.5 ? "halb" : "gut");
}
$("los").onclick = $("neu").onclick = () => beginne(true);
$("direkt").onclick = () => beginne(false);
$("hoeren").onclick = hoeren; $("mik").onclick = sprechen; $("weiter").onclick = weiter;
$("eigen").onclick = () => { tonAn(); if (letzte && !aufnahme) spiele(letzte); };
$("leer").onclick = () => { log = []; merk("tt-log", log); $("text").hidden = true; bilanz(); };
$("kopie").onclick = async () => {
  const t = alsText();
  try { await navigator.clipboard.writeText(t); $("kopie").textContent = "Kopiert"; setTimeout(() => $("kopie").textContent = "Ergebnisse kopieren", 2000); }
  catch { $("text").hidden = false; $("text").value = t; $("text").select(); }
};
document.addEventListener("visibilitychange", () => { if (document.hidden && aufnahme) { abbruch(); meld("Aufnahme abgebrochen", "", "halb"); tasten(); } });
if (lage) { $("direkt").hidden = false; $("los").textContent = "Neu einmessen"; }
bilanz();

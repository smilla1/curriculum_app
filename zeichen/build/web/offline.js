/* Offline-Nutzung, gemeinsam für Zeichen- und Wortwolken-App. Die Zeile davor (window.OFFLINE) schreibt build/offline.py:
   { app: Name, ton: { Datei ohne .mp3: [Prüfsumme, Bytes] } }. Bilder (Wortwolken) stehen als "b/name" in derselben Liste. Die Prüfsumme steht in der Adresse, deshalb
   lädt ein Update nur geänderte Tondateien neu. */
{
const { app, ton } = window.OFFLINE, namen = Object.keys(ton);
const block = document.getElementById("offline"), teil = k => block.querySelector(".off-" + k);
const mb = n => Math.round(n / 1e6) + " MB", GESAMT = namen.reduce((s, z) => s + ton[z][1], 0);
const adresse = z => (z.startsWith("b/") ? z + ".webp" : "a/" + z + ".mp3") + (ton[z] ? "?v=" + ton[z][0] : "");
const WAS = namen.some(z => z.startsWith("b/")) ? "Ton und Bilder" : "Ton";
window.bildAdresse = name => adresse("b/" + name); // der Service Worker legt geladene Bilder im selben Speicher ab
const oeffne = () => self.caches ? caches.open("ton-" + app).catch(() => null) : Promise.resolve(null);
const merk = {
  get an() { try { return localStorage.getItem("off-" + app) === "1"; } catch { return false; } },
  set an(v) { try { localStorage.setItem("off-" + app, v ? "1" : "0"); } catch {} }
};

/* Tondatei als ArrayBuffer: vom Gerät, sonst aus dem Netz (und dann gleich behalten) */
window.tonDatei = async z => {
  const c = await oeffne(), da = c && await c.match(adresse(z));
  if (da) return da.arrayBuffer();
  const r = await fetch(adresse(z));
  if (!r.ok) throw new Error("HTTP " + r.status);
  if (c) c.put(adresse(z), r.clone()).catch(() => {});
  return r.arrayBuffer();
};

let laeuft = false, halt = null, versuche = 0;
async function fehlende() { // räumt nebenbei veraltete Fassungen weg
  const c = await oeffne(); if (!c) throw new Error("kein Speicher");
  const soll = new Map(namen.map(z => [new URL(adresse(z), location.href).href, z]));
  for (const k of await c.keys()) if (!soll.delete(k.url)) await c.delete(k);
  return [...soll.values()];
}
function zeige(text, knopf, fertig = null) {
  teil("text").textContent = text;
  teil("knopf").hidden = !knopf; teil("knopf").textContent = knopf || "";
  teil("balken").hidden = fertig === null; teil("balken").firstChild.style.width = (fertig || 0) * 100 + "%";
}
async function stand() {
  const rest = await fehlende();
  block.classList.toggle("da", !rest.length);
  if (!rest.length) zeige("Bereit. Alles liegt auf diesem Gerät, auch " + (WAS === "Ton" ? "der Ton" : WAS) + " (" + mb(GESAMT) + ").");
  else zeige("Lesen geht schon ohne Netz. Für " + (app === "wolken" ? "Vorlesen, Trainer, Bilder und Hörmodus" : "Vorlesen und Trainer") + " einmal " + (WAS === "Ton" ? "den Ton" : WAS) + " laden, am besten im WLAN.",
    WAS + " laden · " + mb(rest.reduce((s, z) => s + ton[z][1], 0)));
  return rest;
}
async function lade() {
  if (laeuft) return;
  laeuft = true; halt = new AbortController();
  const { signal } = halt;
  let fehler = null, wach = null;
  try { wach = await navigator.wakeLock.request("screen"); } catch {}
  try {
    const c = await oeffne(), rest = await fehlende();
    let n = namen.length - rest.length;
    const melde = () => zeige(`Lädt … ${n} von ${namen.length} Dateien. App bitte offen lassen.`, "Anhalten", n / namen.length);
    melde();
    const reihe = async () => {
      for (let z; !signal.aborted && (z = rest.shift());) {
        const r = await fetch(adresse(z), { signal });
        if (!r.ok) throw new Error("HTTP " + r.status);
        await c.put(adresse(z), r);
        n++; versuche = 0; melde();
      }
    };
    await Promise.all([1, 2, 3, 4].map(() => reihe().catch(e => { fehler = fehler || e; halt.abort(); })));
  } catch (e) { fehler = e; }
  if (wach) wach.release().catch(() => {});
  laeuft = false;
  const rest = await stand().catch(() => namen);
  if (!rest.length || !merk.an) return;
  if (fehler && fehler.name === "QuotaExceededError") { merk.an = false; zeige("Auf dem Gerät ist zu wenig Speicher frei.", "Nochmal versuchen"); return; }
  zeige("Unterbrochen. Lädt weiter, sobald wieder Netz da ist.", "Weiter laden", 1 - rest.length / namen.length);
  if (navigator.onLine && versuche++ < 4) setTimeout(weiter, 3000);
}
function weiter() { if (merk.an && !laeuft && !document.hidden && navigator.onLine) fehlende().then(r => r.length && lade()).catch(() => {}); }

teil("knopf").addEventListener("click", () => {
  if (laeuft) { merk.an = false; halt.abort(); return; }
  merk.an = true; versuche = 0;
  if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});
  lade();
});
if (navigator.standalone === false) teil("ios").hidden = false; // iPhone/iPad im Safari-Tab statt als App

if ("serviceWorker" in navigator) {
  const sw = navigator.serviceWorker, meiner = new URL("sw.js", location.href).href;
  const vorher = sw.controller && sw.controller.scriptURL === meiner;
  sw.addEventListener("controllerchange", () => { // neue Fassung geladen: nur auf der Startseite sofort zeigen
    if (vorher && /^#?(start)?$/.test(location.hash) && !document.getElementById("suche").value) location.reload();
  });
  sw.register("sw.js").then(async reg => {
    addEventListener("online", weiter);
    document.addEventListener("visibilitychange", () => { if (!document.hidden) { weiter(); reg.update().catch(() => {}); } });
    await sw.ready;
    await stand();
    block.hidden = false;
    weiter();
  }).catch(() => {}); // z. B. im Artifact-Viewer nicht erlaubt: Block bleibt verborgen
}
}

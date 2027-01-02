/* Offline-Nutzung, gemeinsam für Zeichen- und Wortwolken-App. Die Zeile davor (window.OFFLINE) schreibt build/offline.py:
   { app: Name, ton: { Datei ohne .mp3: [Prüfsumme, Bytes] } }. Bilder (Wortwolken) stehen als "b/name" in derselben Liste, die der Insel als "i/…" (liegen in ../yunkai/insel/). Die Prüfsumme steht in der Adresse, deshalb
   lädt ein Update nur geänderte Tondateien neu. */
{
const { app, ton } = window.OFFLINE, namen = Object.keys(ton).filter(window.BRAUCHT || (() => true)); // BRAUCHT: nur Dateien dieser Sprachfassung
const SPRACHE = document.documentElement.lang, L = (de, zh, en) => ({ "zh-CN": zh, en })[SPRACHE] || de; // Wortwolken: en.html ist chinesisch, english.html englisch
const block = document.getElementById("offline"), teil = k => block.querySelector(".off-" + k);
const mb = n => Math.round(n / 1e6) + " MB", GESAMT = namen.reduce((s, z) => s + ton[z][1], 0);
const adresse = z => z.startsWith("i/") ? "../yunkai/insel/" + z.slice(2) : (z.startsWith("b/") ? z + ".webp" : "a/" + z + ".mp3") + (ton[z] ? "?v=" + ton[z][0] : "");
const WAS = namen.some(z => z.startsWith("b/")) ? L("Ton und Bilder", "发音和图片", "audio and images") : L("Ton", "发音", "audio"), NUR_TON = !namen.some(z => z.startsWith("b/"));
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
  const gueltig = new Set(Object.keys(ton).map(z => new URL(adresse(z), location.href).href)); // auch die der anderen Sprache behalten
  for (const k of await c.keys()) if (!soll.delete(k.url) && !gueltig.has(k.url)) await c.delete(k);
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
  if (!rest.length) zeige(L("Bereit. Alles liegt auf diesem Gerät, auch " + (NUR_TON ? "der Ton" : WAS), "准备好了。全部内容已保存在这台设备上，包括" + WAS, "Ready. Everything is on this device, including " + WAS) + " (" + mb(GESAMT) + ").");
  else zeige(L("Lesen geht schon ohne Netz. Für " + (app === "wolken" ? "Vorlesen, Trainer, Bilder und Hörmodus" : "Vorlesen und Trainer") + " einmal " + (NUR_TON ? "den Ton" : WAS) + " laden, am besten im WLAN.",
      "没有网络也可以阅读。想离线听发音、练习和看图片，请先下载一次" + WAS + "，建议使用 Wi-Fi。", "Reading already works offline. For " + (app === "wolken" ? "playback, trainer, pictures and listening mode" : "playback and the trainer") + ", download the " + WAS + " once, ideally over Wi-Fi."),
    L(WAS + " laden", "下载" + WAS, "Download " + WAS) + " · " + mb(rest.reduce((s, z) => s + ton[z][1], 0)));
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
    const melde = () => zeige(L(`Lädt … ${n} von ${namen.length} Dateien. App bitte offen lassen.`, `正在下载…… ${n}/${namen.length} 个文件，请不要关闭应用。`, `Downloading … ${n} of ${namen.length} files. Please keep the app open.`), L("Anhalten", "暂停", "Stop"), n / namen.length);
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
  if (fehler && fehler.name === "QuotaExceededError") { merk.an = false; zeige(L("Auf dem Gerät ist zu wenig Speicher frei.", "设备存储空间不足。", "Not enough free space on this device."), L("Nochmal versuchen", "重试", "Try again")); return; }
  zeige(L("Unterbrochen. Lädt weiter, sobald wieder Netz da ist.", "下载中断，恢复网络后会继续。", "Interrupted. The download continues once you are back online."), L("Weiter laden", "继续下载", "Continue"), 1 - rest.length / namen.length);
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

#!/usr/bin/env node
/* Bilder für Bildabfrage und Mosaik: liest src/bilder.txt, schreibt ../b/<codepunkte>.webp (512 px).
   Nur nötig, wenn in src/bilder.txt ein neues Bild dazukommt; vorhandene Dateien bleiben unverändert.

   npm pack @iconify-json/fluent-emoji @lobehub/fluent-emoji-3d @iconify-json/noto   (alle entpacken)
   node bilder.js ORDNER-FLUENT ORDNER-LOBEHUB ORDNER-NOTO                           (braucht playwright)
   Vektorfassung aus dem ersten Paket; was dort fehlt (z. B. Flaggen), kommt als 256-px-Bild aus dem zweiten.
   Aus dem dritten wird nur die Namensliste gebraucht (Codepunkt → Name).
   Dunkle Motive landen in src/bilder_hell.txt und bekommen in der App eine helle Karte. */
const fs = require("fs"), path = require("path"), { chromium } = require("playwright");
const [iconify, lobe, noto] = process.argv.slice(2);
if (!noto) { console.error("Aufruf: node bilder.js ORDNER-FLUENT ORDNER-LOBEHUB ORDNER-NOTO"); process.exit(1); }
const ziel = path.join(__dirname, "..", "b"), G = 512;
const code = e => [...e].map(c => c.codePointAt(0).toString(16).padStart(4, "0")).filter(c => c !== "fe0f").join("-");
const EIGEN = { grau: ["26aa", "#8a8a8a"], rosa: ["26aa", "#ff8fc0"] }; // eingefärbter weißer Kreis

const satz = JSON.parse(fs.readFileSync(path.join(iconify, "icons.json"))), zeichen = {};
for (const [k, n] of Object.entries(JSON.parse(fs.readFileSync(path.join(noto, "chars.json"))))) zeichen[k.replace(/-fe0f/g, "")] = n;
const raster = {};
for (const f of fs.readdirSync(path.join(lobe, "assets"))) raster[f.slice(0, -5).replace(/-fe0f/g, "")] = f;
function quelle(c) {
  let n = zeichen[c]; if (n && !satz.icons[n]) n = (satz.aliases[n] || {}).parent;
  const i = n && satz.icons[n];
  if (i) {
    const b = i.width || satz.width || 32, h = i.height || satz.height || 32;
    return "data:image/svg+xml;base64," + Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${G}" height="${G}" viewBox="0 0 ${b} ${h}">${i.body}</svg>`).toString("base64");
  }
  if (!raster[c]) throw new Error("Kein Bild für " + c);
  console.log("nur 256 px:", c);
  return "data:image/webp;base64," + fs.readFileSync(path.join(lobe, "assets", raster[c])).toString("base64");
}

(async () => {
  const soll = new Set();
  for (const z of fs.readFileSync(path.join(__dirname, "src", "bilder.txt"), "utf8").split("\n")) {
    if (!z.trim() || z.startsWith("#")) continue;
    for (const t of z.replace(/^g:/, "").trim().split(/\s+/)) { const e = t.replace(/^[^=~]*[=~]/, ""); if (e === "3d") continue; soll.add(EIGEN[e] ? e : code(e)); }
  }
  fs.mkdirSync(ziel, { recursive: true });
  for (const f of fs.readdirSync(ziel)) if (f.endsWith(".webp") && !f.startsWith("s-") && !soll.has(f.slice(0, -5))) fs.unlinkSync(path.join(ziel, f));
  const b = await chromium.launch(), p = await b.newPage(), dunkel = [];
  for (const c of soll) {
    const datei = path.join(ziel, c + ".webp");
    const [q, farbe] = EIGEN[c] || [c, null];
    if (!fs.existsSync(datei)) {
    const url = await p.evaluate(async ([src, farbe, G]) => {
      const i = new Image(); i.src = src; await i.decode();
      const k = document.createElement("canvas"); k.width = k.height = G; const x = k.getContext("2d");
      x.imageSmoothingQuality = "high"; x.drawImage(i, 0, 0, G, G);
      if (farbe) { x.globalCompositeOperation = "multiply"; x.fillStyle = farbe; x.fillRect(0, 0, G, G); x.globalCompositeOperation = "destination-in"; x.drawImage(i, 0, 0, G, G); }
      return k.toDataURL("image/webp", .8);
    }, [quelle(q), farbe, G]);
    fs.writeFileSync(datei, Buffer.from(url.split(",")[1], "base64"));
    }
    const hell = await p.evaluate(async src => { // mittlere Helligkeit der deckenden Bildpunkte, 0 bis 255
      const i = new Image(); i.src = src; await i.decode();
      const k = document.createElement("canvas"); k.width = k.height = 64; const x = k.getContext("2d"); x.drawImage(i, 0, 0, 64, 64);
      const d = x.getImageData(0, 0, 64, 64).data; let s = 0, n = 0;
      for (let j = 0; j < d.length; j += 4) if (d[j + 3] > 128) { s += .3 * d[j] + .59 * d[j + 1] + .11 * d[j + 2]; n++; }
      return s / n;
    }, "data:image/webp;base64," + fs.readFileSync(datei).toString("base64"));
    if (hell < 75) dunkel.push(c);
  }
  await b.close();
  fs.writeFileSync(path.join(__dirname, "src", "bilder_hell.txt"), dunkel.sort().join("\n") + "\n");
  console.log(soll.size, "Bilder in", ziel);
})();

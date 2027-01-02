/* Wolkeninsel der Wortwolken: stellt welt.js aus Yúnkāi das bereit, was dort app.js liefert. Läuft in einem Rahmen über der App,
   Daten und Ton kommen von dort (INSELBRUECKE in app.js). Ohne AudioContext: Web Audio macht die App auf dem iPhone stumm. */
"use strict";
let W = null; try { W = parent !== window && parent.INSELBRUECKE; } catch {}
if (!W) location.replace("../wolken/#insel");
const EINST = W ? W.daten() : { sprache: "de", themen: [], neu: [], rand: [0, 0] };
const $ = (s, w = document) => w.querySelector(s), app = $("#app"), blatt = $("#blatt"), E = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`), warte = ms => new Promise(r => setTimeout(r, ms));
document.documentElement.lang = EINST.sprache; document.documentElement.dataset.schrift = EINST.schrift || "klar"; document.body.classList.toggle("en", EINST.sprache === "zh-CN");
EINST.rand.forEach((n, i) => document.documentElement.style.setProperty(i ? "--u" : "--o", n + "px"));

const woerter = n => n === 1 ? "1 Wort" : n + " Wörter", words = n => n === 1 ? "1 word" : n + " words";
const L = {
  de: { zurueck: "Zurück", zu: "Schließen", hoer: "Anhören", weiter: "Weiter", sHin: "Zur Wolke", inselL: "Alle Wolken", inselU: (a, b) => `${a} von ${b} Inselteilen`, inselMehr: "Nächster Satz",
    inselLeer: "Sobald du alle Wörter einer Wolke weißt, steigt hier dein erstes Inselteil auf.", inselHin: "Für jede Wolke, die du ganz weißt, kommt ein Teil dazu.", inselVoll: "Deine Insel ist vollständig.",
    inselNah: (t, n) => `${t}: noch ${woerter(n)}`, inselNeu: t => `${t} geschafft!`, inselNeuU: "Ein neues Teil deiner Insel.", inselDa: "geschafft", inselFehlt: n => `noch ${woerter(n)}` },
  en: { zurueck: "Back", zu: "Close", hoer: "Listen", weiter: "Continue", sHin: "To the cloud", inselL: "All clouds", inselU: (a, b) => `${a} of ${b} island pieces`, inselMehr: "Next sentence",
    inselLeer: "Once you know every word of a cloud, your first piece of island will rise here.", inselHin: "Every cloud you know completely adds a piece.", inselVoll: "Your island is complete.",
    inselNah: (t, n) => `${t}: ${words(n)} to go`, inselNeu: t => `${t} done!`, inselNeuU: "A new piece of your island.", inselDa: "done", inselFehlt: n => `${words(n)} to go` },
  "zh-CN": { zurueck: "返回", zu: "关闭", hoer: "播放", weiter: "继续", sHin: "去词云", inselL: "所有词云", inselU: (a, b) => `岛屿 ${a}/${b} 块`, inselMehr: "下一句",
    inselLeer: "掌握一个词云里的全部单词，你的第一块岛屿就会在这里升起。", inselHin: "每掌握一个完整的词云，就会多一块岛屿。", inselVoll: "你的岛屿已经完整了。",
    inselNah: (t, n) => `${t}：还差 ${n} 个单词`, inselNeu: t => `“${t}”完成了！`, inselNeuU: "你的岛屿多了一块。", inselDa: "已完成", inselFehlt: n => `还差 ${n} 个单词` }
}[EINST.sprache];
const I = { zurueck: '<svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>', x: '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>', liste: '<svg viewBox="0 0 24 24"><path d="M5 7h14M5 12h14M5 17h14"/></svg>',
  laut: '<svg viewBox="0 0 24 24"><path d="M4 9.5v5h3.5L12 18V6L7.5 9.5zM15.5 9a4.5 4.5 0 010 6M18 6.5a8 8 0 010 11"/></svg>' };

/* Lernstand: welt.js zählt Wörter in st.w. Ein einmal verdientes Teil zählt als ganz gelernt, auch wenn ein Wort wieder unsicher ist. */
const SAETZE = {}, st = { w: {}, lang: "de", dauer: 0, eigen: "-" }, sichere = () => {};
const THEMEN = EINST.themen.map(t => ({ ...t, w: Array.from({ length: t.n }, (_, i) => {
  const k = t.id + i, s = t.saetze[i]; if (t.da || i < t.ok) st.w[k] = 1; if (s) SAETZE[s[0]] = [s[1], s[2], s[3]];
  return { k, s: s && s[0] }; }) }));
const tname = t => t.de, MENGE = [0], waehle = (n, id) => id, spiele = r => W.wolke(r.woerter), gehe = () => {}, glocke = () => {}, regnen = () => {};
const sprich = ref => W.sprich(ref), still = () => W.still(), sprecher = { get paused() { return !W.redet(); }, ended: false };
const an = (w, s, f) => { const e = $(s, w); if (e) e.addEventListener("click", f); };
function seite(klasse, html) { still(); if (window.LEBEN && LEBEN.gl) Himmel.abstand = 62; app.innerHTML = `<div class="seite ${klasse}">${html}</div>`; return app.firstChild; }
app.addEventListener("click", e => { if (e.target.closest("[data-zurueck]")) W.zu(); });

/* Liste aller Wolken */
let vorher = null;
function blattZu() { blatt.hidden = true; blatt.innerHTML = ""; app.inert = false; if (vorher && vorher.isConnected) vorher.focus({ preventScroll: true }); }
function themenBlatt(f) {
  let bereich = ""; vorher = document.activeElement;
  blatt.innerHTML = `<div class="blatt"><div class="kopf"><h3>${L.inselL}</h3><button class="rund" id="bzu" aria-label="${L.zu}">${I.x}</button></div><div class="liste">${THEMEN.map(t => { const h = t.b !== bereich ? `<h4>${E(t.b)}</h4>` : ""; bereich = t.b;
    return `${h}<button data-t="${t.id}"${t.da ? "" : ' class="fehlt"'}><i style="background-image:url(${E(t.bild)})"></i><span>${E(t.de)}</span><small>${t.da ? L.inselDa : t.ok + "/" + t.n}</small></button>`; }).join("")}</div></div>`;
  blatt.hidden = false; app.inert = true; $("#bzu").onclick = blattZu; $("#bzu").focus({ preventScroll: true });
  blatt.querySelectorAll("[data-t]").forEach(k => k.onclick = () => { blattZu(); f(k.dataset.t); });
}
blatt.addEventListener("click", e => { if (e.target === blatt) blattZu(); });
addEventListener("keydown", e => { if (e.key === "Escape") blatt.hidden ? W && W.zu() : blattZu(); });
function inselStart() { if (W) inselSeite(THEMEN.filter(t => EINST.neu.includes(t.id)), EINST.neu.length ? () => inselSeite() : null); }

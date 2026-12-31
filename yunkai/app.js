/* 云开 · Yúnkāi. Eine Runde: treffen (Töne nachwischen), hören (Wort in der Wolke finden), Wind (Töne aus dem Kopf wischen). */
"use strict";
const $ = (s, w = document) => w.querySelector(s), app = $("#app"), blatt = $("#blatt");
const E = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const warte = ms => new Promise(r => setTimeout(r, ms));
const misch = (a, zufall = Math.random) => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(zufall() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

/* ---------- Daten und Lernstand ---------- */
const WORT = new Map(), THEMA = new Map();
THEMEN.forEach(t => {
  THEMA.set(t.id, t);
  t.w = t.w.map(([k, z, p, n, de, en, h, i, ie, s]) => { const w = { k, z, p: p.split(" "), n: [...n].map(Number), de, en, h, i, ie: ie || i, s, t }; WORT.set(k, w); return w; });
});
const ALLE = [...WORT.values()], SPEICHER = "yk-stand";
let st = { lang: (navigator.language || "de").startsWith("de") ? "de" : "en", ton: true, musik: true, klang: "schalen", schrift: "hand", tippen: false, stufe: 1, dauer: 1, thema: "", w: {}, daily: {}, runden: 0, wische: 0, klar: 0 };
try { Object.assign(st, JSON.parse(localStorage.getItem(SPEICHER)) || {}); } catch {}
if (!st.schalen) { st.schalen = 1; if (st.klang === "saiten") st.klang = "schalen"; } // 31.12.2026: Klangschalen sind der neue Standard, einmalig auch für gespeicherte Stände
const VORSCHAU = new URLSearchParams(location.search).has("vorschau"); // ?vorschau zeigt Insel und Sternbild, als wäre alles gelernt; gespeichert wird dabei nichts
if (VORSCHAU) { ALLE.forEach(w => { st.w[w.k] = [3, 99999]; }); st.eigen = ""; }
const sichere = () => { if (!VORSCHAU) try { localStorage.setItem(SPEICHER, JSON.stringify(st)); } catch {} };
const heute = () => { const d = new Date(); return Math.floor((d - d.getTimezoneOffset() * 6e4) / 864e5); };
const TAG1 = Date.UTC(2026, 11, 31) / 864e5, tagNr = () => Math.max(1, heute() - TAG1 + 1);
const PAUSE = [1, 1, 2, 4, 8, 16, 35, 90];
const faellige = () => ALLE.filter(w => st.w[w.k] && st.w[w.k][1] <= heute());
function merke(w, fehler) { // Fehler werfen nie auf null zurück
  const alt = st.w[w.k], h = heute(); let b = alt ? alt[0] : 1;
  if (alt) { if (fehler > 2) b = Math.max(1, b - 2); else if (!fehler && alt[1] <= h) b = Math.min(PAUSE.length - 1, b + 1); else if (alt[1] > h) { sichere(); return; } }
  st.w[w.k] = [b, h + PAUSE[b]]; sichere();
}

/* ---------- Texte ---------- */
const DE = {
  neuH: "Kopf voll?", neuU: "Wisch die Wolken weg. Jede Handbewegung ist ein chinesischer Ton, und nach drei Minuten ist der Himmel frei.",
  wolkig: "Es zieht zu.", wolkigU: n => n === 1 ? "Ein Wort will wieder zu dir." : `${n} Wörter wollen wieder zu dir.`, klar: "Klarer Himmel.", klarU: "Heute ist alles gesagt. Neue Wolken gibt es trotzdem immer.", bereit: "Zeit für frische Luft.", bereitU: "Nichts ist fällig. Hol dir ein paar neue Wörter.",
  los: "Himmel frei machen", min: ["1 Min.", "3 Min.", "6 Min."], thema: "Thema", stufe: "Stufe", ueber: "Überraschung", stufen: ["", "HSK 1", "bis HSK 2", "bis HSK 3", "bis HSK 4", "bis HSK 5", "bis HSK 6", "alles"],
  daily: "Himmel des Tages", dailyU: n => `Nr. ${n}, für alle gleich`, dailyF: "heute geschafft", post: "Wolkenpost", postU: "Nachricht unter Wolken", sterne: "Sternenhimmel", sterneU: (a, b) => `${a} von ${b} Sternen`,
  ein: "Einatmen", aus: "Ausatmen", tippW: "Tippen zum Überspringen",
  tonname: ["", "Hoch und gerade. Wisch waagrecht.", "Steigt an. Wisch nach oben.", "Tief, dann hoch. Wisch ein Tal.", "Fällt. Wisch nach unten.", "Kurz und leicht. Nur antippen."],
  war: ["", "Das ist der 1. Ton: gerade.", "Das ist der 2. Ton: nach oben.", "Das ist der 3. Ton: ein Tal.", "Das ist der 4. Ton: nach unten.", "Das ist der leichte Ton: nur antippen."],
  finde: "Welches Wort ist das?", kopfW: "Wisch die Töne aus dem Kopf.", nochmal: "Noch einmal hören", raus: "Runde verlassen", weiter: "Weiter",
  frei: z => `Kopf frei in ${z}.`, neueS: n => n === 1 ? "Ein neuer Stern" : `${n} neue Sterne`, keineS: "Deine Sterne leuchten wieder", imBild: (a, b, t) => `${a} von ${b} im Sternbild ${t}`,
  teile: "Meinen Himmel teilen", schick: "Wolke senden", noch: "Noch eine", fertig: "Fertig", dailyT: "Ergebnis teilen", morgen: "Morgen zieht ein neuer Himmel auf.",
  teilT: z => `Kopf frei in ${z}. Ich habe gerade meinen Himmel leer gewischt, mit chinesischen Tönen:`, dailyText: (n, r, z) => `云开 Nr. ${n}\n${r}\n${z}`,
  kopiert: "Kopiert. Jetzt irgendwo einfügen.", bildDa: "Bild gespeichert, Text kopiert.", geht: "Teilen hat nicht geklappt.",
  pH: "Versteck eine Nachricht unter Wolken", pU: "Wer sie lesen will, muss den Himmel frei wischen und lernt dabei fünf Wörter. Ganz ohne Konto.", pText: "Deine Nachricht", pBsp: "Prüfung vorbei! Um acht Hotpot bei mir?", pName: "Dein Name (freiwillig)", pW: "Diese fünf Wörter liegen darüber", pNeu: "Andere Wörter", pLos: "Link teilen", pProbe: "Selbst ausprobieren", pLeer: "Schreib erst eine Nachricht.", pPriv: "Die Nachricht steckt nur im Link selbst. Wer den Link hat, kann sie lesen.", pTeil: "Ich habe dir etwas unter die Wolken gelegt:",
  bH: n => n ? `${n} hat dir etwas unter die Wolken gelegt.` : "Jemand hat dir etwas unter die Wolken gelegt.", bU: "Wisch den Himmel frei, dann kannst du es lesen. Fünf chinesische Wörter, etwa zwei Minuten, keine Vorkenntnisse.", bLos: "Wolken wegwischen", bVon: n => n ? `Von ${n}` : "Deine Nachricht", bAnt: "Mit einer Wolke antworten", bMehr: "Meinen Himmel ansehen", bKaputt: "Dieser Link ist unvollständig. Lass ihn dir noch einmal schicken.",
  sU: "Jedes Wort ist ein Stern, jedes Thema ein Zeichen.", sLeer: "Mach deinen ersten Himmel frei, dann gehen hier Sterne auf.", sListe: "Alle Sternbilder", sHin: "Hier üben", einst: "Einstellungen", sprache: "Sprache", ton: "Ton und Klang", an: "an", aus2: "aus", musik: "Klang im Hintergrund", klaenge: { schalen: "Klangschalen", saiten: "Gezupfte Saiten", natur: "Bach und Vögel", "": "Aus" }, schrift: "Chinesische Schrift", schriften: { hand: "Handschrift", notiz: "Schnell notiert", klar: "Druckschrift" }, leicht: "Kurz und leicht. Tipp irgendwo unter das Bild.", hoerB: w => `${w}, noch einmal anhören`, tippen: "Töne mit Tasten statt Wischen", offline: "Für unterwegs laden", offU: "alle Wörter und Bilder, etwa 40 MB", offL: (a, b) => `${a} von ${b} geladen`, offF: "Alles geladen, läuft jetzt ohne Netz.", offX: "Nicht alles geladen. Später noch einmal antippen.",
  insel: "Deine Insel", inselK: (a, b) => `${a} von ${b} Teilen`, inselU: (a, b) => `${a} von ${b} Inselteilen`, inselL: "Alle Wolken", inselLeer: "Lerne alle Wörter einer Wolke, dann steigt hier dein erstes Stück Insel auf.", inselMehr: "Nächster Satz", inselHin: "Jede gelöste Wolke wird ein Stück Insel.", inselVoll: "Deine Insel ist vollständig.", inselNah: (t, n) => `${t}: noch ${n} ${n === 1 ? "Wort" : "Wörter"}`, inselNeu: t => `${t} gelöst!`, inselNeuU: "Ein neues Stück deiner Insel.", inselDa: "gelöst", inselFehlt: n => `noch ${n} ${n === 1 ? "Wort" : "Wörter"}`,
  eigenWahl: "Dein Sternbild wählen", eigenZeig: "Dein Sternbild ansehen", eigenH: "Alle Wolken sind gelöst. Der Himmel gehört dir.", eigenU: n => `${n} Sterne warten. Welches Zeichen sollen sie bilden? Vielleicht dein Name oder ein Wort, das dir etwas bedeutet.`, eigenE: "Ein bis drei chinesische Zeichen", eigenOk: "Sterne losschicken", eigenLang: "Bitte ein bis drei Zeichen eingeben.", eigenFehlt: z => `Dafür kenne ich die Striche nicht: ${z}`, eigenNetz: "Dafür braucht die App einmal eine Verbindung.", eigenDa: "Dein Sternbild", eigenDaU: n => `${n} Wörter, von dir gelernt. Es bleibt für immer in der Mitte.`, eigenAnders: "Anderes Zeichen", eigenTeil: "Bild teilen", eigenText: n => `Mein Sternbild aus ${n} chinesischen Wörtern, die ich gelernt habe.`,
  recht: "Die Stimme ist computererzeugt (KI, Microsoft Azure). Zeichenstriche der Sternbilder: Make Me a Hanzi / hanzi-writer-data, Arphic Public License. Schriften: Source Han Sans, LXGW WenKai GB, Long Cang (alle OFL). Bilder wie in der Wortwolken-App.", zu: "Schließen", zurueck: "Zurück", hoer: "Anhören", bild: "Woran denkst du bei diesem Bild?" };
const EN = {
  neuH: "Head full?", neuU: "Swipe the clouds away. Every stroke of your hand is a Chinese tone, and in three minutes the sky is clear.",
  wolkig: "Clouds moving in.", wolkigU: n => n === 1 ? "One word wants to come back to you." : `${n} words want to come back to you.`, klar: "Clear sky.", klarU: "You're done for today. There are always more clouds if you want them.", bereit: "Time for fresh air.", bereitU: "Nothing is due. Pick up a few new words.",
  los: "Clear my sky", min: ["1 min", "3 min", "6 min"], thema: "Topic", stufe: "Level", ueber: "Surprise me", stufen: ["", "HSK 1", "up to HSK 2", "up to HSK 3", "up to HSK 4", "up to HSK 5", "up to HSK 6", "everything"],
  daily: "Sky of the day", dailyU: n => `No. ${n}, same for everyone`, dailyF: "done for today", post: "Cloud mail", postU: "a message under clouds", sterne: "Night sky", sterneU: (a, b) => `${a} of ${b} stars`,
  ein: "Breathe in", aus: "Breathe out", tippW: "Tap to skip",
  tonname: ["", "High and level. Swipe straight across.", "Rising. Swipe upwards.", "Low, then up. Swipe a valley.", "Falling. Swipe downwards.", "Short and light. Just tap."],
  war: ["", "That's tone 1: level.", "That's tone 2: upwards.", "That's tone 3: a valley.", "That's tone 4: downwards.", "That's the light tone: just tap."],
  finde: "Which word is this?", kopfW: "Swipe the tones from memory.", nochmal: "Hear it again", raus: "Leave this round", weiter: "Next",
  frei: z => `Head clear in ${z}.`, neueS: n => n === 1 ? "One new star" : `${n} new stars`, keineS: "Your stars are shining again", imBild: (a, b, t) => `${a} of ${b} in the constellation ${t}`,
  teile: "Share my sky", schick: "Send a cloud", noch: "One more", fertig: "Done", dailyT: "Share result", morgen: "A new sky comes in tomorrow.",
  teilT: z => `Head clear in ${z}. I just swiped my sky empty using Chinese tones:`, dailyText: (n, r, z) => `云开 No. ${n}\n${r}\n${z}`,
  kopiert: "Copied. Paste it anywhere.", bildDa: "Image saved, text copied.", geht: "Sharing didn't work.",
  pH: "Hide a message under clouds", pU: "To read it, your friend has to swipe the sky clear and learns five words on the way. No account needed.", pText: "Your message", pBsp: "Exam's over! Hotpot at mine at eight?", pName: "Your name (optional)", pW: "These five words cover it", pNeu: "Other words", pLos: "Share link", pProbe: "Try it yourself", pLeer: "Write a message first.", pPriv: "The message lives only in the link itself. Anyone with the link can read it.", pTeil: "I left something under the clouds for you:",
  bH: n => n ? `${n} left something under the clouds for you.` : "Someone left something under the clouds for you.", bU: "Swipe the sky clear to read it. Five Chinese words, about two minutes, no experience needed.", bLos: "Swipe the clouds away", bVon: n => n ? `From ${n}` : "Your message", bAnt: "Reply with a cloud", bMehr: "See my sky", bKaputt: "This link is incomplete. Ask your friend to send it again.",
  sU: "Every word is a star, every topic a character.", sLeer: "Clear your first sky and stars will rise here.", sListe: "All constellations", sHin: "Practice here", einst: "Settings", sprache: "Language", ton: "Sound", an: "on", aus2: "off", musik: "Background sound", klaenge: { schalen: "Singing bowls", saiten: "Plucked strings", natur: "Stream and birds", "": "Off" }, schrift: "Chinese font", schriften: { hand: "Handwriting", notiz: "Quick notes", klar: "Printed" }, leicht: "Short and light. Tap anywhere below the picture.", hoerB: w => `${w}, hear it again`, tippen: "Use keys instead of swiping", offline: "Load for offline use", offU: "all words and pictures, about 40 MB", offL: (a, b) => `${a} of ${b} loaded`, offF: "All loaded, works without a connection now.", offX: "Not everything loaded. Tap again later.",
  insel: "Your island", inselK: (a, b) => `${a} of ${b} pieces`, inselU: (a, b) => `${a} of ${b} island pieces`, inselL: "All clouds", inselLeer: "Learn every word of a cloud and your first piece of island will rise here.", inselMehr: "Next sentence", inselHin: "Every solved cloud becomes a piece of island.", inselVoll: "Your island is complete.", inselNah: (t, n) => `${t}: ${n} ${n === 1 ? "word" : "words"} to go`, inselNeu: t => `${t} solved!`, inselNeuU: "A new piece of your island.", inselDa: "solved", inselFehlt: n => `${n} ${n === 1 ? "word" : "words"} to go`,
  eigenWahl: "Choose your constellation", eigenZeig: "See your constellation", eigenH: "Every cloud is solved. The sky is yours.", eigenU: n => `${n} stars are waiting. Which character should they form? Maybe your name, or a word that means something to you.`, eigenE: "One to three Chinese characters", eigenOk: "Send the stars", eigenLang: "Please enter one to three characters.", eigenFehlt: z => `I don't know the strokes for: ${z}`, eigenNetz: "The app needs a connection once for this.", eigenDa: "Your constellation", eigenDaU: n => `${n} words, learned by you. It stays in the centre forever.`, eigenAnders: "Another character", eigenTeil: "Share picture", eigenText: n => `My constellation made of ${n} Chinese words I have learned.`,
  recht: "The voice is computer-generated (AI, Microsoft Azure). Strokes of the constellations: Make Me a Hanzi / hanzi-writer-data, Arphic Public License. Fonts: Source Han Sans, LXGW WenKai GB, Long Cang (all OFL). Pictures as in the Word Clouds app.", zu: "Close", zurueck: "Back", hoer: "Listen", bild: "What does this picture make you think of?" };
let L = st.lang === "de" ? DE : EN;
const setzeSchrift = () => { if (!L.schriften[st.schrift]) st.schrift = "hand"; document.documentElement.dataset.schrift = st.schrift; }; setzeSchrift();
const zhSchrift = () => ({ hand: "Hand, SHS", notiz: "Notiz, SHS", klar: "SHS" })[st.schrift]; // für Texte auf Zeichenflächen
const sinn = w => w[st.lang], tname = t => t[st.lang], bildUrl = w => `../wolken/b/${st.lang === "de" ? w.i : w.ie}.webp`;

const I = {
  zurueck: '<svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg>', x: '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>',
  laut: '<svg viewBox="0 0 24 24"><path d="M4 9.5v5h3.5L12 18V6L7.5 9.5zM15.5 9a4.5 4.5 0 010 6M18 6.500a8 8 0 010 11"/></svg>', stumm: '<svg viewBox="0 0 24 24"><path d="M4 9.500v5h3.5L12 18V6L7.500 9.500zM16 9.500l5 5M21 9.500l-5 5"/></svg>',
  regler: '<svg viewBox="0 0 24 24"><path d="M4 8h9M19 8h1M4 16h2M12 16h8"/><circle cx="16" cy="8" r="2.500"/><circle cx="9" cy="16" r="2.500"/></svg>', liste: '<svg viewBox="0 0 24 24"><path d="M5 7h14M5 12h14M5 17h14"/></svg>',
  insel: '<svg viewBox="0 0 24 24"><path d="M3 13l9-4 9 4-9 4zM3 13l3 4 6 4 6-4 3-4M12 9V4M12 4l4 1.500-4 1.500"/></svg>',
  sonne: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.600 5.600L7 7M17 17l1.400 1.400M18.400 5.600L17 7M7 17l-1.400 1.400"/></svg>',
  brief: '<svg viewBox="0 0 24 24"><path d="M7 17.500h10a4 4 0 00.700-7.900A6 6 0 006.300 9.300 4.200 4.200 0 007 17.500z"/><path d="M9.500 12.500l2.500 2 2.500-2"/></svg>', stern: '<svg viewBox="0 0 24 24"><path d="M5 17l5-9 5 4 4-7"/><circle cx="5" cy="17" r="1.500"/><circle cx="10" cy="8" r="1.500"/><circle cx="15" cy="12" r="1.500"/><circle cx="19" cy="5" r="1.500"/></svg>' };

/* ---------- Klang ---------- */
/* Wörter laufen über ein <audio>-Element (Web Audio bleibt auf dem iPhone nach App-Wechseln oft stumm).
   Web Audio macht nur Wind, Regen und den Ton unter dem Finger und wird beim Verlassen der App geschlossen. */
const sprecher = new Audio(), clips = new Map();
let entsperrt = false;
const holeClip = k => { if (!clips.has(k)) clips.set(k, fetch(`a/${k}.mp3${TONSTAND}`).then(r => { if (!r.ok) throw r.status; return r.blob(); }).then(b => URL.createObjectURL(b)).catch(() => { clips.delete(k); return null; })); return clips.get(k); };
let sprichNr = 0;
async function sprich(k) { // endet, wenn der Clip zu Ende ist
  if (!st.ton) return;
  const nr = ++sprichNr, u = await holeClip(k); if (!u || nr !== sprichNr) return;
  sprecher.src = u;
  await new Promise(r => { sprecher.onended = sprecher.onerror = sprecher.onpause = r; sprecher.play().catch(r); setTimeout(r, 6000); });
}
const still = () => { sprichNr++; sprecher.pause(); };
/* Hintergrundklang, live erzeugt, ohne Dateien: "saiten" (gezupft), "schalen" (Klangschalen), "natur" (Bach und Vögel).
   Tonhöhen aus derselben Fünftonleiter wie die Glocken. Alles läuft durch einen "Wind", der die Klänge mal näher, mal ferner trägt.
   Während ein Wort gesprochen wird, kommt kein neuer Ton, und der Klang tritt zurück. */
const Musik = (() => {
  const LAUT = { saiten: .75, schalen: .75, natur: .4 }, /* mal Wind, im Mittel .65: Saiten halb so laut wie in der ersten Fassung */ TON = [50, 52, 55, 57, 59, 62, 64, 67, 69, 71], hz = m => 440 * Math.pow(2, (m - 69) / 12), zuf = (a, b) => a + Math.random() * (b - a);
  let c = null, aus = null, zupf = null, uhr = 0, naechste = 0, boeZeit = 0, lage = 4;
  const redet = () => !sprecher.paused && !sprecher.ended;
  function saite(m, l, t) { const s = c.createBufferSource(), g = c.createGain(); s.buffer = zupf; s.playbackRate.value = hz(m) / zupf.f; g.gain.value = l; s.connect(g).connect(aus.ein); s.start(t); }
  function welle(f, l, t, an, lang, typ = "sine") { const o = c.createOscillator(), g = c.createGain(); o.type = typ; o.frequency.value = f; g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(l, t + an); g.gain.exponentialRampToValueAtTime(.0001, t + lang); o.connect(g).connect(aus.ein); o.start(t); o.stop(t + lang + .05); return o; }
  function flaeche(m, t) { [0, 7, 12].forEach((h, i) => { const o = c.createOscillator(), g = c.createGain(); o.type = "triangle"; o.frequency.value = hz(m + h) * (1 + (i - 1) * .002); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.03, t + 3); g.gain.linearRampToValueAtTime(0, t + 9); o.connect(g).connect(aus.ein); o.start(t); o.stop(t + 9.1); }); }
  function schale(m, l, t) { const f = hz(m); for (const [v, a, d] of [[1, 1, 11], [2.71, .34, 7], [5.15, .1, 3.5]]) for (const s of [-1, 1]) welle(f * v + s * .35 * v, l * a / 2, t, .05, d); } // zwei fast gleiche Töne je Teilton: das Schweben einer Schale
  function vogel(t) { const f = zuf(2300, 3400), n = 2 + Math.floor(Math.random() * 4), l = zuf(.012, .03); let z = t; for (let i = 0; i < n; i++) { const d = zuf(.07, .16), o = welle(f * zuf(.92, 1.1), l, z, d * .3, d); o.frequency.exponentialRampToValueAtTime(f * zuf(.8, 1.25), z + d); z += d + zuf(.04, .14); } }
  const WELT = {
    saiten(t) { lage = Math.max(0, Math.min(8, lage + Math.floor(Math.random() * 5) - 2)); saite(TON[lage], zuf(.16, .24), t + .02); if (Math.random() < .45) saite(TON[Math.min(9, lage + 2)], .11, t + zuf(.45, .95)); if (Math.random() < .3) flaeche([43, 50, 52][Math.floor(Math.random() * 3)], t); return zuf(2.4, 7); },
    schalen(t) { schale([43, 50, 52, 55, 57, 59][Math.floor(Math.random() * 6)], zuf(.12, .18), t + .02); if (Math.random() < .3) schale([62, 64, 67][Math.floor(Math.random() * 3)], .05, t + zuf(1.2, 2.6)); return zuf(6, 11); },
    natur(t) { vogel(t + .02); if (Math.random() < .4) vogel(t + zuf(.9, 1.8)); return zuf(3.5, 10); } };
  function bach() { // fließendes Wasser: Rauschen in drei Lagen, die langsam gegeneinander wandern
    const n = c.sampleRate * 6, p = c.createBuffer(2, n, c.sampleRate); for (let k = 0; k < 2; k++) { const d = p.getChannelData(k); let b = 0; for (let i = 0; i < n; i++) { b = (b + .06 * (Math.random() * 2 - 1)) / 1.06; d[i] = b * 2.4; } for (let i = 0; i < 4000; i++) d[i] = d[i] * i / 4000 + d[n - 4000 + i] * (1 - i / 4000); }
    for (const [f, q, l, v] of [[380, .5, .3, .07], [900, .9, .22, .13], [1900, 1.2, .16, .21]]) { const s = c.createBufferSource(), fi = c.createBiquadFilter(), g = c.createGain(), o = c.createOscillator(), h = c.createGain(); s.buffer = p; s.loop = true; s.loopEnd = 6 - 4000 / c.sampleRate; fi.type = "bandpass"; fi.frequency.value = f; fi.Q.value = q; g.gain.value = l; o.frequency.value = v; h.gain.value = l * .4; o.connect(h).connect(g.gain); s.connect(fi).connect(g).connect(aus.nah); s.start(0, Math.random() * 5); o.start(); aus.dauer.push(s, o); }
  }
  function takt() {
    if (!c || c.state !== "running") return; const t = c.currentTime, r = redet(); aus.g.gain.setTargetAtTime(r ? .35 : 1, t, r ? .08 : .6);
    if (t > boeZeit) { const w = Math.random(), z = zuf(1.2, 2.8); boeZeit = t + zuf(3, 7); aus.wind.gain.setTargetAtTime(.35 + w * .6, t, z); aus.fern.frequency.setTargetAtTime(700 * Math.pow(9, w), t, z); if (aus.seite) aus.seite.pan.setTargetAtTime(zuf(-.45, .45), t, z); } // leise heißt auch: ferner und dumpfer
    if (t >= naechste && !r) naechste = t + WELT[aus.welt](t);
  }
  return {
    get laeuft() { return uhr ? aus.welt : ""; },
    an(ac, welt = st.klang) {
      if (uhr) return; c = ac; if (!WELT[welt]) welt = "saiten"; const sr = c.sampleRate, n = Math.floor(sr * 3.5), ir = c.createBuffer(2, n, sr);
      for (let k = 0; k < 2; k++) { const d = ir.getChannelData(k); let l = 0; for (let i = 0; i < n; i++) { const a = Math.pow(1 - i / n, 3.4); l += (Math.random() * 2 - 1 - l) * (.12 + .4 * a); d[i] = l * a; } }
      if (welt === "saiten") { const f = 146.8, L = Math.floor(sr / f), len = Math.floor(sr * 4), r = new Float32Array(L); zupf = c.createBuffer(1, len, sr); const d = zupf.getChannelData(0); for (let i = 0; i < L; i++) r[i] = Math.random() * 2 - 1; for (let j = 0; j < 5; j++) for (let i = 1; i < L; i++) r[i] = (r[i] + r[i - 1]) / 2;
        let mx = 0; for (let i = 0; i < len; i++) { const a = i % L, b = (a + 1) % L; d[i] = r[a]; r[a] = (r[a] + r[b]) * .4994; mx = Math.max(mx, Math.abs(d[i])); } for (let i = 0; i < len; i++) d[i] = d[i] / mx * Math.min(1, i / 60, (len - i) / 9000); zupf.f = sr / (L + .5); }
      const ein = c.createGain(), nah = c.createGain(), hall = c.createConvolver(), fern = c.createBiquadFilter(), wind = c.createGain(), seite = c.createStereoPanner ? c.createStereoPanner() : null, g = c.createGain(), voll = c.createGain(), t = c.currentTime;
      hall.buffer = ir; fern.type = "lowpass"; fern.frequency.value = 2200; fern.Q.value = .3; wind.gain.value = .6; voll.gain.setValueAtTime(0, t); voll.gain.linearRampToValueAtTime(LAUT[welt], t + 2.5);
      ein.connect(nah); ein.connect(hall).connect(nah); nah.connect(fern).connect(wind); (seite ? wind.connect(seite) : wind).connect(g); g.connect(voll).connect(c.destination);
      aus = { ein, nah, fern, wind, seite, g, voll, welt, dauer: [] }; if (welt === "natur") bach(); naechste = t + .8; boeZeit = t + 2; uhr = setInterval(takt, 200);
    },
    aus() { clearInterval(uhr); uhr = 0; if (c && aus) { const a = aus, t = c.currentTime; try { a.voll.gain.cancelScheduledValues(0); a.voll.gain.setValueAtTime(a.voll.gain.value, t); a.voll.gain.setTargetAtTime(0, t, .25); } catch {} setTimeout(() => { a.dauer.forEach(q => { try { q.stop(); } catch {} }); a.voll.disconnect(); }, 1500); } c = aus = null; },
    zu() { clearInterval(uhr); uhr = 0; c = aus = null; } };
})();
let ac = null, regen = null, wind = null, stimme = null;
function klangAn() {
  if (!st.ton) return;
  if (!entsperrt) { entsperrt = true; sprecher.src = "data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA="; sprecher.play().catch(() => {}); }
  if (ac) { if (ac.state !== "running") ac.resume().catch(() => {}); return; }
  const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
  ac = new AC();
  const n = ac.sampleRate * 3, puffer = ac.createBuffer(1, n, ac.sampleRate), d = puffer.getChannelData(0); let b = 0;
  for (let i = 0; i < n; i++) { b = (b + .02 * (Math.random() * 2 - 1)) / 1.02; d[i] = b * 3; }
  const rausch = (typ, f, q) => { const s = ac.createBufferSource(), fi = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = puffer; s.loop = true; fi.type = typ; fi.frequency.value = f; fi.Q.value = q; g.gain.value = 0; s.connect(fi).connect(g).connect(ac.destination); s.start(0, Math.random() * 2); return { g, fi }; };
  regen = rausch("highpass", 900, .3); wind = rausch("bandpass", 420, .8);
  const o = ac.createOscillator(), g = ac.createGain(), f = ac.createBiquadFilter(); o.type = "triangle"; f.type = "lowpass"; f.frequency.value = 900; g.gain.value = 0; o.connect(f).connect(g).connect(ac.destination); o.start(); stimme = { o, g };
  if (st.musik) Musik.an(ac);
}
function klangZu() { Musik.zu(); if (ac) ac.close().catch(() => {}); ac = regen = wind = stimme = null; }
const regle = (p, v, z = .08) => ac && p.setTargetAtTime(v, ac.currentTime, z);
const regnen = c => regen && regle(regen.g.gain, c * .22, .8);
function glocke(stufe) { // Fünftonleiter, steigt mit dem Himmel
  if (!ac || !st.ton) return;
  const f = 392 * Math.pow(2, ([0, 2, 4, 7, 9][stufe % 5] + 12 * Math.floor(stufe / 5 % 2)) / 12), t = ac.currentTime;
  [[1, .11, 1.3], [2.01, .035, .7], [3.98, .012, .35]].forEach(([m, l, d]) => { const o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f * m; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(l, t + .008); g.gain.exponentialRampToValueAtTime(.0001, t + d); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + d); });
}
function grollen() { if (wind) { wind.fi.frequency.setTargetAtTime(90, ac.currentTime, .02); regle(wind.g.gain, 1.1, .05); setTimeout(() => { if (wind) { regle(wind.g.gain, 0, .3); wind.fi.frequency.setTargetAtTime(420, ac.currentTime, .4); } }, 260); } }
document.addEventListener("visibilitychange", () => { if (document.hidden) { still(); klangZu(); } });
addEventListener("pagehide", klangZu);
addEventListener("pointerdown", klangAn, true); addEventListener("pointerup", klangAn, true);

/* ---------- Wischen ---------- */
const FORM = ["", "M12 24 H88", "M14 74 C38 68 64 46 86 14", "M12 36 C20 70 36 78 48 74 C64 68 74 44 88 20", "M16 10 C34 20 62 46 84 76", ""];
function tonAus(p) { // Punkte [x,y] mit y nach unten → Ton 1…5
  const xs = p.map(q => q[0]), ys = p.map(q => q[1]), w = Math.max(...xs) - Math.min(...xs), h = Math.max(...ys) - Math.min(...ys);
  if (Math.hypot(w, h) < 16) return 5;
  if (h < .28 * w) return 1;
  const tief = Math.max(...ys), i = ys.lastIndexOf(tief), runter = tief - Math.min(...ys.slice(0, i + 1)), hoch = tief - Math.min(...ys.slice(i));
  if (runter > .22 * h && hoch > .22 * h) return 3;
  return ys[ys.length - 1] < ys[0] ? 2 : 4;
}
const erlaubt = (w, i) => { const n = w.n[i], a = [n]; if (n === 3 && w.n[i + 1] === 3) a.push(2); if (/一/.test(w.z) && /^y[iīíǐì]$/.test(w.p[i])) a.push(1, 2, 4); if (/不/.test(w.z) && /^b[uùú]$/.test(w.p[i])) a.push(2, 4); return a; };
const spur = $("#spur"), sx = spur.getContext("2d"); let strich = null, reste = [], wischer = null, spurLaeuft = false;
function groesse() { const d = Math.min(2, devicePixelRatio || 1); spur.width = innerWidth * d; spur.height = innerHeight * d; sx.setTransform(d, 0, 0, d, 0, 0); }
addEventListener("resize", groesse); groesse();
function maleSpur() {
  sx.clearRect(0, 0, innerWidth, innerHeight); const jetzt = performance.now();
  reste = reste.filter(s => s === strich || jetzt - s.ende < 520);
  for (const s of reste) {
    const a = s === strich ? 1 : 1 - (jetzt - s.ende) / 520, p = s.p;
    sx.lineCap = sx.lineJoin = "round";
    for (const [b, f] of [[26, .10], [12, .22], [4, .95]]) {
      sx.strokeStyle = `rgba(${s.farbe || "255,255,255"},${f * a})`; sx.lineWidth = b; sx.beginPath(); sx.moveTo(p[0][0], p[0][1]);
      for (let i = 1; i < p.length; i++) { const m = [(p[i - 1][0] + p[i][0]) / 2, (p[i - 1][1] + p[i][1]) / 2]; sx.quadraticCurveTo(p[i - 1][0], p[i - 1][1], m[0], m[1]); }
      sx.lineTo(p[p.length - 1][0], p[p.length - 1][1]); sx.stroke();
    }
  }
  if (reste.length) requestAnimationFrame(maleSpur); else spurLaeuft = false;
}
function wischAn(seite) {
  seite.addEventListener("pointerdown", e => {
    if (e.target.closest("button") || strich) return;
    strich = { id: e.pointerId, p: [[e.clientX, e.clientY]], ende: 0 }; reste.push(strich); try { seite.setPointerCapture(e.pointerId); } catch {}
    if (!spurLaeuft) { spurLaeuft = true; requestAnimationFrame(maleSpur); }
    if (stimme) { stimme.o.frequency.setTargetAtTime(tonhoehe(e.clientY, e.clientY), ac.currentTime, .005); }
  });
  seite.addEventListener("pointermove", e => {
    if (!strich || e.pointerId !== strich.id) return;
    const l = strich.p[strich.p.length - 1], dx = e.clientX - l[0], dy = e.clientY - l[1]; if (Math.hypot(dx, dy) < 4) return;
    strich.p.push([e.clientX, e.clientY]); Himmel.boe(e.clientX, e.clientY, dx * 2.2, dy * 2.2);
    if (stimme) { regle(stimme.g.gain, .07, .03); stimme.o.frequency.setTargetAtTime(tonhoehe(strich.p[0][1], e.clientY), ac.currentTime, .02); regle(wind.g.gain, Math.min(.5, Math.hypot(dx, dy) / 40), .05); }
  });
  const los = e => {
    if (!strich || e.pointerId !== strich.id) return; const s = strich; strich = null; s.ende = performance.now();
    if (stimme) { regle(stimme.g.gain, 0, .04); regle(wind.g.gain, 0, .25); }
    if (e.type === "pointerup" && wischer) wischer(tonAus(s.p), s);
  };
  seite.addEventListener("pointerup", los); seite.addEventListener("pointercancel", los);
}
const tonhoehe = (y0, y) => Math.max(110, Math.min(620, 240 * Math.pow(2, (y0 - y) / 190)));
addEventListener("keydown", e => {
  if (e.key === "Escape") { if (!blatt.hidden) blattZu(); else if (location.hash) history.back(); return; }
  if (wischer && blatt.hidden && /^[1-5]$/.test(e.key) && !e.metaKey && !e.ctrlKey) wischer(+e.key, null);
});

/* ---------- Wortwahl ---------- */
const MENGE = [3, 7, 14];
function passend(t) { const g = st.stufe; return t.w.filter(w => g === 7 || (w.h && w.h <= g)); }
function neueWoerter(n, id) {
  const frei = l => l.filter(w => !st.w[w.k] && w.p.length < 5), reihe = l => misch(l).sort((a, b) => (a.h || 8) - (b.h || 8));
  if (id) { const t = THEMA.get(id), a = misch(frei(passend(t))), b = reihe(frei(t.w).filter(w => !a.includes(w))); return [...a, ...b].slice(0, n); }
  const th = misch(THEMEN).map(t => frei(passend(t))), voll = th.find(l => l.length >= n); if (voll) return misch(voll).slice(0, n);
  const rest = misch(frei(ALLE).filter(w => st.stufe === 7 || (w.h && w.h <= st.stufe)));
  return [...rest, ...reihe(frei(ALLE).filter(w => !rest.includes(w)))].slice(0, n);
}
function waehle(n, id) {
  const f = misch(faellige().filter(w => !id || w.t.id === id)), alt = f.slice(0, id ? n : Math.ceil(n * .6));
  let l = [...alt, ...neueWoerter(n - alt.length, id)];
  for (const quelle of [f, (id ? THEMA.get(id).w : ALLE).filter(w => !st.w[w.k] && (id || st.stufe === 7 || (w.h && w.h <= st.stufe))), id ? THEMA.get(id).w : ALLE]) if (l.length < n) l = [...l, ...misch(quelle.filter(w => !l.includes(w)))].slice(0, n); // alles gelernt: wiederholen
  return misch(l);
}
function saat(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function tagesWoerter(nr) { // jeden Tag für alle dieselben sechs: ein Thema, HSK 1 bis 3, höchstens drei Silben
  const z = saat(nr * 7919 + 17), th = THEMEN.map(t => t.w.filter(w => w.h && w.h < 4 && w.p.length < 4)).filter(l => l.length >= 6);
  return misch(misch(th, z)[0], z).slice(0, 6);
}

/* ---------- Seiten ---------- */
let lauf = 0; // jede neue Seite beendet eine laufende Runde
function seite(klasse, html) {
  lauf++; wischer = null; Himmel.ohneMond = klasse.startsWith("stern"); still(); document.documentElement.lang = st.lang; $("#karte").hidden = klasse !== "sterne"; $("#inselc").hidden = klasse !== "insel"; if (window.LEBEN && LEBEN.gl) { if (klasse !== "insel") LEBEN.aus(); Himmel.abstand = klasse === "insel" ? 62 : 0; } const karte = klasse === "sterne" || klasse === "insel"; app.className = karte ? "durch" : ""; app.style.pointerEvents = karte ? "none" : "";
  app.innerHTML = `<div class="seite ${klasse}">${html}</div>`; return app.firstChild;
}
const zeit = s => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}`;
const an = (w, s, f) => { const e = $(s, w); if (e) e.addEventListener("click", f); };
let hTimer; function hinweis(t) { const h = $("#hinweis"); h.textContent = t; h.classList.add("da"); clearTimeout(hTimer); hTimer = setTimeout(() => h.classList.remove("da"), 2600); }
const gehe = h => { if (location.hash === h) zeige(); else location.hash = h; };
const kopfZurueck = (mitte = "", rechts = '<span class="rund"></span>') => `<div class="kopf"><button class="rund" data-zurueck aria-label="${L.zurueck}">${I.zurueck}</button><span>${mitte}</span>${rechts}</div>`;

function start() {
  Himmel.farbe(); regnen(0);
  const f = faellige().length, n = Object.keys(st.w).length, heuteKlar = st.klar === heute(), neu = !n;
  const [h, u] = neu ? [L.neuH, L.neuU] : f ? [L.wolkig, L.wolkigU(f)] : heuteKlar ? [L.klar, L.klarU] : [L.bereit, L.bereitU];
  Himmel.setze(neu ? .92 : f ? Math.min(.92, .5 + f * .03) : heuteKlar ? .1 : .4);
  const d = st.daily.nr === tagNr();
  const s = seite("start", `<div class="kopf"><span class="marke">云开<small>Yúnkāi</small></span><span><button class="rund" id="ton" aria-label="${L.ton}" aria-pressed="${st.ton}">${st.ton ? I.laut : I.stumm}</button><button class="rund" id="einst" aria-label="${L.einst}">${I.regler}</button></span></div>
  <div class="mitte"><h1>${h}</h1><p class="unter">${u}</p></div>
  <div class="wahl"><button id="thema">${L.thema}: <b>${st.thema ? E(tname(THEMA.get(st.thema))) : L.ueber}</b></button><button id="stufe">${L.stufe}: <b>${L.stufen[st.stufe]}</b></button></div>
  <div class="dauer" role="group">${L.min.map((m, i) => `<button data-d="${i}" aria-pressed="${i === st.dauer}">${m}</button>`).join("")}</div>
  <button class="haupt" id="los">${L.los}</button>
  <div class="drei"><button id="insel">${I.insel}<span>${L.insel}<small>${L.inselK(geloeste().length, THEMEN.length)}</small></span></button><button id="sterne">${I.stern}<span>${L.sterne}<small>${L.sterneU(n, ALLE.length)}</small></span></button><button id="daily">${I.sonne}<span>${L.daily}<small>${d ? L.dailyF : L.dailyU(tagNr())}</small></span></button><button id="post">${I.brief}<span>${L.post}<small>${L.postU}</small></span></button></div>`);
  s.querySelectorAll("[data-d]").forEach(b => b.onclick = () => { st.dauer = +b.dataset.d; sichere(); s.querySelectorAll("[data-d]").forEach(c => c.setAttribute("aria-pressed", c === b)); });
  an(s, "#ton", () => { st.ton = !st.ton; sichere(); if (!st.ton) { still(); klangZu(); } else klangAn(); const b = $("#ton", s); b.innerHTML = st.ton ? I.laut : I.stumm; b.setAttribute("aria-pressed", st.ton); });
  an(s, "#einst", einstellungen); an(s, "#thema", () => themenBlatt(id => { st.thema = id; sichere(); start(); }, st.thema)); an(s, "#stufe", stufenBlatt);
  an(s, "#los", () => spiele({ art: "frei", woerter: waehle(MENGE[st.dauer], st.thema) }));
  an(s, "#daily", () => d ? ende({ art: "daily", woerter: tagesWoerter(tagNr()), neu: 0, alt: true, ...st.daily }) : spiele({ art: "daily", nr: tagNr(), woerter: tagesWoerter(tagNr()) }));
  an(s, "#post", () => gehe("#post")); an(s, "#sterne", () => gehe("#sterne")); an(s, "#insel", () => gehe("#insel"));
}

/* ---------- Eine Runde ---------- */
let runde = null;
function spiele(r) { runde = r; if (location.hash === "#himmel") spielSeite(); else location.hash = "#himmel"; }
class Abbruch extends Error {}
async function spielSeite() {
  const r = runde; if (!r) return gehe("");
  r.fehler = Object.fromEntries(r.woerter.map(w => [w.k, 0])); r.bekannt = new Set(r.woerter.filter(w => st.w[w.k]).map(w => w.k));
  const s = seite("spiel", `<div class="kopf"><button class="rund" data-zurueck aria-label="${L.raus}">${I.x}</button><div class="bahn"><i style="left:0"></i></div><span class="rund"></span></div><div class="buehne"></div>${st.tippen ? `<div class="tasten" hidden>${[1, 2, 3, 4, 5].map(n => `<button data-ton="${n}" aria-label="${E(L.tonname[n])}"><svg viewBox="0 0 100 86">${n < 5 ? `<path d="${FORM[n]}"/>` : '<circle cx="50" cy="45" r="9"/>'}</svg></button>`).join("")}</div>` : ""}`);
  const mein = lauf, b = $(".buehne", s), lebt = () => { if (mein !== lauf) throw new Abbruch(); }, pause = async ms => { await warte(ms); lebt(); };
  s.querySelectorAll("[data-ton]").forEach(k => k.onclick = () => wischer && wischer(+k.dataset.ton, null));
  wischAn(s); if (r.art !== "frei") Himmel.farbe(r.art === "daily" ? ["morgen", "tag", "abend"][r.nr % 3] : undefined);
  const schritte = r.woerter.length * 3; let fertig = 0; const w0 = .97;
  const schritt = () => { fertig++; const a = fertig / schritte; Himmel.setze(w0 * (1 - a) + .16 * a); regnen(1 - a); $(".bahn i", s).style.left = a * 100 + "%"; glocke(fertig); };
  Himmel.setze(w0); regnen(1);
  r.woerter.forEach(w => { holeClip(w.k); new Image().src = bildUrl(w); });
  const ctx = { s, b, r, lebt, pause, schritt };
  try {
    if (r.art === "frei") await atmen(ctx);
    const t0 = performance.now(); let weg = 0;
    const versteckt = () => { if (document.hidden) weg -= performance.now(); else weg += performance.now(); }; document.addEventListener("visibilitychange", versteckt);
    try {
      for (let i = 0; i < r.woerter.length; i += 7) {
        const teil = r.woerter.slice(i, i + 7);
        for (const w of teil) await toene(ctx, w, false);
        await finden(ctx, teil);
        for (const w of misch(teil)) { await toene(ctx, w, true); merke(w, r.fehler[w.k]); }
      }
    } finally { document.removeEventListener("visibilitychange", versteckt); }
    r.sek = Math.round((performance.now() - t0 - weg) / 1000); r.neu = r.woerter.filter(w => !r.bekannt.has(w.k)).length;
    st.runden++; st.klar = heute();
    if (r.art === "daily" && st.daily.nr !== r.nr) st.daily = { nr: r.nr, sek: r.sek, reihe: r.woerter.map(w => ["☀️", "🌤️", "⛅"][r.fehler[w.k]] || "🌧️").join("") };
    if (r.art === "daily") Object.assign(r, st.daily);
    sichere(); runde = null; history.replaceState(null, "", location.pathname + location.search);
    const teile = geloeste().filter(t => !(st.insel || []).includes(t.id)); if (teile.length) inselSeite(teile, () => ende(r)); else ende(r);
  } catch (e) { if (!(e instanceof Abbruch)) throw e; }
}
async function atmen({ s, b, pause }) {
  b.innerHTML = `<div class="atem"><h1></h1><p>${L.tippW}</p></div>`; const h = $("h1", b); let zu = false; const skip = () => { zu = true; }; s.addEventListener("pointerup", skip);
  try {
    for (const [t, ziel, ls] of [[L.ein, 1, ".06em"], [L.aus, 0, "-.02em"]]) {
      h.textContent = t; h.offsetWidth; h.style.letterSpacing = ls;
      for (let i = 0; i < 100 && !zu; i++) { if (!Himmel.ruhig.matches) Himmel.z.atem += (ziel - Himmel.z.atem) * .035; await pause(40); }
    }
  } finally { s.removeEventListener("pointerup", skip); const zurueck = setInterval(() => { Himmel.z.atem *= .8; if (Himmel.z.atem < .01) { Himmel.z.atem = 0; clearInterval(zurueck); } }, 40); }
}
const melodie = (w, blind) => `<div class="melodie">${w.n.map((n, i) => `<div class="silbe${blind ? " blind" : ""}"><svg viewBox="0 0 100 86" aria-hidden="true">${n < 5 ? `<path d="${FORM[n]}"/>${Himmel.ruhig.matches ? "" : `<circle class="fuehrer" r="7" opacity="0"><animateMotion dur="1.9s" repeatCount="indefinite" path="${FORM[n]}" keyPoints="0;1;1" keyTimes="0;.6;1" calcMode="linear"/></circle>`}` : '<circle class="punkt" cx="50" cy="46" r="9"/>'}<circle class="frage" cx="50" cy="44" r="17"/></svg><span>${blind ? "" : E(w.p[i])}</span></div>`).join("")}</div>`;
async function toene(ctx, w, blind) { // ein Wort Silbe für Silbe wischen; blind = Kontur und Pinyin erst nach dem Treffer
  const { s, b, r, lebt, pause, schritt } = ctx;
  b.innerHTML = `<div class="wort"><img class="bildw" src="${bildUrl(w)}" alt=""><div class="hz${[...w.z].length > 3 ? " lang" : ""}" lang="zh">${E(w.z)}</div><p class="bed">${E(sinn(w))}</p>${melodie(w, blind)}<p class="sagt" role="status"></p></div>`;
  const tafel = $(".wort", b), silben = [...b.querySelectorAll(".silbe")], sagt = $(".sagt", b), tasten = $(".tasten", s);
  const bild = $(".bildw", b), aufBild = z => { const q = bild.getBoundingClientRect(), [x, y] = z.p[0]; return x > q.left && x < q.right && y > q.top && y < q.bottom; };
  if (!blind) sprich(w.k);
  if (tasten) tasten.hidden = false;
  for (let i = 0; i < w.n.length; i++) {
    const si = silben[i], n = w.n[i]; si.classList.add("dran"); const fu = $(".fuehrer", si); if (fu) fu.setAttribute("opacity", "1");
    sagt.textContent = blind ? (i ? "" : L.kopfW) : st.wische < 14 || n === 5 ? (n === 5 && !st.tippen ? L.leicht : L.tonname[n]) : "";
    for (let versuche = 0; ; ) {
      const [ton, zug] = await new Promise(ok => { wischer = (t, z) => ok([t, z]); const p = setInterval(() => { try { lebt(); } catch { clearInterval(p); ok([0]); } if (!wischer) clearInterval(p); }, 250); });
      wischer = null; lebt();
      if (ton === 5 && zug && aufBild(zug)) { // Tipp auf das Icon: noch einmal hören, keine Antwort. Aus dem Kopf zählt es als kleine Hilfe.
        bild.classList.remove("tipp"); bild.offsetWidth; bild.classList.add("tipp"); if (blind) r.fehler[w.k] = Math.max(1, r.fehler[w.k]); if (n === 5) sagt.textContent = L.leicht; sprich(w.k); continue;
      }
      if (erlaubt(w, i).includes(ton)) { if (zug) zug.farbe = "255,207,92"; else Himmel.boe(innerWidth / 2, innerHeight * .6, 60, [0, 0, -90, 30, 90, 0][n]); st.wische++; break; }
      versuche++; if (blind || versuche > 1) r.fehler[w.k] += blind ? 1 : 0;
      Himmel.blitz(); grollen(); si.classList.remove("blind", "ruck"); si.offsetWidth; si.classList.add("ruck"); $("span", si).textContent = w.p[i]; if (blind) sagt.textContent = L.war[n]; else sagt.textContent = n === 5 && !st.tippen ? L.leicht : L.tonname[n];
    }
    si.classList.remove("blind", "dran"); si.classList.add("gut"); $("span", si).textContent = w.p[i]; if (fu) fu.remove();
  }
  if (tasten) tasten.hidden = true;
  schritt(); sagt.textContent = "";
  await Promise.all([sprich(w.k), warte(blind ? 750 : 900)]); lebt();
  verwehe(tafel); await pause(380);
}
function verwehe(e, x = Math.random() < .5 ? -1 : 1) {
  const q = e.getBoundingClientRect(); e.style.setProperty("--wx", x * (90 + Math.random() * 90) + "px"); e.style.setProperty("--wy", -40 - Math.random() * 90 + "px"); e.style.setProperty("--wr", x * 9 + "deg"); e.classList.add("weg");
  for (let i = 0; i < 3; i++) Himmel.boe(q.left + q.width * (.3 + i * .2), q.top + q.height / 2, x * 150, -70);
}
async function finden({ b, r, lebt, pause, schritt }, teil) { // Bild und Ton → Wort in der Wolke antippen
  const gleich = w => teil.some(x => x.z === w.z || x.de === w.de || x.en === w.en), koeder = misch(teil[0].t.w.filter(w => !gleich(w) && w.z.length < 5)).slice(0, 2), alle = misch([...teil, ...koeder]);
  b.innerHTML = `<div class="ruf"></div><div class="wolke">${alle.map(w => `<button lang="zh" data-k="${w.k}" data-hilfe="${E(sinn(w))}" style="font-size:${[...w.z].length > 3 ? 27 : 32 + Math.random() * 14 | 0}px;--sd:${4 + Math.random() * 3}s;--sv:-${Math.random() * 5}s">${E(w.z)}</button>`).join("")}</div>`;
  const ruf = $(".ruf", b), wolke = $(".wolke", b); await pause(250);
  for (const w of misch(teil)) {
    const nurTon = st.ton && r.bekannt.has(w.k), bild = `<button class="bildk" aria-label="${E(L.hoerB(sinn(w)))}"><img src="${bildUrl(w)}" alt=""></button>`; ruf.onclick = e => { if (e.target.closest("button")) sprich(w.k); };
    ruf.innerHTML = nurTon ? `<button class="ohr" aria-label="${L.nochmal}">${I.laut}</button>` : `${bild}<p class="bed">${E(sinn(w))}</p>`;
    sprich(w.k);
    for (let versuche = 0; ; ) {
      const k = await new Promise(ok => { wolke.onclick = e => { const k = e.target.closest("button"); if (k && !k.classList.contains("weg")) ok(k); }; const p = setInterval(() => { try { lebt(); } catch { clearInterval(p); ok(null); } if (!wolke.isConnected) clearInterval(p); }, 250); });
      wolke.onclick = null; lebt();
      wolke.querySelectorAll(".falsch").forEach(f => f.classList.remove("falsch"));
      if (k.dataset.k === w.k) { verwehe(k); k.style.visibility = ""; setTimeout(() => { k.style.visibility = "hidden"; k.disabled = true; }, 600); break; }
      r.fehler[w.k]++; versuche++; k.classList.add("falsch"); Himmel.blitz(); grollen();
      if (nurTon && versuche === 1) ruf.innerHTML = `${bild}<p class="bed">${E(sinn(w))}</p>`;
      if (versuche > 1) wolke.querySelector(`[data-k="${w.k}"]`).classList.add("tipp"); sprich(w.k);
    }
    schritt(); await pause(420);
  }
  ruf.onclick = null; ruf.innerHTML = ""; wolke.querySelectorAll("button:not(.weg)").forEach(k => verwehe(k)); await pause(520);
}

/* ---------- Ende einer Runde ---------- */
function sternbild(t, neu = new Set(), gr = 104) {
  const s = sterne(t), seg = (l, k) => l.map(q => `<polyline points="${q.map(p => p.map(Math.round).join()).join(" ")}" ${k}/>`).join("");
  return `<svg viewBox="-20 -20 1064 1064" width="${gr}" height="${gr}" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${seg(t.m, 'stroke="#fff" stroke-opacity=".28" stroke-width="12"')}${t.w.map((w, i) => st.w[w.k] ? seg(s[i].seg, `stroke="${neu.has(w.k) ? "#ffcf5c" : "#fff"}" stroke-width="26"`) + `<circle cx="${s[i].x}" cy="${s[i].y}" r="${neu.has(w.k) ? 42 : 27}" fill="${neu.has(w.k) ? "#ffcf5c" : "#fff"}"/>` : "").join("")}</svg>`;
}
function ende(r) {
  Himmel.setze(.16); regnen(0); const daily = r.art === "daily", brief = r.art === "brief";
  if (daily) Himmel.farbe(["morgen", "tag", "abend"][r.nr % 3]);
  const themen = {}; r.woerter.forEach(w => themen[w.t.id] = (themen[w.t.id] || 0) + 1); const t = THEMA.get(Object.keys(themen).sort((a, b) => themen[b] - themen[a])[0]);
  const neu = new Set(r.bekannt ? r.woerter.filter(w => !r.bekannt.has(w.k)).map(w => w.k) : []), z = zeit(r.sek || 0);
  const s = seite("ende", `<div class="kopf"><span class="marke">云开</span><button class="rund" id="zu" aria-label="${L.fertig}">${I.x}</button></div>
  <div class="mitte">${brief ? `<p>${E(L.bVon(r.name))}</p><p class="brief" id="brief"></p>` : `<div class="gross" lang="zh">云开</div><h2 style="margin-top:12px">${L.frei(z)}</h2>`}${daily ? `<p class="wetter">${r.reihe}</p>` : ""}
  <div class="bilanz">${sternbild(t, neu)}<p><b>${r.alt ? L.morgen : neu.size ? L.neueS(neu.size) : L.keineS}</b><br>${L.imBild(t.w.filter(w => st.w[w.k]).length, t.w.length, E(tname(t)))}</p></div>
  <div class="ernte">${r.woerter.map(w => `<button data-k="${w.k}"><b lang="zh">${E(w.z)}</b><span><i>${E(w.p.join(""))}</i>${E(sinn(w))}</span></button>`).join("")}</div></div>
  <div class="stapel">${brief ? `<button class="haupt" id="antwort">${L.bAnt}</button><button class="neben" id="heim">${L.bMehr}</button>` : `<button class="haupt" id="teile">${daily ? L.dailyT : L.teile}</button><div class="paar"><button class="neben" id="schick">${L.schick}</button><button class="neben" id="noch">${daily ? L.fertig : L.noch}</button></div>`}</div>`);
  if (brief) $("#brief", s).textContent = r.text;
  s.querySelectorAll("[data-k]").forEach(b => b.onclick = () => wortBlatt(WORT.get(b.dataset.k), r.woerter));
  const heim = () => { if (location.hash) location.hash = ""; else start(); };
  an(s, "#zu", heim); an(s, "#heim", heim); an(s, "#antwort", () => gehe("#post"));
  an(s, "#schick", () => { postWoerter = r.woerter.filter(w => w.p.length < 5).slice(0, 5); while (postWoerter.length < 5) postWoerter.push(...neueWoerter(5 - postWoerter.length, t.id).filter(w => !postWoerter.includes(w)), ...misch(t.w.filter(w => !postWoerter.includes(w) && w.p.length < 5)).slice(0, 5 - postWoerter.length)); postWoerter.length = 5; gehe("#post"); });
  an(s, "#noch", () => daily ? heim() : spiele({ art: "frei", woerter: waehle(MENGE[st.dauer], st.thema) }));
  an(s, "#teile", () => daily ? teile({ text: L.dailyText(r.nr, r.reihe, z), url: HIER }) : teileBild(r, z));
}

/* ---------- Teilen ---------- */
const HIER = location.origin + location.pathname.replace(/index\.html$/, "");
async function kopiere(t) { try { await navigator.clipboard.writeText(t); return true; } catch { const f = document.createElement("textarea"); f.value = t; document.body.append(f); f.select(); const ok = document.execCommand("copy"); f.remove(); return ok; } }
async function teile(d) {
  if (navigator.share) try { await navigator.share(d); return; } catch (e) { if (e.name === "AbortError") return; }
  hinweis(await kopiere(`${d.text}\n${d.url}`) ? L.kopiert : L.geht);
}
function himmelsBild(r, z) { // Hochformat 1080 × 1920
  const b = 1080, h = 1920, c = document.createElement("canvas"); c.width = b; c.height = h; const x = c.getContext("2d"), hi = Himmel.bild(b, h);
  if (hi) x.drawImage(hi, 0, 0); else { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#103a73"); g.addColorStop(1, "#f0b27a"); x.fillStyle = g; x.fillRect(0, 0, b, h); }
  const text = (t, px, py, gr, dick = 300, al = "left", s = "SHS") => { x.font = `${dick} ${gr}px ${s}, sans-serif`; x.textAlign = al; x.fillText(t, px, py); return x.measureText(t).width; };
  x.fillStyle = "#fff"; x.shadowColor = "rgba(10,16,36,.55)"; x.shadowBlur = 34;
  text("云开", 84, 330, 230, 300, "left", zhSchrift()); text(L.frei(z), 92, 430, 58);
  const l = r.woerter.slice(0, 7), abst = Math.min(172, 1060 / l.length); let y = 1660 - abst * (l.length - 1);
  l.forEach((w, i) => { const px = 92 + [0, 150, 50, 210, 20, 120, 80][i], n = [...w.z].length, gr = n > 3 ? 74 : 96, br = text(w.z, px, y + i * abst, gr, 300, "left", zhSchrift()), py = w.p.join(""), rest = b - px - br - 100; let s = 36; x.font = `700 ${s}px SHS`; text(py, px + br + 26, y + i * abst - 44, 36, 700);
    let m = sinn(w); x.font = "400 34px SHS"; while (x.measureText(m).width > rest && m.length > 4) m = m.slice(0, -2).trimEnd() + (m.endsWith("…") ? "" : "…"); text(m, px + br + 26, y + i * abst, 34, 400); });
  text(HIER.replace(/^https?:\/\//, "").replace(/\/$/, ""), 92, 1830, 32, 400); return c;
}
async function teileBild(r, z) {
  await document.fonts.ready; const c = himmelsBild(r, z), blob = await new Promise(ok => c.toBlob(ok, "image/jpeg", .9)), text = L.teilT(z), datei = new File([blob], "yunkai.jpg", { type: "image/jpeg" });
  if (navigator.canShare && navigator.canShare({ files: [datei] })) try { await navigator.share({ files: [datei], text: `${text} ${HIER}` }); return; } catch (e) { if (e.name === "AbortError") return; }
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = "yunkai.jpg"; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  hinweis(await kopiere(`${text} ${HIER}`) ? L.bildDa : L.geht);
}

/* ---------- Wolkenpost ---------- */
let postWoerter = null, entwurf = { text: "", name: "" };
const packe = o => { const u = new TextEncoder().encode(JSON.stringify([1, o.text, o.name, o.k])); let s = ""; u.forEach(c => s += String.fromCharCode(c)); return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); };
function entpacke(s) {
  try { const [v, text, name, k] = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), c => c.charCodeAt(0))));
    if (v !== 1 || typeof text !== "string" || !text || !Array.isArray(k)) return null;
    const w = [...new Set(k)].map(x => WORT.get(x)).filter(Boolean).slice(0, 7); return { text: text.slice(0, 280), name: String(name || "").slice(0, 40), woerter: w.length >= 3 ? w : tagesWoerter(1).slice(0, 5) }; } catch { return null; }
}
function post() {
  Himmel.farbe(); Himmel.setze(.75); regnen(0);
  const neu = () => { const l = misch(THEMEN).map(t => t.w.filter(w => w.h && w.h < 4 && w.p.length < 4)).find(l => l.length >= 5); return misch(l).slice(0, 5); };
  postWoerter = postWoerter || neu();
  const s = seite("post", `${kopfZurueck()}<div class="mitte" style="margin:auto 0;padding:10px 0 20px"><h2>${L.pH}</h2><p class="unter" style="font-size:16px">${L.pU}</p>
  <label for="ptext">${L.pText}</label><textarea id="ptext" maxlength="200" placeholder="${E(L.pBsp)}"></textarea><label for="pname">${L.pName}</label><input type="text" id="pname" maxlength="30" autocomplete="given-name">
  <label>${L.pW}</label><div class="zeile"><div class="fuenf" lang="zh"></div></div><button id="pneu" style="min-height:44px;border-bottom:1px solid rgba(255,255,255,.5)">${L.pNeu}</button><p style="font-size:14px;margin-top:14px;color:var(--leise)">${L.pPriv}</p></div>
  <div class="stapel"><button class="haupt" id="plos">${L.pLos}</button><button class="neben" id="pprobe">${L.pProbe}</button></div>`);
  const t = $("#ptext", s), n = $("#pname", s), w = () => $(".fuenf", s).innerHTML = postWoerter.map(w => `<span>${E(w.z)}</span>`).join(""); w(); t.value = entwurf.text; n.value = entwurf.name;
  t.oninput = n.oninput = () => { entwurf = { text: t.value, name: n.value }; };
  const link = () => { if (!t.value.trim()) { hinweis(L.pLeer); t.focus(); return null; } return "#p=" + packe({ text: t.value.trim(), name: n.value.trim(), k: postWoerter.map(w => w.k) }); };
  an(s, "#pneu", () => { postWoerter = neu(); w(); });
  an(s, "#plos", () => { const l = link(); if (l) teile({ text: L.pTeil, url: HIER + l }); }); an(s, "#pprobe", () => { const l = link(); if (l) gehe(l); });
}
function brief(code) {
  const p = entpacke(code); Himmel.farbe(); Himmel.setze(.97);
  if (!p) { const s = seite("post", `${kopfZurueck()}<div class="mitte" style="margin:auto 0"><h2>${L.bKaputt}</h2></div><button class="haupt" id="heim">${L.bMehr}</button>`); return an(s, "#heim", () => gehe("")); }
  const s = seite("post", `<div class="kopf"><span class="marke">云开<small>Yúnkāi</small></span><button class="rund" id="spr" style="width:auto;padding:0 12px">${st.lang === "de" ? "English" : "Deutsch"}</button></div><div class="mitte" style="margin:auto 0"><h1 style="font-size:clamp(34px,9.500vw,52px)">${E(L.bH(p.name))}</h1><p class="brief zu" aria-hidden="true"></p><p class="unter">${L.bU}</p></div><button class="haupt" id="los">${L.bLos}</button>`);
  $(".brief", s).textContent = p.text.replace(/\S/g, "o"); // erst am Ende lesbar, auch nicht im Quelltext der Seite
  an(s, "#spr", () => { sprache(st.lang === "de" ? "en" : "de"); brief(code); }); an(s, "#los", () => spiele({ art: "brief", ...p }));
}

/* ---------- Sternenhimmel ---------- */
const sternCache = new Map();
function sterne(t) { // Wörter gleichmäßig auf die Strichlänge des Zeichens verteilen; jedes trägt sein Stück Strich
  if (sternCache.has(t)) return sternCache.get(t);
  const n = t.w.length, laenge = t.m.map(m => m.slice(1).reduce((s, p, i) => s + Math.hypot(p[0] - m[i][0], p[1] - m[i][1]), 0)), ges = laenge.reduce((a, b) => a + b), o = t.w.map(() => ({ x: 0, y: 0, seg: [] }));
  let l0 = 0;
  t.m.forEach((m, si) => {
    let l = l0;
    for (let i = 1; i < m.length; i++) {
      const a = m[i - 1], b = m[i], d = Math.hypot(b[0] - a[0], b[1] - a[1]); if (!d) continue; const bei = s => [a[0] + (b[0] - a[0]) * (s - l) / d, a[1] + (b[1] - a[1]) * (s - l) / d];
      for (let k = Math.floor(l / ges * n); k < n && k / n * ges < l + d - 1e-6; k++) {
        const von = Math.max(l, k / n * ges), bis = Math.min(l + d, (k + 1) / n * ges), mi = (k + .5) / n * ges; if (bis <= von) continue;
        const q = o[k].seg, letzt = q[q.length - 1]; if (letzt && letzt.si === si) letzt.push(bei(bis)); else { const neu = [bei(von), bei(bis)]; neu.si = si; q.push(neu); }
        if (mi >= l && mi <= l + d) [o[k].x, o[k].y] = bei(mi);
      }
      l += d;
    }
    l0 += laenge[si];
  });
  sternCache.set(t, o); return o;
}
const ORT = THEMEN.map((t, i) => { const r = 205 * Math.sqrt(i + .6), a = i * 2.399963; return { t, x: Math.cos(a) * r, y: Math.sin(a) * r * 1.12 }; }), GR = 200;
const kam = { x: 0, y: 0, s: .3, zx: 0, zy: 0, zs: .3 }; let fokus = null, sternLauf = 0;
function sternSeite() {
  const n = Object.keys(st.w).length; Himmel.farbe("nacht"); Himmel.setze(.12); regnen(0);
  const s = seite("sterne", `${kopfZurueck(L.sterneU(n, ALLE.length), `<button class="rund" id="liste" aria-label="${L.sListe}">${I.liste}</button>`)}<div class="fuss"><p>${n ? L.sU : L.sLeer}</p></div>`);
  if (!EIG.flug) eigenBereit(); const klein = Math.min(innerWidth, innerHeight) / (st.eigen ? 4700 : 3900) * 1.02; Object.assign(kam, { x: 0, y: 0, s: klein * 1.6, zx: 0, zy: 0, zs: klein * 1.15 }); fokus = null;
  kam.min = klein * .8; ALLE.forEach(w => { w.deck = 0; w.platz = -1; }); ORT.forEach(o => { o.deck = 0; });
  an(s, "#liste", () => themenBlatt(id => fokussiere(ORT.find(o => o.t.id === id))));
  const best = THEMEN.map(t => t.w.filter(w => st.w[w.k]).length), m = Math.max(...best); if (st.eigen) { if (!EIG.flug) { const k = Math.min(innerWidth, innerHeight * .6) / (EIG.gr * 1.12); setTimeout(() => { if ($(".sterne") && !fokus) { Object.assign(kam, { zx: 0, zy: 30 / k, zs: k }); eigenBereit().then(() => EIG.text && eigenFuss()); } }, 900); } } else if (m) setTimeout(() => { if ($(".sterne") && !fokus) fokussiere(ORT[best.indexOf(m)]); }, 1300);
  const nr = ++sternLauf; const takt = () => { if (nr !== sternLauf || $("#karte").hidden) return; maleSterne(); requestAnimationFrame(takt); }; requestAnimationFrame(takt);
}
function fokussiere(o) {
  fokus = o; kam.zx = o.x; kam.zy = o.y + 14; kam.zs = Math.min(innerWidth, innerHeight * .62) / (GR * 1.1);
  const f = $(".sterne .fuss"), t = o.t; if (!f) return;
  f.innerHTML = `<div class="fokus"><div><b>${E(tname(t))}</b><small>${E(t.zh)} ${E(t.py)}</small><small>${L.sterneU(t.w.filter(w => st.w[w.k]).length, t.w.length)}</small></div><button class="haupt">${L.sHin}</button></div>`;
  $("button", f).onclick = () => spiele({ art: "frei", woerter: waehle(MENGE[st.dauer], t.id) });
}
const kx = $("#karte").getContext("2d");
// Beschriftung blendet weich ein und aus: Ziel hängt vom Zoom ab, die Deckkraft folgt mit Verzögerung
const sanft = (x, a, b) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
let sternZeit = 0;
function umbruch(t, breit) { // lange Namen in höchstens zwei Zeilen, damit sich Nachbarn nicht überdecken
  if (kx.measureText(t).width <= breit || !t.includes(" ")) return [t]; const w = t.split(" "); let best = null;
  for (let i = 1; i < w.length; i++) { const z = [w.slice(0, i).join(" "), w.slice(i).join(" ")], m = Math.max(...z.map(q => kx.measureText(q).width)); if (!best || m < best.m) best = { z, m }; } return best.z;
}
function maleSterne() {
  const c = kx.canvas, d = Math.min(2, devicePixelRatio || 1), b = innerWidth, h = innerHeight; if (c.width !== Math.round(b * d) || c.height !== Math.round(h * d)) { c.width = Math.round(b * d); c.height = Math.round(h * d); }
  const f = Himmel.ruhig.matches ? 1 : .09; kam.x += (kam.zx - kam.x) * f; kam.y += (kam.zy - kam.y) * f; kam.s *= Math.pow(kam.zs / kam.s, f);
  kx.setTransform(d, 0, 0, d, 0, 0); kx.clearRect(0, 0, b, h); kx.fillStyle = "rgba(5,9,26,.5)"; kx.fillRect(0, 0, b, h);
  const s = kam.s, e = GR / 1024 * s, jetzt = performance.now() / 1000, tag = heute(); kx.lineCap = kx.lineJoin = "round"; kx.textAlign = "center"; const belegt = [], zug1 = 1 - Math.exp(-Math.min(.1, Math.max(0, jetzt - sternZeit)) / .2); sternZeit = jetzt;
  const drin = ORT.filter(o => Math.abs(o.x - kam.x) * s < b / 2 && Math.abs(o.y - kam.y) * s < h / 2).length / ORT.length, themaDa = 1 - sanft(drin, .5, .8); // sind nur noch halb so viele Zeichen im Bild, steht die Schrift voll da
  for (const o of ORT) {
    const X = b / 2 + (o.x - kam.x) * s, Y = h / 2 + (o.y - kam.y) * s, gr = GR * s; if (X < -gr || X > b + gr || Y < -gr || Y > h + gr) continue;
    const u = X - gr / 2, v = Y - gr / 2, zug = l => { kx.moveTo(u + l[0][0] * e, v + l[0][1] * e); for (let i = 1; i < l.length; i++) kx.lineTo(u + l[i][0] * e, v + l[i][1] * e); };
    const st0 = sterne(o.t), da = o.t.w.map(w => st.w[w.k]), n = da.filter(Boolean).length;
    kx.strokeStyle = `rgba(170,195,255,${fokus === o ? .3 : .17})`; kx.lineWidth = Math.max(.6, 1.1 * s); kx.beginPath(); o.t.m.forEach(zug); kx.stroke();
    if (n) { kx.beginPath(); da.forEach((x, i) => x && st0[i].seg.forEach(zug)); kx.strokeStyle = "rgba(255,214,120,.25)"; kx.lineWidth = 8 * s; kx.stroke(); kx.strokeStyle = "#ffe2a0"; kx.lineWidth = Math.max(1, 1.8 * s); kx.stroke(); }
    o.t.w.forEach((w, i) => {
      const x = u + st0[i].x * e, y = v + st0[i].y * e, m = da[i];
      if (m) { const matt = m[1] <= tag, puls = 1 + .16 * Math.sin(jetzt * 1.7 + i * 2.1), r = (1.9 + m[0] * .28) * Math.max(.42, Math.min(1.25, s)) * puls; kx.fillStyle = matt ? "rgba(214,160,110,.3)" : "rgba(255,232,170,.28)"; if (s > .5) { kx.beginPath(); kx.arc(x, y, r * 2.4, 0, 7); kx.fill(); } kx.fillStyle = matt ? "#d9a574" : "#fff6dc"; kx.beginPath(); kx.arc(x, y, r, 0, 7); kx.fill(); }
      else { kx.fillStyle = "rgba(190,208,255,.55)"; kx.beginPath(); kx.arc(x, y, Math.max(.45, Math.min(1.7, 1.15 * s)), 0, 7); kx.fill(); }
      let ziel = m ? sanft(s, .7, .95) : sanft(s, 1.2, 1.7);
      if (ziel || w.deck > .01) { // Platz behalten, solange er frei ist; sonst erst ausblenden, dann an anderer Stelle wieder einblenden
        const br = [...w.z].length * (m ? 7.5 : 6.5), orte = [[0, -11], [0, 21], [br + 9, 5], [-br - 9, 5]], frei = j => { const [dx, dy] = orte[j], k = [x + dx - br, y + dy - 12, x + dx + br, y + dy + 3]; return belegt.some(q => k[0] < q[2] && k[2] > q[0] && k[1] < q[3] && k[3] > q[1]) ? null : k; };
        let k = w.platz >= 0 ? frei(w.platz) : null;
        if (!k && !(w.deck > .02)) { w.platz = orte.findIndex((_, j) => frei(j)); k = w.platz >= 0 ? frei(w.platz) : null; }
        if (k) belegt.push(k); else ziel = 0;
        w.deck = (w.deck || 0) + (ziel - (w.deck || 0)) * zug1;
        if (w.deck > .01 && w.platz >= 0) { const [dx, dy] = orte[w.platz]; kx.globalAlpha = w.deck; kx.fillStyle = m ? "rgba(255,255,255,.95)" : "rgba(200,215,255,.6)"; kx.font = `400 ${m ? 14 : 12}px ${zhSchrift()}`; kx.fillText(w.z, x + dx, y + dy); kx.globalAlpha = 1; }
      }
    });
    o.deck = (o.deck || 0) + ((fokus === o ? 0 : themaDa) - (o.deck || 0)) * zug1;
    if (o.deck > .01) { kx.globalAlpha = o.deck; kx.fillStyle = n ? "#fff" : "rgba(200,215,255,.8)"; const px = Math.min(16, 9 + gr / 30); kx.font = `400 ${px}px SHS`; umbruch(tname(o.t), GR * 1.75 * s).forEach((z, i) => kx.fillText(z, X, Y + gr * .55 + px * (1.1 + i * 1.15))); kx.globalAlpha = 1; }
  }
  maleEigen(kx, x => b / 2 + (x - kam.x) * s, y => h / 2 + (y - kam.y) * s, s, jetzt);
}
{ // ziehen, spreizen, Rad, antippen
  const c = $("#karte"), f = new Map(); let weg = 0, abstand = 0;
  const zoom = (z, x, y) => { const s = Math.max(kam.min, Math.min(6, kam.s * z)), wx = kam.x + (x - innerWidth / 2) / kam.s, wy = kam.y + (y - innerHeight / 2) / kam.s; kam.s = kam.zs = s; kam.x = kam.zx = wx - (x - innerWidth / 2) / s; kam.y = kam.zy = wy - (y - innerHeight / 2) / s; };
  c.addEventListener("pointerdown", e => { c.setPointerCapture(e.pointerId); f.set(e.pointerId, [e.clientX, e.clientY]); if (f.size === 1) weg = 0; abstand = 0; });
  c.addEventListener("pointermove", e => { const a = f.get(e.pointerId); if (!a) return; const n = [e.clientX, e.clientY]; f.set(e.pointerId, n); weg += Math.hypot(n[0] - a[0], n[1] - a[1]);
    if (f.size === 1) { if (weg > 6) { kam.x = kam.zx = Math.max(-2500, Math.min(2500, kam.x - (n[0] - a[0]) / kam.s)); kam.y = kam.zy = Math.max(-2600, Math.min(2600, kam.y - (n[1] - a[1]) / kam.s)); kam.zs = kam.s; } }
    else { const [p, q] = [...f.values()], d = Math.hypot(p[0] - q[0], p[1] - q[1]); if (abstand) zoom(d / abstand, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2); abstand = d; weg = 99; } });
  const los = e => { if (!f.delete(e.pointerId) || e.type !== "pointerup" || weg > 8 || f.size) return; const wx = kam.x + (e.clientX - innerWidth / 2) / kam.s, wy = kam.y + (e.clientY - innerHeight / 2) / kam.s;
    const o = ORT.reduce((a, b) => Math.hypot(b.x - wx, b.y - wy) < Math.hypot(a.x - wx, a.y - wy) ? b : a);
    if (kam.s > 1) { const k = GR / 1024, l = sterne(o.t).map((q, i) => [Math.hypot(o.x - GR / 2 + q.x * k - wx, o.y - GR / 2 + q.y * k - wy) * kam.s, i]).sort((a, b) => a[0] - b[0])[0]; if (l[0] < 26) return wortBlatt(o.t.w[l[1]], o.t.w); }
    if (Math.hypot(o.x - wx, o.y - wy) < GR) fokussiere(o); };
  c.addEventListener("pointerup", los); c.addEventListener("pointercancel", los); c.addEventListener("wheel", e => { e.preventDefault(); zoom(Math.exp(-e.deltaY * .0015), e.clientX, e.clientY); }, { passive: false });
}

/* ---------- Blätter ---------- */
let vorher = null, blaettern = null; // blaettern: nur gesetzt, solange eine Wortkarte offen ist
function blattAuf(titel, html) {
  blaettern = null;
  if (blatt.hidden) vorher = document.activeElement;
  blatt.innerHTML = `<div class="blatt"><div class="kopf"><h3>${titel}</h3><button class="rund" id="bzu" aria-label="${L.zu}">${I.x}</button></div>${html}</div>`; blatt.hidden = false; app.inert = true; $("#bzu").onclick = blattZu; $("#bzu").focus({ preventScroll: true }); return blatt.firstChild;
}
function blattZu() { blaettern = null; blatt.hidden = true; blatt.innerHTML = ""; app.inert = false; if (vorher && vorher.isConnected) vorher.focus({ preventScroll: true }); }
blatt.addEventListener("click", e => { if (e.target === blatt) blattZu(); });
function wortBlatt(w, reihe) {
  const s = w.s && SAETZE[w.s], b = blattAuf(E(tname(w.t)), `<div class="karte"><button class="bildk" id="sagbild" aria-label="${L.hoer}"><img src="${bildUrl(w)}" alt=""></button><div class="hz${[...w.z].length > 3 ? " lang" : ""}" lang="zh">${E(w.z)}</div><p class="py">${E(w.p.join(""))}</p><p>${E(sinn(w))}</p><button class="ohr klein" id="sag" style="margin:12px auto 0" aria-label="${L.hoer}">${I.laut}</button>
  ${s ? `<div class="satz"><p lang="zh">${E(s[0])}</p><small>${E(s[1])}</small><small>${E(s[st.lang === "de" ? 2 : 3])}</small>${s[4] === 0 ? "" : `<button class="ohr klein" id="sagsatz" style="margin-top:10px" aria-label="${L.hoer}">${I.laut}</button>`}</div>` : ""}</div>`);
  an(b, "#sag", () => sprich(w.k)); an(b, "#sagbild", () => sprich(w.k)); an(b, "#sagsatz", () => sprich(w.s)); sprich(w.k);
  b.classList.add("wisch"); const i = reihe.indexOf(w), n = reihe.length, bei = d => reihe[(i + d + n) % n];
  if (n > 1) for (const d of [1, -1]) new Image().src = bildUrl(bei(d));
  blaettern = d => { if (n > 1) wortBlatt(bei(d), reihe); return n > 1; };
}
/* Wortkarte wischen: nach unten schließt, nach links das nächste Wort, nach rechts das vorige */
{
  let z = null, fliegt = false; const ruhig = matchMedia("(prefers-reduced-motion: reduce)");
  const zieh = (e, x, y) => { e.style.animation = "none"; e.style.transform = `translate(${x}px,${y}px)`; };
  const lauf = (e, von, nach, ms) => e.animate([von, nach], { duration: ruhig.matches ? 1 : ms, easing: "ease-out", fill: "forwards" }).finished.catch(() => {});
  const weiter = async (d, x = 0) => {
    const k = $(".karte", blatt), b = innerWidth; fliegt = true;
    await lauf(k, { transform: `translateX(${x}px)`, opacity: 1 }, { transform: `translateX(${-d * b}px)`, opacity: 0 }, 140);
    fliegt = false; if (!blaettern || !k.isConnected) return;
    if (blaettern(d)) { blatt.firstChild.style.animation = "none"; $(".karte", blatt).animate([{ transform: `translateX(${d * b * .5}px)`, opacity: 0 }, { transform: "none", opacity: 1 }], { duration: ruhig.matches ? 1 : 200, easing: "ease-out" }); }
    else k.getAnimations().forEach(a => a.cancel()), k.style.transform = "";
  };
  const zurueck = async (e, x, y) => { e.style.transform = ""; await e.animate([{ transform: `translate(${x}px,${y}px)` }, { transform: "none" }], { duration: ruhig.matches ? 1 : 200, easing: "ease-out" }).finished.catch(() => {}); };
  blatt.addEventListener("touchstart", e => {
    if (z && z.art) zurueck(z.e, z.dx, z.dy); z = null;
    if (!blaettern || fliegt || e.touches.length > 1) return;
    const t = e.touches[0]; z = { x: t.clientX, y: t.clientY, t: e.timeStamp, dx: 0, dy: 0, art: "", oben: blatt.firstChild.scrollTop <= 0 };
  }, { passive: true });
  blatt.addEventListener("touchmove", e => {
    if (!z) return; const t = e.touches[0], x = t.clientX - z.x, y = t.clientY - z.y;
    if (!z.art) {
      if (Math.hypot(x, y) < 6) return;
      if (Math.abs(x) > Math.abs(y)) { z.art = "quer"; z.e = $(".karte", blatt); }
      else if (y > 0 && z.oben) { z.art = "runter"; z.e = blatt.firstChild; }
      else { z = null; return; } // normales Scrollen in langen Karten
    }
    if (e.cancelable) e.preventDefault();
    z.dx = z.art === "quer" ? x : 0; z.dy = z.art === "runter" ? Math.max(0, y) : 0; zieh(z.e, z.dx, z.dy);
  }, { passive: false });
  blatt.addEventListener("touchend", async e => {
    const s = z; z = null; if (!s || !s.art) return; if (e.cancelable) e.preventDefault();
    const w = s.dx || s.dy, weit = Math.abs(w) > 90 || (Math.abs(w) > 30 && Math.abs(w) / (e.timeStamp - s.t) > .35);
    if (!weit) return zurueck(s.e, s.dx, s.dy);
    if (s.art === "quer") return weiter(s.dx < 0 ? 1 : -1, s.dx);
    fliegt = true; await lauf(s.e, { transform: `translateY(${s.dy}px)` }, { transform: `translateY(${s.e.offsetHeight + 40}px)` }, 180); fliegt = false;
    if (s.e.isConnected) blattZu();
  });
  blatt.addEventListener("touchcancel", () => { if (z && z.art) zurueck(z.e, z.dx, z.dy); z = null; });
  addEventListener("keydown", e => { if (blaettern && !fliegt && (e.key === "ArrowRight" || e.key === "ArrowLeft")) { e.preventDefault(); weiter(e.key === "ArrowRight" ? 1 : -1); } });
}
function themenBlatt(f, akt) {
  let bereich = ""; const b = blattAuf(L.thema, `<div class="liste">${akt === undefined ? "" : `<button data-t="" aria-pressed="${!akt}"><b>云</b><span>${L.ueber}</span></button>`}${THEMEN.map(t => { const k = st.lang === "de" ? t.b : t.be, h = k !== bereich ? `<h4>${E(k)}</h4>` : ""; bereich = k; return `${h}<button data-t="${t.id}" aria-pressed="${akt === t.id}"><b lang="zh">${t.c}</b><span>${E(tname(t))}</span><small>${t.w.filter(w => st.w[w.k]).length}/${t.w.length}</small></button>`; }).join("")}</div>`);
  b.querySelectorAll("[data-t]").forEach(k => k.onclick = () => { blattZu(); f(k.dataset.t); });
}
function stufenBlatt() {
  const b = blattAuf(L.stufe, `<div class="liste">${L.stufen.map((s, i) => i ? `<button data-s="${i}" aria-pressed="${st.stufe === i}"><span>${s}</span></button>` : "").join("")}</div>`);
  b.querySelectorAll("[data-s]").forEach(k => k.onclick = () => { st.stufe = +k.dataset.s; sichere(); blattZu(); start(); });
}
function sprache(l) { st.lang = l; L = l === "de" ? DE : EN; sichere(); }
function einstellungen() {
  const b = blattAuf(L.einst, `<div class="liste"><button id="spr"><span>${L.sprache}</span><small>${st.lang === "de" ? "Deutsch" : "English"}</small></button><button id="tip" aria-pressed="${st.tippen}"><span>${L.tippen}</span><small>${st.tippen ? L.an : L.aus2}</small></button><button id="off"><span>${L.offline}</span><small>${L.offU}</small></button><button id="sich"><span>${SICHER.titel}</span></button></div><h4 id="kla">${L.musik}</h4><div class="liste" role="radiogroup" aria-labelledby="kla">${Object.entries(L.klaenge).map(([k, n]) => `<button role="radio" data-m="${k}" aria-checked="${(st.musik ? st.klang : "") === k}"><span>${n}</span></button>`).join("")}</div><h4 id="schr">${L.schrift}</h4><div class="liste" role="radiogroup" aria-labelledby="schr">${Object.entries(L.schriften).map(([k, n]) => `<button role="radio" data-f="${k}" aria-checked="${st.schrift === k}"><b class="probe" lang="zh" data-schrift="${k}">学中文</b><span>${n}</span></button>`).join("")}</div><p style="font-size:14px;color:var(--leise);margin-top:18px">${L.recht}</p>`);
  an(b, "#spr", () => { sprache(st.lang === "de" ? "en" : "de"); start(); einstellungen(); }); an(b, "#tip", () => { st.tippen = !st.tippen; sichere(); einstellungen(); }); an(b, "#off", offline); an(b, "#sich", () => { const s = blattAuf(SICHER.titel, "<div></div>"); SICHER.zeige(s.querySelector("div:last-child"), "haupt", "neben", start); });
  b.querySelectorAll("[data-m]").forEach(k => k.onclick = () => { // sofort anhören, das Blatt bleibt offen
    const m = k.dataset.m; st.musik = !!m; if (m) st.klang = m; if (m && !st.ton) { st.ton = true; const t = $("#ton"); if (t) { t.innerHTML = I.laut; t.setAttribute("aria-pressed", true); } } sichere(); Musik.aus(); if (m) { klangAn(); if (ac) Musik.an(ac); }
    b.querySelectorAll("[data-m]").forEach(q => q.setAttribute("aria-checked", q === k)); });
  b.querySelectorAll("[data-f]").forEach(k => k.onclick = () => { st.schrift = k.dataset.f; sichere(); setzeSchrift(); b.querySelectorAll("[data-f]").forEach(q => q.setAttribute("aria-checked", q === k)); });
}
const SICHER = Sicherung("yunkai", "Yúnkāi", st, WORT, sichere, ["daily", "runden", "wische", "klar", "eigen"]);
let laedt = false;
async function offline() {
  if (laedt) return; laedt = true; const melde = t => { const s = $("#off small"); if (s) s.textContent = t; };
  try {
    if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});
    const c = await caches.open("medien-yunkai"), alle = [...new Set([...ALLE.flatMap(w => [`a/${w.k}.mp3${TONSTAND}`, bildUrl(w)]), ...Object.keys(SAETZE).filter(k => SAETZE[k][4] !== 0).map(k => `a/${k}.mp3${TONSTAND}`), ...(window.LEBEN && LEBEN.gl ? LEBEN.dateien() : THEMEN.map(t => inselBild(t.id)))])].map(u => new URL(u, location.href).href), da = new Set((await c.keys()).map(r => r.url)), rest = alle.filter(u => !da.has(u)); let n = alle.length - rest.length, fehl = 0;
    await Promise.all(Array.from({ length: 8 }, async () => { for (let u; (u = rest.pop()); ) { try { const r = await fetch(u); if (!r.ok) throw 0; await c.put(u, r); n++; } catch { fehl++; } if (n % 20 === 0) melde(L.offL(n, alle.length)); } }));
    melde(fehl ? L.offX : L.offF);
  } catch { melde(L.offX); } laedt = false;
}

/* Runde fertig: Insel-Auftritt und Ergebnis mit Wischen nach unten schließen */
{
  let z = null; const ziel = () => app.querySelector(".ende") ? { e: app.firstChild, knopf: "#zu" } : app.querySelector(".insel #weiter") ? { e: app.querySelector(".fuss"), knopf: "#weiter" } : null;
  addEventListener("touchstart", e => { const q = blatt.hidden && e.touches.length === 1 && ziel(); z = q && app.firstChild.scrollTop <= 0 ? { ...q, x: e.touches[0].clientX, y: e.touches[0].clientY, t: e.timeStamp, d: 0, zieht: false } : null; }, { passive: true });
  addEventListener("touchmove", e => {
    if (!z) return; const x = e.touches[0].clientX - z.x, y = e.touches[0].clientY - z.y;
    if (!z.zieht) { if (Math.hypot(x, y) < 8) return; if (y <= Math.abs(x)) return z = null; z.zieht = true; }
    if (e.cancelable) e.preventDefault(); z.d = Math.max(0, y); z.e.style.animation = "none"; z.e.style.transform = `translateY(${z.d}px)`; z.e.style.opacity = Math.max(.2, 1 - z.d / 700);
  }, { passive: false });
  const los = ab => async e => {
    const q = z; z = null; if (!q || !q.zieht) return; if (e.cancelable) e.preventDefault(); const jetzt = { transform: `translateY(${q.d}px)`, opacity: q.e.style.opacity }, ms = Himmel.ruhig.matches ? 1 : 200, weit = !ab && (q.d > 90 || q.d > 30 && q.d / (e.timeStamp - q.t) > .35);
    await q.e.animate([jetzt, weit ? { transform: `translateY(${innerHeight}px)`, opacity: 0 } : { transform: "none", opacity: 1 }], { duration: ms, easing: "ease-out", fill: weit ? "forwards" : "none" }).finished.catch(() => {});
    const k = $(q.knopf, app); if (weit && q.e.isConnected && k) k.click(); else q.e.style.transform = q.e.style.opacity = "";
  };
  addEventListener("touchend", los(false)); addEventListener("touchcancel", los(true));
}

/* ---------- Wege ---------- */
document.addEventListener("click", e => { if (e.target.closest("[data-zurueck]")) gehe(""); });
function zeige() {
  if (!blatt.hidden) blattZu(); const h = location.hash;
  if (h === "#himmel") return runde ? spielSeite() : (history.replaceState(null, "", location.pathname), start());
  runde = null; if (h === "#sterne") sternSeite(); else if (h === "#insel") inselSeite(); else if (h === "#stern") eigenSeite(); else if (h === "#post") post(); else if (h.startsWith("#p=")) brief(h.slice(3)); else start();
}
addEventListener("hashchange", zeige); if (VORSCHAU) inselSeite([...THEMEN].filter(t => ["wohnung", "tiere", "sehenswertes"].includes(t.id)), () => gehe("#stern")); else zeige();
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});

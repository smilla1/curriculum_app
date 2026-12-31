/* Lernstand als Datei sichern und wieder laden. Gemeinsam für Yúnkāi, Pèng und Dēnghǎi (dort über ../yunkai/sicherung.js).
   In der Datei stehen nur Lernstand und Zähler, keine Einstellungen. Beim Laden wird zusammengeführt, es geht nichts verloren:
   je Wort zählt der spätere Termin, bei Zählern der höhere Wert. */
"use strict";
window.Sicherung = (app, name, st, wort, sichere, extra = []) => {
  const T = {
    de: { titel: "Lernstand sichern", text: "Dein Lernstand liegt nur in diesem Browser. Sichere ihn als Datei, dann kannst du ihn später oder auf einem anderen Gerät wieder laden.", datei: "Als Datei sichern", laden: "Datei laden", da: n => `Datei erstellt: ${n}`, ab: "Abgebrochen.", nein: "Sichern hat nicht geklappt.", leer: "Du hast noch keine Wörter gelernt, es gibt nichts zu sichern.", geladen: n => n === 0 ? "Geladen. Hier war schon alles auf diesem Stand." : n === 1 ? "Geladen: 1 Wort übernommen." : `Geladen: ${n} Wörter übernommen.`, falsch: `Das ist keine Sicherungsdatei von ${name}.` },
    en: { titel: "Back up progress", text: "Your progress lives only in this browser. Save it as a file and you can load it again later or on another device.", datei: "Save as file", laden: "Load file", da: n => `File created: ${n}`, ab: "Canceled.", nein: "Saving did not work.", leer: "You haven't learned any words yet, there is nothing to save.", geladen: n => n === 0 ? "Loaded. Everything here was already up to date." : n === 1 ? "Loaded: 1 word added." : `Loaded: ${n} words added.`, falsch: `This is not a backup file from ${name}.` } };
  const t = () => T[st.lang] || T.de, ganz = (x, a, b) => Number.isInteger(x) && x >= a && x <= b;
  const tag = () => { const d = new Date(), z = x => String(x).padStart(2, "0"); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`; };
  async function schreibe() {
    if (!Object.keys(st.w).length) return t().leer;
    const titel = `${app}_${st.lang === "de" ? "Lernstand" : "progress"}_${tag()}.json`, inhalt = { app, version: 1, w: st.w }; extra.forEach(k => { inhalt[k] = st[k]; });
    const datei = new File([JSON.stringify(inhalt)], titel, { type: "application/json" });
    if (matchMedia("(pointer: coarse)").matches && navigator.canShare && navigator.canShare({ files: [datei] })) try { await navigator.share({ files: [datei] }); return t().da(titel); } catch (e) { if (e.name === "AbortError") return t().ab; } // sonst als Download
    try { const a = document.createElement("a"); a.href = URL.createObjectURL(datei); a.download = titel; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); return t().da(titel); } catch { return t().nein; }
  }
  function uebernimm(d) { // gibt die Zahl der übernommenen Wörter zurück, wirft bei fremden Dateien
    if (!d || d.app !== app || !d.w || typeof d.w !== "object" || Array.isArray(d.w)) throw 0; let n = 0; const ende = Math.floor(Date.now() / 864e5) + 400;
    for (const [k, v] of Object.entries(d.w)) { if (!wort.has(k) || !Array.isArray(v) || v.length > 3 || !ganz(v[0], 0, 7) || !ganz(v[1], 0, ende) || (v.length > 2 && !ganz(v[2], 0, 1e6))) continue;
      const a = st.w[k]; if (a && (a[1] > v[1] || (a[1] === v[1] && a[0] >= v[0] && (a[2] || 0) >= (v[2] || 0)))) continue; st.w[k] = v.length > 2 ? [v[0], v[1], Math.max(v[2], a && a[2] || 0)] : [v[0], v[1]]; n++; }
    for (const k of extra) if (ganz(d[k], 0, 1e9)) st[k] = Math.max(st[k] || 0, d[k]);
      else if (k === "daily" && d[k] && ganz(d[k].nr, 1, 1e5) && ganz(d[k].sek, 0, 1e6) && typeof d[k].reihe === "string" && d[k].reihe.length < 60 && !/[<>&]/.test(d[k].reihe) && d[k].nr > (st[k].nr || 0)) st[k] = { nr: d[k].nr, sek: d[k].sek, reihe: d[k].reihe };
    if (extra.includes("eigen") && !st.eigen && typeof d.eigen === "string" && /^[\u4e00-\u9fff]{1,3}$/.test(d.eigen)) st.eigen = d.eigen;
    sichere(); return n;
  }
  // Knöpfe in das Element w setzen; fertig() läuft nach dem Laden
  const zeige = (w, haupt, neben, fertig = () => {}) => {
    w.innerHTML = `<p>${t().text}</p><button class="${haupt}" data-si="datei">${t().datei}</button><button class="${neben}" data-si="laden">${t().laden}</button><input type="file" accept=".json,application/json" hidden><p role="status" data-si="meld"></p>`; w.classList.add("sicherung");
    const q = s => w.querySelector(s), melde = x => { q("[data-si=meld]").textContent = x; }, wahl = q("input");
    q("[data-si=datei]").onclick = async () => melde(await schreibe()); q("[data-si=laden]").onclick = () => wahl.click();
    wahl.onchange = async () => { const f = wahl.files[0]; if (!f) return; try { if (f.size > 5e6) throw 0; const n = uebernimm(JSON.parse(await f.text())); melde(t().geladen(n)); fertig(); } catch { melde(t().falsch); } wahl.value = ""; };
  };
  return { zeige, get titel() { return t().titel; } };
};

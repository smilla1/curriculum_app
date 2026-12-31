{
const $ = id => document.getElementById(id);
const body = document.body, audio = $("audio");
const speicher = {
  get(k, d) { try { const v = localStorage.getItem("lb-" + k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem("lb-" + k, JSON.stringify(v)); } catch {} }
};

/* ---------- Ansichten (Hash-Routing: #start, #stempel, #lektionen, #l01) ---------- */
let aktLek = null;
function zeige() {
  let h = location.hash.slice(1) || "start";
  h = trainerAnsicht(h);
  const id = document.getElementById("v-" + h) ? h : "start";
  document.querySelectorAll(".view").forEach(v => v.hidden = v.id !== "v-" + id);
  const lek = $("v-" + id).classList.contains("lektion") ? $("v-" + id) : null;
  aktLek = lek;
  $("schalter").hidden = !lek;
  $("zurueck").hidden = id === "start";
  const tr = TRAINER.includes(id);
  body.classList.toggle("trainer", tr);
  $("zurueck").textContent = tr ? "✕" : "←";
  $("zurueck").setAttribute("aria-label", tr ? "Trainer verlassen" : "Zurück");
  $("bartitel").textContent = lek ? lek.dataset.band + " · L" + lek.dataset.nr + " · " + lek.querySelector(".lkopf h1").textContent
    : $("v-" + id).dataset.titel || "学中文";
  $("ue-py").hidden = id !== "uebung";
  const ziel = suchAnsicht(id);
  if (lek) {
    const pos = speicher.get("pos", null);
    if (ziel) zeigeFund(ziel); else if (pos && pos.view === id && pos.sek) springe(pos.sek, false); else scrollTo(0, 0);
  } else scrollTo(0, id === "suche" ? suchY : 0);
  markiere();
  zeichne();
}
$("zurueck").addEventListener("click", () => {
  location.hash = body.classList.contains("trainer") ? vtHer : aktLek ? (ausSuche ? "suche" : aktLek.dataset.liste) : "start";
});
addEventListener("hashchange", zeige);

/* ---------- Abschnittsleiste ---------- */
function springe(sekId, weich = true) {
  const s = document.getElementById(sekId);
  if (s) s.scrollIntoView({ behavior: weich ? "smooth" : "auto", block: "start" });
}
document.querySelectorAll(".sekbar a").forEach(a => a.addEventListener("click", e => {
  e.preventDefault(); springe(a.dataset.sek);
}));
let tick = false;
function markiere() {
  tick = false;
  if (!aktLek) return;
  const grenze = $("bar").offsetHeight + aktLek.querySelector(".sekbar").offsetHeight + 24;
  let akt = null;
  aktLek.querySelectorAll("section").forEach(s => { if (s.getBoundingClientRect().top <= grenze) akt = s; });
  if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) akt = [...aktLek.querySelectorAll("section")].pop();
  aktLek.querySelectorAll(".sekbar a").forEach(a => {
    const on = akt && a.dataset.sek === akt.id;
    if (on && !a.classList.contains("on")) {
      const bar = a.parentElement;
      bar.scrollTo({ left: a.offsetLeft - bar.clientWidth / 2 + a.offsetWidth / 2, behavior: "smooth" });
    }
    a.classList.toggle("on", !!on);
  });
  // Nachschlagen über die Suche verschiebt „Weiterlesen“ erst, wenn man in einen anderen Abschnitt weitergeht
  if (nachschlag) { const s = akt ? akt.id : ""; if (nachschlag.sek === null) nachschlag.sek = s; if (nachschlag.sek === s) return; nachschlag = null; }
  speicher.set("pos", { view: aktLek.id.slice(2), sek: akt ? akt.id : null, label: akt ? akt.dataset.label : "Anfang" });
}
addEventListener("scroll", () => { if (!tick) { tick = true; requestAnimationFrame(markiere); } }, { passive: true });

/* ---------- Chinesische Schrift: Druckschrift, Handschrift (LXGW WenKai GB), Schnell notiert (Long Cang) ---------- */
const SCHRIFTEN = { klar: "Druckschrift", hand: "Handschrift", notiz: "Schnell notiert" };
function setzeSchrift(k) { if (!SCHRIFTEN[k]) k = "klar"; document.documentElement.dataset.schrift = k; return k; }
setzeSchrift(speicher.get("schrift", "klar"));
{
  const s = document.createElement("section"); s.className = "schriftw"; s.setAttribute("role", "radiogroup"); s.setAttribute("aria-label", "Chinesische Schrift");
  s.innerHTML = `<h2>${"Chinesische Schrift"}</h2><div>${Object.entries(SCHRIFTEN).map(([k, n]) => `<button type="button" role="radio" data-wahl="${k}"><b data-schrift="${k}" lang="zh-CN">学中文</b>${n}</button>`).join("")}</div>`;
  const zeig = k => s.querySelectorAll("button").forEach(b => b.setAttribute("aria-checked", b.dataset.wahl === k));
  s.addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    speicher.set("schrift", b.dataset.wahl); zeig(setzeSchrift(b.dataset.wahl));
  });
  zeig(document.documentElement.dataset.schrift);
  $("suchknopf").after(s);
}

/* ---------- Schalter ---------- */
const schalter = [["s-py", "py-aus", true], ["s-de", "de-aus", true], ["s-lo", "loes-an", false]];
for (const [id, klasse, umgekehrt] of schalter) {
  const b = $(id);
  const setze = an => {
    b.setAttribute("aria-pressed", an);
    body.classList.toggle(klasse, umgekehrt ? !an : an);
    speicher.set(id, an);
  };
  setze(speicher.get(id, !!umgekehrt));
  b.addEventListener("click", () => setze(b.getAttribute("aria-pressed") !== "true"));
}

/* ---------- Audio ---------- */
let akt = null; // {l, t}
const fmt = s => isFinite(s) ? Math.floor(s / 60) + ":" + String(Math.floor(s % 60)).padStart(2, "0") : "0:00";
function spiele(l, t, ab = 0) {
  const tr = (window.TRACKS[l] || {})[t];
  if (!tr) return;
  $("player").hidden = false;
  if (!akt || akt.l !== l || akt.t !== t) {
    akt = { l, t };
    audio.src = tr.datei;
    $("p-titel").textContent = tr.titel;
  }
  // Stumm springen und erst nach "seeked" hörbar machen: so ist weder der alte Abschnitt
  // noch ein halber Satz zu hören. play() muss im Tipp-Ereignis laufen (iOS).
  audio.muted = true;
  let frei = false;
  const laut = () => { if (!frei) { frei = true; audio.muted = false; } };
  const los = () => {
    audio.addEventListener("seeked", laut, { once: true });
    setTimeout(laut, 600);
    try { audio.currentTime = ab; } catch { laut(); }
  };
  if (audio.readyState >= 1) los(); else audio.addEventListener("loadedmetadata", los, { once: true });
  audio.play().catch(() => laut());
  document.querySelectorAll(".trk").forEach(b => b.classList.toggle("on", +b.dataset.track === t));
}
document.addEventListener("click", e => {
  const b = e.target.closest(".tbtn, .trk");
  if (b) { spiele(lekNr(b), +b.dataset.track, 0); return; }
  const z = e.target.closest("[data-t]");
  if (z) spiele(lekNr(z), +z.dataset.track, +z.dataset.t);
});
const lekNr = el => el.closest(".lektion").dataset.l;
$("p-play").addEventListener("click", () => { audio.paused ? audio.play().catch(() => {}) : audio.pause(); });
const spring = d => { if (!isFinite(audio.duration)) return; audio.currentTime = Math.min(Math.max(0, audio.currentTime + d), audio.duration - 0.1); };
$("p-zur").addEventListener("click", () => spring(-10));
$("p-vor").addEventListener("click", () => spring(30));
let zieht = false;
$("p-pos").addEventListener("input", () => { zieht = true; $("p-zeit").textContent = fmt(audio.duration * $("p-pos").value / 100); });
$("p-pos").addEventListener("change", () => { zieht = false; if (isFinite(audio.duration)) audio.currentTime = audio.duration * $("p-pos").value / 100; });
const IC_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';
const IC_PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>';
audio.addEventListener("play", () => { $("p-play").innerHTML = IC_PAUSE; $("p-play").setAttribute("aria-label", "Pause"); });
audio.addEventListener("pause", () => { $("p-play").innerHTML = IC_PLAY; $("p-play").setAttribute("aria-label", "Abspielen"); });
audio.addEventListener("timeupdate", () => markiereSatz(false));
// Nach einem Sprung (−10, +30, Schieberegler, Satz antippen) sofort umsetzen und den Satz zeigen
audio.addEventListener("seeked", () => markiereSatz(true));
function markiereSatz(sprung) {
  const c = audio.currentTime;
  if (!zieht && isFinite(audio.duration)) { $("p-pos").value = c / audio.duration * 100; $("p-zeit").textContent = fmt(c); }
  // aktuellen Satz markieren
  let treffer = null;
  if (akt) document.querySelectorAll(`.lektion[data-l="${akt.l}"] [data-t][data-track="${akt.t}"]`).forEach(z => { if (+z.dataset.t <= c + 0.05) treffer = z; });
  document.querySelectorAll(".akt").forEach(z => { if (z !== treffer) z.classList.remove("akt"); });
  if (treffer && (sprung || !treffer.classList.contains("akt"))) {
    treffer.classList.add("akt");
    mitscrollen(treffer, sprung);
  }
}
// Autoscroll: den gesprochenen Satz sichtbar halten. Pausiert 4 s, nachdem man selbst gescrollt hat.
let selbst = 0;
// nur echtes Scrollen zählt, nicht das Tippen auf Player-Tasten
for (const ev of ["touchmove", "wheel"]) addEventListener(ev, () => { selbst = Date.now(); }, { passive: true });
function mitscrollen(z, sprung) {
  if (!sprung && (audio.paused || Date.now() - selbst < 4000)) return;
  const r = z.getBoundingClientRect();
  const oben = $("bar").offsetHeight + (aktLek ? aktLek.querySelector(".sekbar").offsetHeight : 0);
  const unten = innerHeight - $("unten").offsetHeight;
  if (r.top < oben + 8 || r.bottom > unten - 8) {
    const ziel = scrollY + r.top - oben - Math.max(16, (unten - oben - r.height) / 3);
    scrollTo({ top: ziel, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  }
}
audio.addEventListener("ended", () => document.querySelectorAll(".akt").forEach(z => z.classList.remove("akt")));

/* ---------- Fortschritt (nur lokal gespeichert) ----------
   sek: gelesene Abschnitte je Lektion, fertig: Datum des Stempels je Lektion, tage: Lerntage */
const fort = Object.assign({ sek: {}, fertig: {}, tage: [] }, speicher.get("fort", {}));
const LEK = [...document.querySelectorAll(".view.lektion")].map(v => ({
  id: v.id.slice(2), nr: v.dataset.nr, band: v.dataset.band, v,
  zh: v.querySelector(".lkopf h1").textContent, py: v.querySelector(".lkopf .py").textContent, de: v.querySelector(".lkopf .de").textContent,
  // Lösungen und Abschluss zählen nicht als Lesestoff
  sek: [...v.querySelectorAll("section")].filter(s => !/-(loesungen|abschluss)$/.test(s.id))
    .map(s => ({ el: s, k: s.id.split("-").pop(), label: s.dataset.label }))
}));
const lekZu = id => LEK.find(l => l.id === id);
const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const HAKEN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
const tagVor = d => { const t = new Date(); t.setHours(12, 0, 0, 0); t.setDate(t.getDate() - d); return t; };
const tagKey = t => t.getFullYear() + "-" + String(t.getMonth() + 1).padStart(2, "0") + "-" + String(t.getDate()).padStart(2, "0");
const gelernt = d => fort.tage.includes(tagKey(tagVor(d)));
const gelesen = l => l.sek.filter(s => (fort.sek[l.id] || []).includes(s.k)).length;
const anzahl = ls => ls.filter(l => fort.fertig[l.id]).length;
const sichern = () => speicher.set("fort", fort);
function heuteGelernt() { const k = tagKey(new Date()); if (!fort.tage.includes(k)) fort.tage.push(k); }

// Lerntage in Folge. Ein freier Tag unterbricht nicht, wenn der letzte freie Tag mindestens 7 Tage entfernt ist.
function serie() {
  let n = 0, frei = -7;
  for (let d = gelernt(0) ? 0 : 1; ; d++) {
    if (gelernt(d)) n++;
    else if (d - frei >= 7 && gelernt(d + 1)) frei = d;
    else return n;
  }
}
// Aktuelle Lektion: die zuletzt gelesene, sonst die nächste ohne Stempel
function aktuelle() {
  const pos = speicher.get("pos", null), i = pos ? LEK.findIndex(l => l.id === pos.view) : -1;
  if (i >= 0 && !fort.fertig[LEK[i].id]) return LEK[i];
  return LEK.slice(i + 1).find(l => !fort.fertig[l.id]) || LEK.find(l => !fort.fertig[l.id]) || null;
}
const segs = l => `<span class="segs">${l.sek.map(s => `<i class="${(fort.sek[l.id] || []).includes(s.k) ? "an" : ""}"></i>`).join("")}</span>`;
const balken = (a, b) => `<span class="balken"><i style="width:${a / b * 100}%"></i></span>`;

function zeichne() {
  const jetzt = aktuelle();
  document.querySelectorAll("[data-s]").forEach(e => {
    const da = !!fort.fertig[e.dataset.s], akt = jetzt && jetzt.id === e.dataset.s;
    e.classList.toggle("da", da); e.classList.toggle("jetzt", !!akt);
    if (e.dataset.nr) e.setAttribute("aria-label", `Lektion ${e.dataset.nr}, ${e.dataset.de}, ${da ? "abgeschlossen" : akt ? "aktuell" : "offen"}`);
  });
  document.querySelectorAll("[data-f]").forEach(e => {
    const l = lekZu(e.dataset.f), g = gelesen(l);
    e.innerHTML = fort.fertig[l.id] ? "Abgeschlossen" : g ? segs(l) + `${g} von ${l.sek.length} Abschnitten` : "";
  });
  zeichneStart(jetzt); zeichneHeft(); zeichneVok(); zeichneTippen();
  if (aktLek) zeichneAbschluss(false);
}
function zeichneStart(l) {
  const pos = speicher.get("pos", null), w = $("weiter");
  if (l) {
    const hier = pos && pos.view === l.id;
    w.href = "#" + l.id;
    w.innerHTML = `${hier ? "Weiterlesen" : anzahl(LEK) ? "Nächste Lektion" : "Loslegen"} · ${esc(l.band)} · Lektion ${l.nr}<b>${esc(l.zh)}</b>` +
      (hier ? "Zuletzt: " + esc(pos.label || "Anfang") : esc(l.de)) + segs(l);
  } else { w.href = "#stempel"; w.innerHTML = `<b>Beide Bände geschafft</b>${LEK.length} von ${LEK.length} Stempeln`; }
  const s = serie(), tage = [6, 5, 4, 3, 2, 1, 0].map(d => `<div><i class="${gelernt(d) ? "an" : d ? "" : "offen"}">${gelernt(d) ? HAKEN : ""}</i>${
    d ? ["So", "Mo", "Di", "Mi", "Do", "Fr", "Sa"][tagVor(d).getDay()] : "Heute"}</div>`).join("");
  $("serie").innerHTML = `<div class="z"><b>${s ? s + (s === 1 ? " Lerntag" : " Tage in Folge") : "Noch keine Serie"}</b><span class="klein">${gelernt(0) ? "Heute erledigt" : "Heute offen"}</span></div><div class="tage">${tage}</div>`;
  $("hzahl").textContent = `${anzahl(LEK)} von ${LEK.length}`;
  const reihe = document.querySelector(`.sband [data-s="${(l || LEK[LEK.length - 1]).id}"]`).parentElement;
  $("hreihe").innerHTML = [...reihe.querySelectorAll(".siegel")].map(e => `<span class="${e.className.replace("gew", "")}">${e.textContent}</span>`).join("");
  document.querySelectorAll(".band[data-pfx]").forEach(b => {
    const ls = bandLek(b.dataset.pfx);
    b.querySelector(".balken i").style.width = anzahl(ls) / ls.length * 100 + "%";
    b.querySelector(".bi").textContent = `${anzahl(ls)} von ${ls.length} Lektionen`;
  });
}
const bandLek = pfx => LEK.filter(l => l.id.replace(/l\d+$/, "") === pfx);

/* Stempelheft */
let heftBand = null, gewaehlt = null;
function zeichneHeft() {
  if (heftBand === null) { const l = aktuelle(); heftBand = l ? l.id.replace(/l\d+$/, "") : ""; }
  const baende = [...document.querySelectorAll(".sband")];
  $("swahl").innerHTML = baende.map(b => { const ls = bandLek(b.dataset.pfx);
    return `<button data-pfx="${b.dataset.pfx}" aria-pressed="${b.dataset.pfx === heftBand}">${b.dataset.kurz} · ${anzahl(ls)}/${ls.length}</button>`; }).join("");
  baende.forEach(b => {
    b.hidden = b.dataset.pfx !== heftBand;
    b.querySelectorAll(".reihe").forEach(r => {
      const alle = r.children.length, da = r.querySelectorAll(".da").length, z = r.previousElementSibling.querySelector(".bz");
      z.textContent = da === alle ? "komplett" : `${da}/${alle}`; z.classList.toggle("voll", da === alle);
    });
  });
  const info = $("sinfo"), e = gewaehlt && document.querySelector(`.sband:not([hidden]) [data-s="${gewaehlt}"]`);
  document.querySelectorAll(".siegel.gew").forEach(x => x.classList.remove("gew"));
  info.hidden = !e;
  if (!e) return;
  e.classList.add("gew");
  e.parentElement.after(info);
  const l = lekZu(gewaehlt), d = fort.fertig[l.id];
  info.innerHTML = `<span class="zh">${esc(e.dataset.zh)}</span> <span class="pyi">${esc(e.dataset.py)}</span><br>Lektion ${l.nr} · ${esc(e.dataset.de)}<br>
    <span class="klein">${d ? "Gestempelt am " + d.split("-").reverse().map(Number).join(".") : `${gelesen(l)} von ${l.sek.length} Abschnitten gelesen`}</span><br><a href="#${l.id}">Lektion öffnen →</a>`;
}
$("v-stempel").addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  if (b.dataset.s) gewaehlt = gewaehlt === b.dataset.s ? null : b.dataset.s;
  else heftBand = b.dataset.pfx;
  zeichneHeft();
  if (!b.dataset.s) document.querySelector(`#swahl [data-pfx="${heftBand}"]`).focus({ preventScroll: true });
});

/* Lektionsende: Abschnitte abhaken, Stempel setzen */
function zeichneAbschluss(neu) {
  const l = lekZu(aktLek.id.slice(2)), box = aktLek.querySelector(".abschluss"), da = !!fort.fertig[l.id];
  const siegel = document.querySelector(`.sband [data-s="${l.id}"]`), z = siegel.textContent;
  box.classList.toggle("fertig", da);
  if (da) {
    const reihe = [...siegel.parentElement.children], voll = reihe.filter(e => fort.fertig[e.dataset.s]).length;
    const block = siegel.parentElement.previousElementSibling.firstChild.textContent.split(" ")[0], ls = bandLek(l.id.replace(/l\d+$/, ""));
    box.innerHTML = `<div class="ziel"><div class="siegel da ${neu ? "neu" : ""}" aria-hidden="true">${z}</div><h3>Lektion ${l.nr} geschafft</h3><p>${esc(l.zh)} · ${esc(l.py)}</p></div>
      <div class="werte"><div><div class="w"><span>Block ${block}${voll === reihe.length ? " komplett" : ""}</span><b>${voll} von ${reihe.length}</b></div>${balken(voll, reihe.length)}</div>
      <div><div class="w"><span>${esc(l.band)}</span><b>${anzahl(ls)} von ${ls.length}</b></div>${balken(anzahl(ls), ls.length)}</div>
      <div class="w"><span>Lerntage in Folge</span><b>${serie()}</b></div></div><button class="leise" data-zurueck>Stempel zurücknehmen</button>`;
  } else {
    const rest = l.sek.length - gelesen(l);
    box.innerHTML = `<div class="ziel"><div class="siegel jetzt" aria-hidden="true">${z}</div><h3>${rest ? `Noch ${rest} ${rest === 1 ? "Abschnitt" : "Abschnitte"}` : "Alles gelesen"}</h3></div>
      <div class="check">${l.sek.map(s => `<button data-k="${s.k}" aria-pressed="${(fort.sek[l.id] || []).includes(s.k)}">${esc(s.label)}</button>`).join("")}</div>
      <button class="gross" data-stempel>Lektion abschließen</button>`;
  }
}
const abgewaehlt = new Set(); // von Hand entfernte Haken in dieser Sitzung nicht automatisch wieder setzen
function abschnitt(l, k, an) {
  const alt = fort.sek[l.id] || [];
  fort.sek[l.id] = an ? [...new Set([...alt, k])] : alt.filter(x => x !== k);
  if (an) heuteGelernt(); else abgewaehlt.add(l.id + k);
  sichern(); zeichne();
}
document.querySelector("main").addEventListener("click", e => {
  const b = e.target.closest(".abschluss button"); if (!b) return;
  const l = lekZu(aktLek.id.slice(2)), box = aktLek.querySelector(".abschluss");
  if (b.dataset.k) {
    abschnitt(l, b.dataset.k, b.getAttribute("aria-pressed") !== "true");
    box.querySelector(`[data-k="${b.dataset.k}"]`).focus({ preventScroll: true });
    return;
  }
  const neu = "stempel" in b.dataset;
  if (neu) { fort.fertig[l.id] = tagKey(new Date()); heuteGelernt(); } else delete fort.fertig[l.id];
  sichern(); zeichne();
  if (neu) zeichneAbschluss(true);
  box.querySelector(neu ? ".leise" : ".gross").focus({ preventScroll: true });
  if (neu) box.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
});
// Ein Abschnitt gilt als gelesen, wenn sein Ende 2 s im Bild steht (Durchspringen zählt nicht)
const verweil = new Map();
setInterval(() => {
  if (!aktLek || document.hidden) { verweil.clear(); return; }
  const l = lekZu(aktLek.id.slice(2)), unten = innerHeight - $("unten").offsetHeight, oben = $("bar").offsetHeight + aktLek.querySelector(".sekbar").offsetHeight;
  if (fort.fertig[l.id]) return;
  for (const s of l.sek) {
    const key = l.id + s.k, y = s.el.getBoundingClientRect().bottom;
    if (y < oben || y > unten || abgewaehlt.has(key) || (fort.sek[l.id] || []).includes(s.k)) { verweil.delete(key); continue; }
    const n = (verweil.get(key) || 0) + 1;
    verweil.set(key, n);
    if (n >= 4) { verweil.delete(key); abschnitt(l, s.k, true); }
  }
}, 500);
// Tageswechsel, während die App im Hintergrund liegt
document.addEventListener("visibilitychange", () => { if (!document.hidden) zeichne(); });

/* ---------- Vokabeltrainer ----------
   Lernstand in lb-vok: { "汉字|pinyin": [Stufe, fällig am] }. Stufe 0 = zuletzt nicht gewusst. */
const TRAINER = ["trainer", "frage", "fertig", "uebung", "ergebnis"];
const ABSTAND = [1, 1, 3, 7, 16, 35]; // Tage bis zur nächsten Abfrage je Stufe
const vok = speicher.get("vok", {});
const WOERTER = LEK.map(l => ({ l, w: [...l.v.querySelectorAll(".vok li[data-b]")].map(li => {
  const zh = li.querySelector(".vz").textContent, py = li.querySelector(".py").textContent;
  const [a, b, c, d] = li.dataset.b.split(",").map(Number);
  return { zh, py, de: li.querySelector(".vd").firstChild.textContent, key: zh + "|" + py, datei: window.TRACKS[l.v.dataset.l][3].datei, ton: { de: [a, b], zh: [c, d] } };
}) }));
const ALLE = [...new Map(WOERTER.flatMap(x => x.w).map(w => [w.key, w])).values()]; // jedes Wort einmal
const tagIn = n => tagKey(tagVor(-n));
const faellig = w => !!vok[w.key] && vok[w.key][1] <= tagKey(new Date());
let vtPos = null; // Vokabelliste, aus der der Trainer gestartet wurde
let vtHer = "start", vtLauf = 0, vtHalt = false, urteil = null, runde = null;
let vtNr = 0, vtOffen = false; // laufende Frage, Lösung noch verdeckt

// wird von zeige() bei jedem Ansichtswechsel gerufen
function trainerAnsicht(h) {
  if ((h === "frage" || h === "fertig") && !runde) h = "trainer";
  if ((h === "uebung" || h === "ergebnis") && !ueRunde) h = "start";
  if (h !== "frage") { vtLauf++; mikAus(); wachAus(); if (h !== "uebung") { stumm(); sp.pause(); } kontextZu(); }
  if (TRAINER.includes(h)) { audio.pause(); $("player").hidden = true; }
  else if (vtPos && vtPos.view === h && body.classList.contains("trainer")) speicher.set("pos", vtPos); // beim Verlassen genau dorthin zurück
  if (!TRAINER.includes(h)) vtHer = document.getElementById("v-" + h) ? h : "start";
  if (h === "trainer") vtFormular();
  $("vt-zurueck").textContent = /l\d+$/.test(vtHer) ? "Zurück zur Lektion" : "Zurück";
  return h;
}

/* Zähler auf Startseite und in der Lektion */
function zeichneVok() {
  const heute = ALLE.filter(faellig).length, geuebt = ALLE.filter(w => vok[w.key]);
  const sitzt = geuebt.filter(w => !faellig(w) && vok[w.key][0] >= 3).length, lernt = geuebt.length - heute - sitzt;
  $("vzahl").textContent = heute ? heute + " fällig" : geuebt.length ? "Heute nichts fällig" : "Noch nicht begonnen";
  $("vbalken").innerHTML = [[sitzt, "jade"], [lernt, "grau"], [heute, "gold"]].map(([n, f]) => `<i style="width:${n / ALLE.length * 100}%;background:var(--${f})"></i>`).join("");
  $("vleg").innerHTML = `<span><b>${sitzt}</b> sitzen</span><span><b>${lernt}</b> in Übung</span><span><b>${heute}</b> fällig</span><span><b>${ALLE.length - geuebt.length}</b> neu</span>`;
  if (aktLek) {
    const w = WOERTER.find(x => x.l.v === aktLek).w, f = w.filter(faellig).length, neu = w.filter(x => !vok[x.key]).length;
    aktLek.querySelector(".ueben span").textContent = [f && f + " fällig", neu && neu + " neu"].filter(Boolean).join(" · ") || "nichts fällig";
  }
}

/* Auswahlseite */
const vtEinst = Object.assign({ r: "de", a: "pau", anz: "20", pause: "4", max: "8", ruhe: "900", sens: "5" }, speicher.get("vt", {}));
let vtWahl = { lek: null, w: null };
document.querySelector("main").addEventListener("click", e => {
  const b = e.target.closest("[data-ueben]");
  if (!b) return;
  vtWahl = { lek: b.dataset.ueben || null, w: null };
  vtPos = aktLek && { view: aktLek.id.slice(2), sek: b.closest("section").id, label: "Vokabeln" };
});
$("vt-lek").innerHTML = LEK.map(l => `<option value="${l.id}">${esc(l.band)} · ${l.nr}. ${esc(l.zh)} – ${esc(l.de)}</option>`).join("");
for (const k of ["r", "a"]) document.querySelectorAll(`#vt-form [name=${k}]`).forEach(i => i.checked = i.value === vtEinst[k]);
for (const k of ["anz", "pause", "max", "ruhe", "sens"]) $("vt-" + k).value = vtEinst[k];
const vtMenge = () => {
  const w = WOERTER.find(x => x.l.id === $("vt-lek").value).w;
  return { n: w.filter(x => !vok[x.key] || faellig(x)), l: w, f: ALLE.filter(faellig) };
};
function vtFormular() {
  const ohneLek = !vtWahl.lek;
  $("vt-lek").value = vtWahl.lek || (aktuelle() || LEK[0]).id;
  const m = vtMenge();
  vtWahl.lek = $("vt-lek").value;
  vtWahl.w = ohneLek && m.f.length ? "f" : vtWahl.w && m[vtWahl.w].length ? vtWahl.w : m.n.length ? "n" : "l";
  vtZahlen();
}
function vtZahlen() {
  const m = vtMenge(), zahl = n => n === 1 ? "1 Wort" : n + " Wörter";
  if (!m[vtWahl.w].length) vtWahl.w = m.n.length ? "n" : "l";
  $("vt-zn").textContent = m.n.length ? zahl(m.n.length) + " aus dieser Lektion" : "gerade keine in dieser Lektion";
  $("vt-zl").textContent = zahl(m.l.length) + ", auch noch nicht fällige";
  $("vt-zf").textContent = m.f.length ? zahl(m.f.length) + " aus allen Lektionen" : "gerade keine";
  for (const k of ["n", "l", "f"]) { const i = $("vt-w-" + k); i.disabled = !m[k].length; i.checked = k === vtWahl.w; }
  $("vt-pause-t").textContent = vtEinst.pause + " Sekunden";
  $("vt-start").textContent = "Start · " + zahl(Math.min(m[vtWahl.w].length, +vtEinst.anz));
}
$("vt-form").addEventListener("change", () => {
  const f = new FormData($("vt-form"));
  vtEinst.r = f.get("r"); vtEinst.a = f.get("a");
  for (const k of ["anz", "pause", "max", "ruhe", "sens"]) vtEinst[k] = $("vt-" + k).value;
  speicher.set("vt", vtEinst);
  vtWahl = { lek: $("vt-lek").value, w: f.get("w") };
  vtZahlen();
});
const mische = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
$("vt-form").addEventListener("submit", e => {
  e.preventDefault();
  // bei begrenzter Runde zuerst Fälliges, dann der Rest, jeweils zufällig ausgewählt
  const w = mische([...vtMenge()[vtWahl.w]]).sort((a, b) => faellig(b) - faellig(a)).slice(0, +vtEinst.anz);
  runde = { ...vtEinst, q: mische(w), n: w.length, ok: 0, fehl: new Set() };
  vtTon(); // muss im Tipp laufen (iOS)
  location.hash = "frage";
  ablauf();
});
$("vt-neu").addEventListener("click", () => { location.replace("#trainer"); });
$("vt-zurueck").addEventListener("click", () => { location.hash = vtHer; });

/* Ton: nur das Stück MP3 des Wortes laden und über ein <audio>-Element spielen. Web Audio bleibt auf dem iPhone nach einem
   App-Wechsel oft stumm und dient nur noch dem Mikrofon. Das Element muss im Tipp starten, danach darf es allein weiterspielen. */
const RB = 144; // 48 kbit/s, 24 kHz, mono: 144 Byte je MP3-Rahmen (24 ms)
let ac = null, vq = null, spUrl = null;
const sp = new Audio(), tonCache = new Map();
const leer = n => { const u = new Uint8Array(n * RB); for (let i = 0; i < n; i++) u.set([0xff, 0xf3, 0x64, 0xc4], i * RB); return u; }; // leere Rahmen = Stille
function spQuelle(...stuecke) {
  if (spUrl) URL.revokeObjectURL(spUrl);
  sp.src = spUrl = URL.createObjectURL(stuecke[0] instanceof Blob ? stuecke[0] : new Blob(stuecke, { type: "audio/mpeg" }));
  return sp.play();
}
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
}
function mikKontext() {
  if (!ac || ac.state === "closed") {
    ac = new (window.AudioContext || window.webkitAudioContext)();
    const o = ac.createOscillator(), g = ac.createGain();
    o.frequency.value = 30; g.gain.value = .0002; o.connect(g).connect(ac.destination); o.start();
  }
  if (ac.state !== "running") ac.resume().catch(() => {});
  return ac;
}
function kontextZu() { if (ac && ac.state !== "closed") ac.close().catch(() => {}); ac = null; }
function vtTon() { tonAn(); if (runde && runde.a === "mic") mikKontext(); }
function spClip(bytes) { sp.loop = false; spQuelle(leer(4), bytes, leer(4)).catch(() => {}); return vq = { aus: false }; }
function stumm() { if (vq) { vq.aus = true; vq = null; brummen(); } }
sp.addEventListener("ended", () => { if (vq) { vq.aus = true; if (location.hash === "#uebung") stumm(); } });
/* App verlassen: Trainer hält an und gibt Ton und Mikrofon frei. Weiter geht es mit einem Tipp, nur dann erlaubt iOS den Ton sicher. */
document.addEventListener("visibilitychange", () => {
  if (!document.hidden) return;
  if (location.hash === "#uebung") { vq = null; sp.pause(); }
  if (location.hash !== "#frage" || !runde) return;
  vtHalt = true; vtHaltTaste(); sp.pause(); mikAus(); kontextZu();
});
function ton(w, spr) {
  const [a, b] = w.ton[spr], k = w.datei + a;
  if (!tonCache.has(k)) {
    if (tonCache.size > 60) tonCache.delete(tonCache.keys().next().value);
    const p = fetch(w.datei, { headers: { Range: `bytes=${a}-${b - 1}` } }).then(async r => {
      if (!r.ok) throw new Error(r.status);
      const buf = await r.arrayBuffer();
      return new Uint8Array(r.status === 206 ? buf : buf.slice(a, b));
    });
    p.catch(() => tonCache.delete(k)); // beim nächsten Mal neu versuchen
    tonCache.set(k, p);
  }
  return tonCache.get(k);
}
async function sprich(w, spr, id) {
  if (id !== vtLauf || urteil) return;
  let buf;
  try { buf = await ton(w, spr); $("vt-meld").textContent = ""; }
  catch { $("vt-meld").textContent = "Ton nicht geladen. Bist du offline?"; await warte(1500, id); return; }
  while (vtHalt && id === vtLauf && !urteil) await nap(50);
  if (id !== vtLauf || urteil) return;
  const q = spClip(buf);
  for (let n = 1; id === vtLauf && !urteil && !q.aus && !sp.error; n++) {
    if (!vtHalt && sp.paused && !sp.ended && n % 15 === 0) sp.play().catch(() => {}); // nach Anruf o. Ä.
    await nap(30);
  }
  if (vq === q) stumm();
}
// wartet auf eine Taste oder Tippen
async function bisUrteil(id) { while (id === vtLauf && !urteil) await nap(30); }
// wartet, hält bei Pause an, bricht bei Urteil oder Ausstieg ab
async function warte(ms, id) { for (let t = 0; t < ms;) { if (id !== vtLauf || urteil) return; await nap(50); if (!vtHalt) t += 50; } }

/* Mikrofon: erkennt nur, ob und wie lange gesprochen wird */
let strom = null, mikQ = null;
function mikAus() {
  if (!strom) return;
  strom.getTracks().forEach(t => t.stop()); if (mikQ) mikQ.disconnect(); strom = mikQ = null;
  sitzung("playback");
}
async function hoere(id) { // endet nach der Antwort, nach langer Stille oder bei Abbruch
  const nr = vtNr, weg = () => id !== vtLauf || nr !== vtNr || urteil; // nr: Frage inzwischen aufgedeckt
  sitzung("play-and-record");
  let s;
  try { s = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true } }); }
  catch (e) { sitzung("playback"); throw e; }
  if (weg()) { s.getTracks().forEach(t => t.stop()); if (nr === vtNr) sitzung("playback"); return; }
  strom = s;
  const neustart = async () => { // Mikrofon war weg (App-Wechsel): nach der Pause von vorn zuhören
    if (strom === s) mikAus(); else s.getTracks().forEach(t => t.stop());
    while (vtHalt && !weg()) await nap(50);
    if (!weg()) return hoere(id);
  };
  if (vtHalt) return neustart();
  if (mikKontext().state !== "running") await Promise.race([ac.resume().catch(() => {}), nap(800)]);
  if (weg()) return;
  if (strom !== s || vtHalt) return neustart();
  if (ac.state !== "running") throw new Error("Tonausgabe steht");
  mikQ = ac.createMediaStreamSource(s);
  const an = ac.createAnalyser(); an.fftSize = 1024; mikQ.connect(an);
  const buf = new Float32Array(an.fftSize), sens = +runde.sens;
  const pegel = () => { an.getFloatTimeDomainData(buf); let x = 0; for (const v of buf) x += v * v; return Math.sqrt(x / buf.length); };
  let grund = 0, n = 0;
  for (; n < 10 && !weg(); n++) { await nap(25); grund += pegel(); }
  const grenze = Math.max(grund / n * (4 - sens * .25), .012 - sens * .0009);
  if (weg()) return;
  vtStatus("Ich höre zu …", "hoer");
  let spricht = false, laut = 0, letzte = 0, t = 0, vorher = performance.now();
  while (!weg()) {
    await nap(30);
    if (strom !== s && !weg()) return neustart();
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
  if (gewusst) { heuteGelernt(); sichern(); }
  speicher.set("vok", vok);
}
async function ablauf() {
  const id = ++vtLauf, S = runde, vonDe = S.r === "de";
  vtHalt = false; vtHaltTaste(); $("vt-meld").textContent = ""; wachAn();
  while (S.q.length) {
    const w = S.q[0], an = S.q[1]; urteil = null;
    vtOffen = true; $("vt-zeig").classList.remove("weg");
    ton(w, "de").catch(() => {}); ton(w, "zh").catch(() => {});
    if (an) { ton(an, "de").catch(() => {}); ton(an, "zh").catch(() => {}); }
    $("vt-zahl").textContent = S.ok + " von " + S.n; $("vt-fort").style.width = S.ok / S.n * 100 + "%";
    $("vt-f").className = S.r === "zh" ? "zh" : ""; $("vt-f").textContent = vonDe ? w.de : S.r === "zh" ? w.zh : "Was hörst du?";
    $("vt-l").innerHTML = ""; vtTasten(null); vtStatus("Frage");
    await sprich(w, vonDe ? "de" : "zh", id);
    if (!vonDe) { await warte(700, id); await sprich(w, "zh", id); } // Mandarin in der Frage zweimal
    if (id === vtLauf && !urteil) {
      let mik = S.a === "mic";
      if (mik) {
        vtStatus("Mikrofon …");
        try { await Promise.race([hoere(id), bisUrteil(id)]); mikAus(); if (!urteil) await nap(250); }
        catch { mik = false; if (id === vtLauf && !urteil) $("vt-meld").textContent = "Mikrofon nicht verfügbar, ich warte stattdessen " + S.pause + " s."; }
      }
      if (!mik) { vtStatus("Deine Antwort"); await warte(+S.pause * 1000, id); }
    }
    mikAus();
    if (id !== vtLauf) return;
    // Lösung: weiter geht es erst, wenn „Nochmal“ oder „Gewusst“ getippt wurde
    const frueh = urteil === "zeig" ? null : urteil; urteil = null;
    vtNr++; vtOffen = false; $("vt-zeig").classList.add("weg");
    vtTasten(frueh);
    $("vt-f").className = ""; $("vt-f").textContent = vonDe ? w.de : "";
    $("vt-l").innerHTML = `<b class="zh">${esc(w.zh)}</b><i>${esc(w.py)}</i>` + (vonDe ? "" : `<span>${esc(w.de)}</span>`);
    vtStatus("Lösung", "lsg");
    await sprich(w, vonDe ? "zh" : "de", id);
    if (frueh) await warte(1800, id); // schon vor der Lösung entschieden: Zeit zum Ansehen und Ändern
    else {
      await warte(500, id); await sprich(w, "zh", id);
      if (id === vtLauf && !urteil) vtStatus("Gewusst?", "lsg");
      await bisUrteil(id);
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
  vtWahl = { lek: vtWahl.lek, w: vtWahl.w };
  location.replace("#fertig");
}
$("vt-halt").addEventListener("click", () => { vtHalt = !vtHalt; vtHaltTaste(); if (!vtHalt) return vtTon(); sp.pause(); if (ac) ac.suspend().catch(() => {}); });
for (const [id, u] of [["vt-noch", "noch"], ["vt-gew", "gew"]]) $(id).addEventListener("click", () => {
  urteil = u; vtTasten(u);
  if (vtHalt) { vtHalt = false; vtHaltTaste(); }
  vtTon();
});

// Tippen auf die Karte deckt die Lösung sofort auf, ohne auf Ton, Pause oder Mikrofon zu warten
document.querySelector(".vt-bild").addEventListener("click", () => {
  if (!vtOffen || urteil) return;
  urteil = "zeig";
  if (vtHalt) { vtHalt = false; vtHaltTaste(); }
  vtTon();
});

/* Lernstand als Datei sichern und wieder laden */
$("vt-sichern").addEventListener("click", async () => {
  const name = "Lernstand_" + tagKey(new Date()) + ".json";
  const datei = new File([JSON.stringify({ app: "lehrbuch", version: 1, fort, vok, ueb })], name, { type: "application/json" });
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
    if (d.app !== "lehrbuch" || !d.vok || !d.fort) throw 0;
    // zusammenführen: je Wort der weiter in der Zukunft liegende Termin, sonst alles aus beiden
    for (const [k, v] of Object.entries(d.vok)) if (Array.isArray(v) && Number.isInteger(v[0]) && v[0] >= 0 && v[0] <= 5 && tag(v[1]) && (!vok[k] || v[1] > vok[k][1])) vok[k] = [v[0], v[1]];
    for (const l of LEK) {
      const s = (d.fort.sek || {})[l.id], t = (d.fort.fertig || {})[l.id];
      if (Array.isArray(s)) fort.sek[l.id] = [...new Set([...(fort.sek[l.id] || []), ...s.filter(k => l.sek.some(x => x.k === k))])];
      if (tag(t) && !fort.fertig[l.id]) fort.fertig[l.id] = t;
    }
    // Tipp-Übungen: was auf einem der Geräte richtig war, bleibt richtig
    for (const [l, x] of Object.entries(d.ueb || {})) if (window.UEBUNGEN[l] && x) for (const a of window.UEBUNGEN[l].a) if (x[a.id] === 0 || x[a.id] === 1)
      (ueb[l] = ueb[l] || {})[a.id] = Math.max(x[a.id], ueb[l][a.id] || 0);
    speicher.set("ueb", ueb);
    fort.tage = [...new Set([...fort.tage, ...(d.fort.tage || []).filter(tag)])];
    speicher.set("vok", vok); sichern(); zeichne(); vtZahlen();
    $("vt-smeld").textContent = "Lernstand geladen, " + Object.keys(vok).length + " Wörter.";
  } catch { $("vt-smeld").textContent = "Das ist keine Sicherungsdatei dieser App."; }
  e.target.value = "";
});

/* ---------- Übungen zum Tippen ----------
   Aufgaben: uebungen.js { l02: { w: [[Wort, Pinyin, Hinweis]], a: [Aufgabe] } }, typ L Lücke, S Satzbau, F Richtig/Falsch.
   Lernstand in lb-ueb: { l02: { S1: 1 auf Anhieb richtig | 0 mit Fehler } }, es zählt der letzte Durchgang. */
const ueb = speicher.get("ueb", {});
let ueRunde = null;
const UE_AUFG = { L: "Welches Wort passt?", S: "Bau den Satz.", F: "Richtig oder falsch?" };
const UE_LAUT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9zM16 8.2v7.6a4.5 4.5 0 0 0 0-7.6z"/></svg>';
const ueWort = t => `<span class="zh">${esc(t[0])}</span>${t[1] ? `<span class="py">${esc(t[1])}</span>` : ""}`;
const ueSatz = ws => `<div class="ue-satz">${ws.map(t => `<span class="ue-w">${ueWort(t)}</span>`).join("")}</div>`;
const ueKern = s => s.replace(/[^\u3400-\u9fffA-Za-z0-9]/g, "");
const ueZahl = n => n + (n === 1 ? " Aufgabe" : " Aufgaben");

function zeichneTippen() {
  if (!aktLek) return;
  const l = aktLek.id.slice(2), a = window.UEBUNGEN[l].a, st = ueb[l] || {}, da = a.filter(x => x.id in st).length;
  aktLek.querySelector(".tippen span").textContent = da ? `${a.filter(x => st[x.id]).length} von ${a.length} richtig` : ueZahl(a.length);
}
document.querySelector("main").addEventListener("click", e => {
  const b = e.target.closest("[data-tippen]"); if (!b) return;
  const l = b.dataset.tippen, u = +b.dataset.u;
  vtPos = { view: l, sek: b.closest("section").id, label: "Übungen" };
  ueStart(l, window.UEBUNGEN[l].a.filter(a => !u || a.u === u));
});
function ueStart(l, liste) {
  tonAn(); // muss im Tipp laufen (iOS)
  ueRunde = { l, liste, i: 0, gut: 0, fehl: [], woerter: window.UEBUNGEN[l].w };
  if (location.hash === "#ergebnis") location.replace("#uebung"); else location.hash = "uebung";
  ueFrage();
}
const ueClip = (a, satz) => ({ datei: `audio/uebungen/${ueRunde.l}.mp3`, ton: { zh: a.t[ueKern(satz)] } });
const ueLoesungsknopf = () => [["Lösung zeigen", () => { ueRunde.patzer++; ueLoesen(true); }, "leise"]];
function ueFrage() {
  const R = ueRunde, a = R.liste[R.i];
  Object.assign(R, { a, patzer: 0, fertig: false, sperre: false, gesagt: a.zh });
  $("ue-fort").style.width = R.i / R.liste.length * 100 + "%";
  ueFuss("", "", "", a.typ === "F" ? [] : ueLoesungsknopf());
  const kopf = `<div class="klein">${R.i + 1} von ${R.liste.length} · ${a.antw ? "Passt die Antwort?" : UE_AUFG[a.typ]}</div>`, de = `<p class="ue-de">${esc(a.de)}</p>`;
  if (a.typ === "L") {
    R.voll = [];
    $("ue-bild").innerHTML = kopf + de + `<div id="ue-ziel"></div><div class="ue-vorrat">${R.woerter.map((w, i) => `<button class="ue-k" data-wort="${i}">${ueWort(w)}</button>`).join("")}</div>`;
    ueMaleL();
  } else if (a.typ === "S") {
    do R.vor = mische([...a.teile]); while (a.ok.includes(R.vor.map(t => t[0]).join("")));
    R.bau = []; R.fest = 0;
    $("ue-bild").innerHTML = kopf + de + `<div class="ue-bau${a.teile.length > 7 ? " viele" : ""}" id="ue-ziel"></div><div class="ue-vorrat${a.teile.length > 7 ? " viele" : ""}" id="ue-vorrat"></div>`;
    ueMaleS();
  } else {
    const j = a.antw ? ["Passt", "Passt nicht"] : ["Richtig", "Falsch"];
    // Gemeinte Bedeutung vorab, weil manche Sätze nur für diese Bedeutung falsch sind
    $("ue-bild").innerHTML = kopf + `<p class="ue-de">${a.antw ? "" : "Gemeint ist: "}${esc(a.de)}</p>` + ueSatz(a.satz) +
      `<div class="ue-rf"><button class="ue-k" data-rf="1">${j[0]}</button><button class="ue-k" data-rf="0">${j[1]}</button></div><div id="ue-korr"></div>`;
  }
  $("ue-bild").scrollTop = 0;
  ton(ueClip(a, a.typ === "L" && a.satz.length === 2 ? a.l[0][0] : a.zh), "zh").catch(() => {}); // vorladen
}
function ueFuss(art, titel, text, tasten) {
  $("ue-fuss").className = "ue-fuss " + art;
  $("ue-text").innerHTML = (titel ? `<b>${esc(titel)}</b>` : "") + esc(text);
  $("ue-tasten").innerHTML = "";
  for (const [t, f, k, label] of tasten) {
    const b = document.createElement("button"); b.type = "button"; b.className = k; b.innerHTML = t; if (label) b.setAttribute("aria-label", label);
    b.addEventListener("click", f); $("ue-tasten").append(b);
  }
}
async function ueSprich() {
  const R = ueRunde, a = R.a; stumm(); tonAn();
  let buf; try { buf = await ton(ueClip(a, R.gesagt), "zh"); }
  catch { if (R.a === a && R.fertig) $("ue-text").insertAdjacentHTML("beforeend", '<span class="klein"> Ton nicht geladen.</span>'); return; }
  if (ueRunde !== R || R.a !== a || location.hash !== "#uebung") return; // schon weiter
  spClip(buf);
}
function ueFertig(titel, text) {
  const R = ueRunde; if (R.fertig) return;
  R.fertig = true;
  const gut = !R.patzer;
  if (gut) R.gut++; else R.fehl.push(R.a);
  (ueb[R.l] = ueb[R.l] || {})[R.a.id] = gut ? 1 : 0; speicher.set("ueb", ueb);
  heuteGelernt(); sichern();
  $("ue-fort").style.width = (R.i + 1) / R.liste.length * 100 + "%";
  ueFuss(gut || R.a.typ !== "F" ? "gut" : "schlecht", titel, text, [[UE_LAUT, ueSprich, "ue-ton", "Satz anhören"], [R.i + 1 < R.liste.length ? "Weiter" : "Auswertung", ueWeiter, "gross"]]);
  ueSprich();
}
function ueWeiter() { stumm(); if (++ueRunde.i < ueRunde.liste.length) ueFrage(); else { ueErgebnis(); location.replace("#ergebnis"); } }
const ueHinweise = a => [...new Set(a.l.map((l, i) => ueRunde.voll[i] || l[0]))].map(w => ueRunde.woerter.find(x => x[0] === w)[2]).join(" ");
function ueLoesen(gezeigt) {
  const R = ueRunde, a = R.a; let text = a.tipp;
  if (a.typ === "L") {
    a.l.forEach((l, i) => { if (!R.voll[i]) R.voll[i] = l[0]; });
    ueMaleL(); text = ueHinweise(a);
    let n = 0; // vorgelesen wird der Satz mit den gewählten Wörtern
    R.gesagt = a.satz.length === 2 && a.l.length === 1 && /\d/.test(a.satz[0][0]) ? R.voll[0] : a.satz.map(t => t === 0 ? R.voll[n++] : t[0]).join("");
  } else {
    if (gezeigt) { // Kärtchen in die Reihenfolge der Lösung bringen
      const lege = (rest, ziel) => { if (!rest.length) return ziel ? null : [];
        for (const t of rest) if (ziel.startsWith(t[0])) { const r = lege(rest.filter(x => x !== t), ziel.slice(t[0].length)); if (r) return [t, ...r]; } return null; };
      R.bau = lege(R.vor, a.ok[0]);
    }
    R.fest = R.bau.length; ueMaleS(); R.gesagt = R.bau.map(t => t[0]).join("");
  }
  ueFertig(gezeigt ? "So heißt der Satz" : R.patzer ? "Jetzt stimmt es" : "Richtig", text);
}
function ueMaleL() {
  const R = ueRunde; let n = 0;
  $("ue-ziel").innerHTML = `<div class="ue-satz">${R.a.satz.map(t => {
    if (t !== 0) return `<span class="ue-w">${ueWort(t)}</span>`;
    const i = n++, v = R.voll[i], l = R.a.l[i];
    return `<span class="ue-w ue-l ${v ? "ok" : i === R.voll.length ? "dran" : ""}">${v ? ueWort(v === l[0] ? l : R.woerter.find(w => w[0] === v)) : '<span class="zh" role="img" aria-label="Lücke">&nbsp;</span>'}</span>`;
  }).join("")}</div>`;
}
function ueTippL(b) {
  const R = ueRunde, w = R.woerter[b.dataset.wort], l = R.a.l[R.voll.length];
  if (w[0] === l[0] || l[2].includes(w[0])) {
    R.voll.push(w[0]);
    if (R.voll.length === R.a.l.length) return ueLoesen(false);
    ueMaleL(); ueFuss("", "", "", ueLoesungsknopf());
  } else {
    R.patzer++; b.classList.remove("bad"); void b.offsetWidth; b.classList.add("bad"); setTimeout(() => b.classList.remove("bad"), 900);
    ueFuss("schlecht", "Passt hier nicht", w[2], ueLoesungsknopf());
  }
}
function ueMaleS() {
  const R = ueRunde;
  $("ue-ziel").innerHTML = R.bau.length ? R.bau.map((t, i) => `<button class="ue-k ${i < R.fest ? "ok" : ""}" data-ab="${i}">${ueWort(t)}</button>`).join("") : "<p>Hier entsteht dein Satz</p>";
  $("ue-vorrat").innerHTML = R.vor.map((t, i) => `<button class="ue-k ${R.bau.includes(t) ? "weg" : ""}" data-zu="${i}">${ueWort(t)}</button>`).join("");
}
function uePruefS() {
  const R = ueRunde, ist = R.bau.map(t => t[0]);
  if (R.a.ok.includes(ist.join(""))) return ueLoesen(false);
  let n = 0; // so viele Kärtchen stimmen vom Anfang her
  while (R.a.ok.some(o => o.startsWith(ist.slice(0, n + 1).join("")))) n++;
  R.patzer++; R.fest = n; R.sperre = true; ueMaleS();
  $("ue-ziel").querySelectorAll(".ue-k").forEach((k, i) => { if (i >= n) k.classList.add("bad"); });
  ueFuss("schlecht", n ? `Bis ${ist.slice(0, n).join("")} stimmt es` : "Der Anfang stimmt noch nicht", R.a.tipp, ueLoesungsknopf());
  const a = R.a;
  setTimeout(() => { if (ueRunde !== R || R.a !== a) return; R.sperre = false; if (!R.fertig) { R.bau.length = n; ueMaleS(); } }, 1100);
}
$("ue-bild").addEventListener("click", e => {
  const R = ueRunde, b = e.target.closest(".ue-k"); if (!b || !R || R.fertig || R.sperre) return;
  const d = b.dataset;
  if (d.wort) ueTippL(b);
  else if (d.zu) { R.bau.push(R.vor[d.zu]); ueMaleS(); if (R.bau.length === R.vor.length) uePruefS(); }
  else if (d.ab) { if (+d.ab >= R.fest) { R.bau.splice(+d.ab, 1); ueMaleS(); } }
  else {
    const a = R.a, ja = (d.rf === "1") === a.stimmt;
    b.classList.add(ja ? "ok" : "bad"); if (!ja) R.patzer++;
    if (!a.stimmt) $("ue-korr").innerHTML = '<div class="klein">Richtig heißt es:</div>' + ueSatz(a.neu);
    ueFertig(ja ? "Genau" : a.antw ? (a.stimmt ? "Doch, die Antwort passt" : "Die Antwort passt nicht") : a.stimmt ? "Doch, der Satz ist richtig" : "Der Satz ist falsch", a.warum);
  }
});
function ueErgebnis() {
  const R = ueRunde, n = R.liste.length, f = R.fehl;
  $("ue-erg").innerHTML = `<div class="vt-gross zh">完成了</div><p class="ue-de">${R.gut} von ${n} auf Anhieb richtig</p><span class="balken"><i style="width:${R.gut / n * 100}%;background:var(--jade)"></i></span>` +
    (f.length ? `<h3>Noch einmal ansehen</h3><ul class="ue-liste">${f.map(a => `<li><span class="zh">${esc(a.zh)}</span><span class="py">${esc(a.py)}</span><span class="klein">${esc(a.de)}</span></li>`).join("")}</ul>
      <button class="gross" data-ue="nochmal">${f.length === 1 ? "Diese Aufgabe" : `Diese ${f.length} Aufgaben`} wiederholen</button>` : "") +
    `<button class="${f.length ? "leise" : "gross"}" data-ue="zurueck">Zurück zur Lektion</button>`;
}
$("ue-erg").addEventListener("click", e => {
  const b = e.target.closest("[data-ue]"); if (!b) return;
  if (b.dataset.ue === "nochmal") ueStart(ueRunde.l, ueRunde.fehl); else location.hash = vtHer;
});
const uePy = () => $("ue-py").setAttribute("aria-pressed", !body.classList.contains("py-aus"));
$("ue-py").addEventListener("click", () => { $("s-py").click(); uePy(); });
$("s-py").addEventListener("click", uePy); uePy();

/* ---------- Suche ----------
   Durchsucht den fertigen Text der Seite; der Index entsteht beim ersten Suchen.
   Eintrag: { g: Gruppe, l: Lektion, el: Sprungziel, label, t: Titel, x: Text, html(): Anzeige } */
const GRUPPEN = ["Grammatik", "Lektionen", "Vokabeln", "Wortschatz und Kultur", "Dialoge und Texte", "Übungen"];
const FUELL = new Set("der die das den dem des ein eine einen einem einer und oder mit von zu im in am".split(" "));
// Klein, ohne Akzente und Tonzeichen, Länge bleibt gleich (die Markierung braucht passende Positionen)
const klein = s => [...s].map(c => { const k = c.toLowerCase(); return k.length === c.length ? k : c; }).join("");
const falte = s => klein(s).replace(/[\u00c0-\u024f]/g, c => c.normalize("NFD")[0]);
const TON = /[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]/, HAN = /[\u3400-\u9fff]/;
function klartext(el) { // Text ohne Lösungen und Knöpfe; Fettdruck mitten im Wort trennt nicht
  const k = el.cloneNode(true);
  k.querySelectorAll(".loes, button, .un").forEach(x => x.remove());
  const h = document.createElement("template");
  h.innerHTML = k.innerHTML.replace(/<\/?[bi]>/g, "").replace(/<\/li>\s*<li/g, " · <li").replace(/<[^>]*>/g, " ");
  return h.content.textContent.replace(/\s+/g, " ").replace(/ ([,.;:!?)])/g, "$1").trim();
}
let index = null;
function baueIndex() {
  index = [];
  const zu = (g, l, el, label, t, x, html, k) => {
    const e = { g, l, el, label, t, x, html, k };
    e.tk = klein(t); e.tf = falte(t); e.xk = klein(x); e.xf = falte(x);
    index.push(e);
  };
  const txt = (el, s) => { const x = el.querySelector(s); return x ? x.textContent : ""; };
  const zeile = (zh, py, de) => `<span class="zh">${esc(zh)}</span><span class="py">${esc(py)}</span><span class="sde">${esc(de)}</span>`;
  const kopf = h => { const c = h.cloneNode(true); c.querySelectorAll("button, .un").forEach(b => b.remove()); return c.innerHTML.replace(/^G\d+ · /, ""); };
  for (const l of LEK) {
    zu("Lektionen", l, l.v.querySelector(".lkopf"), "", [l.zh, l.py, l.de].join(" "), klartext(l.v.querySelector(".ziele ul")), () => zeile(l.zh, l.py, l.de));
    for (const s of l.v.querySelectorAll("section")) {
      const label = s.dataset.label, art = s.id.split("-").pop();
      if (art === "grammatik") for (const h of s.querySelectorAll("h3")) {
        const teile = [];
        if (h.matches(".gt")) { for (let n = h.nextElementSibling; n && !n.matches("h3, .box, .bsp"); n = n.nextElementSibling) teile.push(n); }
        else for (const n of h.parentElement.children) if (n !== h) teile.push(n);
        zu("Grammatik", l, h, label, klartext(h).replace(/^G\d+ · /, "") + " · " + (h.dataset.w || ""), teile.map(klartext).join(" "), () => kopf(h));
      }
      for (const d of s.querySelectorAll(".dz")) {
        const z = [".satz .zh", ".satz .py", ".satz .de"].map(q => txt(d, q));
        zu("Dialoge und Texte", l, d, label, "", z.join(" "), () => zeile(...z));
      }
      for (const d of s.querySelectorAll(".ls")) { const z = [txt(d, ".zh"), txt(d, ".py"), ""]; zu("Dialoge und Texte", l, d, label, "", z.join(" "), () => zeile(...z)); }
      // Die Übersetzung ist mit dem Schalter ausblendbar, deshalb zum Text springen
      for (const d of s.querySelectorAll(".lde")) zu("Dialoge und Texte", l, s, label, "", klartext(d), () => esc("Übersetzung"));
      for (const d of s.querySelectorAll(".lupe, .zeichen")) {
        const zh = txt(d, ".zh"), py = txt(d, ".py");
        zu("Wortschatz und Kultur", l, d, d.matches(".lupe") ? label : "Zeichen erklärt", zh + " " + py, klartext(d.lastElementChild), () => zeile(zh, py, ""));
      }
      for (const d of s.querySelectorAll(".kultur")) { const h = d.querySelector("h3"); zu("Wortschatz und Kultur", l, d, "", klartext(h), [...d.children].slice(1).map(klartext).join(" ") || klartext(d), () => kopf(h)); }
      for (const d of s.querySelectorAll(".vok li")) {
        const zh = txt(d, ".vz"), py = txt(d, ".py"), de = d.querySelector(".vd").firstChild.textContent;
        zu("Vokabeln", l, d, label, [zh, py, de].join(" "), "", () => zeile(zh, py, de), falte(py).replace(/[^a-z]/g, ""));
      }
      for (const d of s.querySelectorAll(".ueb")) { const h = d.querySelector("h3"); zu("Übungen", l, d, "Ü" + d.id.split("-u").pop(), klartext(h), [...d.children].slice(1).map(klartext).join(" "), () => kopf(h)); }
    }
  }
}
/* Fundstelle eines Suchworts: { i: Position, q: 3 ganzes Wort, 2 Wortanfang, 1 im Wort }.
   Kurze lateinische Suchwörter zählen nur am Wortanfang, sonst träfe „bei“ auch „Arbeit“. */
const BUCHST = /[a-zß\u00c0-\u024f]/;
function finde(s, w, ab = 0) {
  let best = null;
  for (let i = s.indexOf(w, ab); i >= 0; i = s.indexOf(w, i + 1)) {
    if (HAN.test(w)) return { i, q: 2 };
    const vorn = !i || !BUCHST.test(s[i - 1]), hinten = !BUCHST.test(s[i + w.length] || " ");
    const q = vorn ? (hinten ? 3 : 2) : w.length > 3 ? 1 : 0;
    if (q === 3) return { i, q };
    if (q && (!best || q > best.q)) best = { i, q };
  }
  return best;
}
function suchwoerter(text) {
  const w = klein(text.normalize("NFC")).split(/[^\p{L}\p{N}]+/u).flatMap(x => x.match(/[\u3400-\u9fff]+|[^\u3400-\u9fff]+/g) || []);
  const ohne = w.filter(x => !FUELL.has(x));
  return (ohne.length ? ohne : w).map(x => ({ w: TON.test(x) ? x : falte(x), ton: TON.test(x) }));
}
// „passive“, „Vergleiche“: ohne Endung noch einmal versuchen, wenn das Wort selbst nichts findet
const stamm = x => x.ton || HAN.test(x.w) || x.w.length < 6 ? x : { w: x.w.replace(/(en|er|es|em|e|n|s)$/, ""), ton: false };
function treffer(woerter) {
  const alle = woerter.length > 1 && woerter.every(x => !x.ton && !HAN.test(x.w)) ? woerter.map(x => x.w).join("") : ""; // „kuai di“ = kuàidì
  const erg = [];
  for (const e of index) {
    let p = 0;
    for (const x of woerter) {
      const t = finde(x.ton ? e.tk : e.tf, x.w), y = t && t.q === 3 ? null : finde(x.ton ? e.xk : e.xf, x.w);
      const q = Math.max(t ? 10 + t.q : 0, y ? y.q : 0, e.k && !x.ton && e.k === x.w ? 13 : 0);
      if (!q) { p = 0; break; }
      p += q / woerter.length;
    }
    if (alle && e.k && e.k.startsWith(alle)) p = Math.max(p, e.k === alle ? 13 : 12);
    if (p) erg.push({ e, p });
  }
  return erg;
}
function markiereText(el, woerter) {
  const w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), knoten = [];
  while (w.nextNode()) knoten.push(w.currentNode);
  for (let n of knoten) for (;;) {
    let best = null;
    for (const x of woerter) { const f = finde((x.ton ? klein : falte)(n.data), x.w); if (f && (!best || f.i < best.i)) best = { i: f.i, n: x.w.length }; }
    if (!best) break;
    const m = n.splitText(best.i), rest = m.splitText(best.n), k = document.createElement("mark");
    m.replaceWith(k); k.append(m);
    n = rest;
  }
}
function ausschnitt(e, woerter) {
  if (!e.x) return "";
  const f = woerter.map(x => finde(x.ton ? e.xk : e.xf, x.w)).find(Boolean), i = f ? f.i : 0;
  let a = i < 50 ? 0 : e.x.indexOf(" ", i - 45) + 1, b = a + 150;
  if (a > i) a = i;
  if (b < e.x.length) { const l = e.x.lastIndexOf(" ", b); b = l > i + 20 ? l : b; }
  return (a ? "… " : "") + e.x.slice(a, b) + (b < e.x.length ? " …" : "");
}
let suchY = 0, suchZiel = null, ausSuche = false, nachschlag = null, funde = [], offen = new Set(), suchW = [];
function suche() {
  const text = $("such-feld").value.trim(), info = $("such-info"), erg = $("such-erg");
  erg.innerHTML = ""; funde = []; suchW = suchwoerter(text);
  // Ein einzelner lateinischer Buchstabe trifft fast alles
  if (!suchW.length || (suchW.length === 1 && suchW[0].w.length < 2 && !HAN.test(suchW[0].w))) {
    info.textContent = "Durchsucht Grammatik, Vokabeln, Dialoge, Texte und Übungen aus HSK 3 und HSK 4. Pinyin geht auch ohne Tonzeichen.";
    return;
  }
  if (!index) baueIndex();
  let t = treffer(suchW);
  if (!t.length) { const s = suchW.map(stamm); t = treffer(s); if (t.length) suchW = s; }
  info.textContent = t.length ? (t.length === 1 ? "1 Treffer" : t.length + " Treffer") : `Nichts gefunden zu „${text}“.`;
  // Gruppe mit dem besten Treffer zuerst, bei Gleichstand feste Reihenfolge; innerhalb nach Güte, dann Lektion
  const gr = GRUPPEN.map((name, i) => ({ name, i, t: t.filter(x => x.e.g === name).sort((a, b) => b.p - a.p) })).filter(g => g.t.length);
  const guete = g => g.t[0].p >= 10 ? 1 : 0;
  gr.sort((a, b) => guete(b) - guete(a) || a.i - b.i);
  for (const g of gr) {
    const box = document.createElement("div"), zahl = offen.has(g.name) ? g.t.length : 5;
    box.innerHTML = `<h2 class="blk">${g.name}<span class="klein">${g.t.length}</span></h2><ul class="funde">` + g.t.slice(0, zahl).map(({ e }) => {
      const kurz = ["Grammatik", "Lektionen", "Wortschatz und Kultur", "Übungen"].includes(g.name) || !e.t && e.el.matches("section");
      return `<li><a href="#${e.l.id}" data-i="${funde.push(e) - 1}"><span class="fo">${esc(e.l.band)} · Lektion ${e.l.nr}${e.label && e.label !== g.name ? " · " + esc(e.label) : ""}</span>
        <span class="ft">${e.html()}</span>${kurz ? `<span class="fa">${esc(ausschnitt(e, suchW))}</span>` : ""}</a></li>`;
    }).join("") + "</ul>" + (g.t.length > zahl ? `<button class="leise" data-mehr="${g.name}">Alle ${g.t.length} zeigen</button>` : "");
    erg.append(box);
  }
  erg.querySelectorAll(".ft, .fa").forEach(x => markiereText(x, suchW));
}
// wird von zeige() bei jedem Ansichtswechsel gerufen, liefert das Sprungziel nach einem Tipp auf einen Fund
function suchAnsicht(id) {
  const z = suchZiel; suchZiel = null;
  const passt = z && z.l.id === id;
  ausSuche = !!passt; nachschlag = passt ? { sek: null } : null;
  if (id === "suche") suche();
  return passt ? z.el : null;
}
function zeigeFund(el) {
  el.scrollIntoView({ block: "start" });
  document.querySelectorAll(".fund").forEach(x => x.classList.remove("fund"));
  el.classList.add("fund");
  setTimeout(() => el.classList.remove("fund"), 3000);
}
$("suchknopf").addEventListener("click", e => {
  e.preventDefault(); suchY = 0; offen.clear();
  location.hash = "suche"; zeige();
  $("such-feld").focus(); $("such-feld").select(); // im Tipp-Ereignis, sonst öffnet iOS die Tastatur nicht
});
$("such-feld").addEventListener("input", e => { if (!e.isComposing) { offen.clear(); suche(); } });
$("such-feld").addEventListener("compositionend", () => { offen.clear(); suche(); }); // Pinyin-Tastatur
$("such-form").addEventListener("submit", e => { e.preventDefault(); $("such-feld").blur(); });
$("such-erg").addEventListener("click", e => {
  const m = e.target.closest("[data-mehr]"), a = e.target.closest("a[data-i]");
  if (m) { const n = [...m.previousElementSibling.children].length; offen.add(m.dataset.mehr); const g = m.dataset.mehr; suche();
    const h = [...$("such-erg").children].find(x => x.firstChild.firstChild.textContent === g); h.querySelectorAll("a")[n].focus({ preventScroll: true }); }
  if (a) { suchY = scrollY; if (!e.metaKey && !e.ctrlKey && !e.shiftKey) suchZiel = funde[+a.dataset.i]; }
});

/* ---------- Offline (nur bei eigenem Hosting, im Artifact-Viewer nicht erlaubt) ---------- */
try { if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("sw.js").catch(() => {}); } catch {}

zeige();
}

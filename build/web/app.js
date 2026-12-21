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
  const h = location.hash.slice(1) || "start";
  const id = document.getElementById("v-" + h) ? h : "start";
  document.querySelectorAll(".view").forEach(v => v.hidden = v.id !== "v-" + id);
  const lek = $("v-" + id).classList.contains("lektion") ? $("v-" + id) : null;
  aktLek = lek;
  $("schalter").hidden = !lek;
  $("zurueck").hidden = id === "start";
  $("bartitel").textContent = lek ? lek.dataset.band + " · L" + lek.dataset.nr + " · " + lek.querySelector(".lkopf h1").textContent
    : $("v-" + id).dataset.titel || "学中文";
  if (lek) {
    const pos = speicher.get("pos", null);
    if (pos && pos.view === id && pos.sek) springe(pos.sek, false); else scrollTo(0, 0);
  } else scrollTo(0, 0);
  markiere();
  zeichne();
}
$("zurueck").addEventListener("click", () => {
  location.hash = aktLek ? aktLek.dataset.liste : "start";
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
  speicher.set("pos", { view: aktLek.id.slice(2), sek: akt ? akt.id : null, label: akt ? akt.dataset.label : "Anfang" });
}
addEventListener("scroll", () => { if (!tick) { tick = true; requestAnimationFrame(markiere); } }, { passive: true });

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
  zeichneStart(jetzt); zeichneHeft();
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

/* ---------- Offline (nur bei eigenem Hosting, im Artifact-Viewer nicht erlaubt) ---------- */
try { if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("sw.js").catch(() => {}); } catch {}

zeige();
}

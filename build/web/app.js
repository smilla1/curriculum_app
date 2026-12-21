{
const $ = id => document.getElementById(id);
const body = document.body, audio = $("audio");
const speicher = {
  get(k, d) { try { const v = localStorage.getItem("lb-" + k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem("lb-" + k, JSON.stringify(v)); } catch {} }
};

/* ---------- Ansichten (Hash-Routing: #start, #lektionen, #l01) ---------- */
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
  } else { scrollTo(0, 0); weiterlernen(); }
  markiere();
}
$("zurueck").addEventListener("click", () => {
  location.hash = aktLek ? aktLek.dataset.liste : "start";
});
addEventListener("hashchange", zeige);

function weiterlernen() {
  const pos = speicher.get("pos", null), w = $("weiter");
  if (!pos || !document.getElementById("v-" + pos.view)) { w.hidden = true; return; }
  w.hidden = false;
  w.href = "#" + pos.view;
  const v = document.getElementById("v-" + pos.view);
  $("weitertxt").textContent = v.dataset.nr ? v.dataset.band + " · Lektion " + v.dataset.nr + " · " + (pos.label || "") : "";
}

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

/* ---------- Offline (nur bei eigenem Hosting, im Artifact-Viewer nicht erlaubt) ---------- */
try { if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("sw.js").catch(() => {}); } catch {}

zeige();
}

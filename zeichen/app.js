{
const $ = id => document.getElementById(id);
const body = document.body;
const speicher = {
  get(k, d) { try { const v = localStorage.getItem("zw-" + k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem("zw-" + k, JSON.stringify(v)); } catch {} }
};

/* ---------- Audio: eine MP3 pro Zeichen, Clips per Offset (Web Audio) ---------- */
let ctx = null, quelle = null;
const puffer = {};
function kontext() {
  if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
  if (ctx.state === "suspended") ctx.resume();
  return ctx;
}
function lade(zid) {
  if (!puffer[zid]) puffer[zid] = fetch("a/" + zid + ".mp3").then(r => r.arrayBuffer())
    .then(b => new Promise((ok, fehler) => kontext().decodeAudioData(b, ok, fehler)))
    .catch(e => { delete puffer[zid]; throw e; });
  return puffer[zid];
}
function stopp() { if (quelle) { quelle.onended = null; try { quelle.stop(); } catch {} quelle = null; } }
async function clip(ref) {
  const [zid, i] = ref.split(":"), o = (window.AUDIO[zid] || [])[+i];
  if (!o) return;
  const k = kontext(), buf = await lade(zid);
  stopp();
  return new Promise(fertig => {
    const s = k.createBufferSource(); s.buffer = buf; s.connect(k.destination);
    s.onended = () => { if (quelle === s) quelle = null; fertig(); };
    quelle = s; s.start(0, o[0], o[1] + 0.05);
  });
}

let zeile = null, lauf = 0, alleBtn = null;
function markiere(el) { if (zeile) zeile.classList.remove("akt"); zeile = el; if (el) el.classList.add("akt"); }
function alleAus() { if (alleBtn) { alleBtn.classList.remove("on"); alleBtn.querySelector("span").textContent = "alle hören"; alleBtn = null; } }
async function spiele(ref, el) {
  const n = ++lauf; alleAus(); markiere(el);
  try { await clip(ref); } catch {}
  if (n === lauf) markiere(null);
}
async function spieleListe(btn) {
  const n = ++lauf; alleAus();
  alleBtn = btn; btn.classList.add("on"); btn.querySelector("span").textContent = "stopp";
  const gruppe = btn.closest(".gruppe");
  for (const ref of btn.dataset.liste.split(" ")) {
    markiere(gruppe.querySelector(`li[data-a="${ref}"]`));
    try { await clip(ref); } catch { break; }
    if (n !== lauf) return;
    await new Promise(r => setTimeout(r, 600));
    if (n !== lauf) return;
  }
  markiere(null); alleAus();
}
document.addEventListener("click", e => {
  const alle = e.target.closest(".alle");
  if (alle) {
    kontext();
    if (alle === alleBtn) { lauf++; stopp(); alleAus(); markiere(null); return; }
    spieleListe(alle); return;
  }
  const auf = e.target.closest(".vz.auf");
  if (auf) {                                   // Wort links: Einzelzeichen auf-/zuklappen, kein Ton
    const zl = auf.closest("li").querySelector(".zerl");
    zl.hidden = !zl.hidden;
    auf.setAttribute("aria-expanded", String(!zl.hidden));
    auf.closest("li").classList.toggle("offen", !zl.hidden);
    return;
  }
  if (e.target.closest(".zerl")) return;       // Klick in die Erklärzeile spielt nichts
  const t = e.target.closest("[data-a]");
  if (t) { kontext(); spiele(t.dataset.a, t.closest("li")); }
});

/* ---------- Ansichten: #start = Übersicht, #z-xxxx = Zeichen ---------- */
const zk = [...document.querySelectorAll(".zk")];
function fuelle(id, el) {
  const a = $(id); a.replaceChildren();
  if (!el) { a.removeAttribute("href"); return; }
  a.href = "#" + el.id.slice(2);
  const z = document.createElement("span"); z.className = "zh"; z.textContent = el.dataset.z;
  const p = document.createElement("span"); p.className = "lp py"; p.textContent = el.dataset.py;
  a.append(z, p);
}
function zeige() {
  const h = location.hash.slice(1);
  const v = (h && document.getElementById("v-" + h)) || $("v-start");
  document.querySelectorAll(".view").forEach(x => x.hidden = x !== v);
  const i = zk.indexOf(v), an = i >= 0;
  body.classList.toggle("auf-start", !an);
  $("leiste").hidden = !an; $("bartitel").hidden = an;
  $("bartitel").textContent = v.dataset.titel;
  lauf++; stopp(); alleAus(); markiere(null);
  if (an) {
    fuelle("l-vor", zk[i - 1]); fuelle("l-akt", v); fuelle("l-nach", zk[i + 1]);
    speicher.set("zuletzt", h);
    lade(v.id.slice(2)).catch(() => {});
    scrollTo(0, 0);
  } else {
    const y = speicher.get("starty", 0); scrollTo(0, y);
  }
}
addEventListener("scroll", () => { if (body.classList.contains("auf-start")) speicher.set("starty", scrollY); }, { passive: true });
addEventListener("hashchange", zeige);
zeige();

/* ---------- Suche ---------- */
const norm = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ü/g, "u");
$("suche").addEventListener("input", e => {
  const q = norm(e.target.value.trim());
  let treffer = 0;
  document.querySelectorAll(".thema").forEach(t => {
    let n = 0;
    t.querySelectorAll(".kachel").forEach(k => {
      const ok = !q || norm(k.dataset.such).includes(q);
      k.hidden = !ok; if (ok) n++;
    });
    t.hidden = !n; treffer += n;
  });
  $("keintreffer").hidden = treffer > 0;
});

/* ---------- Schalter ---------- */
const klassen = { py: ["py-aus", false], de: ["de-aus", false], ton: ["ton-an", true] };
document.querySelectorAll("[data-sw]").forEach(b => {
  const k = b.dataset.sw, [kl, positiv] = klassen[k];
  const setze = an => { b.setAttribute("aria-pressed", an); body.classList.toggle(kl, positiv ? an : !an); speicher.set(k, an); };
  setze(speicher.get(k, true));
  b.addEventListener("click", () => setze(b.getAttribute("aria-pressed") !== "true"));
});
}

/* Musik entsteht beim Spielen: 96 BPM, a-Moll-Pentatonik, Schichten je nach Spielfluss. Gesprochene Wörter laufen über <audio>. */
"use strict";
window.Musik = (() => {
  const SCHLAG = 60 / 96, AKK = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 55, 60, 64], [55, 59, 62, 67]], BASS = [33, 29, 36, 31], PENTA = [57, 60, 62, 64, 67];
  const hz = m => 440 * Math.pow(2, (m - 69) / 12);
  const m = { an: true, stufe: 0, rausch: false, laeuft: false, ac: null, schlag: SCHLAG };
  let bus, musikBus, hall, echo, rausch, zupf, naechster = 0, schritt = 0, uhr = null, t0 = 0;
  function bau(ac) { // auch mit OfflineAudioContext zum Prüfen
    const komp = ac.createDynamicsCompressor(); komp.threshold.value = -14; komp.ratio.value = 5; komp.attack.value = .004; komp.release.value = .16;
    const aus = ac.createGain(); aus.gain.value = .75; const weich = ac.createWaveShaper(), kurve = new Float32Array(1025); for (let i = 0; i < 1025; i++) kurve[i] = .92 * Math.tanh((i - 512) / 512 * 2.2); weich.curve = kurve; komp.connect(aus).connect(weich).connect(ac.destination);
    bus = ac.createGain(); bus.connect(komp); musikBus = ac.createGain(); musikBus.gain.value = 1.25; musikBus.connect(bus);
    const n = Math.floor(ac.sampleRate * 2.4), ir = ac.createBuffer(2, n, ac.sampleRate); for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); let l = 0; for (let i = 0; i < n; i++) { const a = Math.pow(1 - i / n, 3.2); l += ((Math.random() * 2 - 1) - l) * (.25 + .5 * a); d[i] = l * a; } }
    const k = ac.createConvolver(); k.buffer = ir; hall = ac.createGain(); hall.gain.value = .55; hall.connect(k).connect(bus);
    const de = ac.createDelay(1), rk = ac.createGain(), tp = ac.createBiquadFilter(); de.delayTime.value = SCHLAG * .75; rk.gain.value = .38; tp.type = "lowpass"; tp.frequency.value = 2600; echo = ac.createGain(); echo.gain.value = .5; echo.connect(de); de.connect(tp).connect(rk).connect(de); tp.connect(bus); tp.connect(hall);
    rausch = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); { const d = rausch.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }
    const f = 220, p = ac.sampleRate / f, L = Math.floor(p), len = Math.floor(ac.sampleRate * 1.6); zupf = ac.createBuffer(1, len, ac.sampleRate); { // gezupfte Saite (Karplus-Strong), Grundton A3
      const d = zupf.getChannelData(0), r = new Float32Array(L); for (let i = 0; i < L; i++) r[i] = Math.random() * 2 - 1; for (let j = 0; j < 2; j++) for (let i = 1; i < L; i++) r[i] = (r[i] + r[i - 1]) / 2; let mx = 0; for (let i = 0; i < len; i++) { const a = i % L, b = (a + 1) % L; d[i] = r[a]; r[a] = (r[a] * .52 + r[b] * .48) * .9968; mx = Math.max(mx, Math.abs(d[i])); } for (let i = 0; i < len; i++) d[i] = d[i] / mx * Math.min(1, (len - i) / 4000); zupf.f = ac.sampleRate / (L + .48); }
    m.ac = ac;
  }
  const huelle = (g, t, l, a, d) => { g.gain.setValueAtTime(.0001, t); g.gain.linearRampToValueAtTime(l, t + a); g.gain.exponentialRampToValueAtTime(.0001, t + a + d); };
  function saite(t, midi, l = .3, ziel = musikBus, verlauf) { // verlauf: Tonhöhe in Halbtönen, damit klingt ein Zeichen wie sein Ton
    const s = m.ac.createBufferSource(), g = m.ac.createGain(), r = hz(midi) / zupf.f; s.buffer = zupf; g.gain.value = l;
    if (verlauf) verlauf.forEach(([dt, h], i) => { const v = r * Math.pow(2, h / 12); i ? s.playbackRate.exponentialRampToValueAtTime(v, t + dt) : s.playbackRate.setValueAtTime(v, t); }); else s.playbackRate.value = r;
    s.connect(g).connect(ziel); g.connect(echo); g.connect(hall); s.start(t); s.stop(t + 1.5);
  }
  function osz(t, typ, f, l, a, d, { ziel = musikBus, filter, ende, nass = 0 } = {}) {
    const s = m.ac.createOscillator(), g = m.ac.createGain(); s.type = typ; s.frequency.setValueAtTime(f, t); if (ende) s.frequency.exponentialRampToValueAtTime(ende, t + a + d); huelle(g, t, l, a, d);
    let x = s; if (filter) { const q = m.ac.createBiquadFilter(); q.type = "lowpass"; q.frequency.setValueAtTime(filter[0], t); q.frequency.exponentialRampToValueAtTime(filter[1], t + a + d); q.Q.value = filter[2] || 1; x = s.connect(q); }
    x.connect(g).connect(ziel); if (nass) { const n = m.ac.createGain(); n.gain.value = nass; g.connect(n).connect(hall); } s.start(t); s.stop(t + a + d + .02);
  }
  function zisch(t, l, d, f, typ = "highpass", ziel = musikBus, q = .7, bis) { const s = m.ac.createBufferSource(), g = m.ac.createGain(), k = m.ac.createBiquadFilter(); s.buffer = rausch; k.type = typ; k.frequency.setValueAtTime(f, t); if (bis) k.frequency.exponentialRampToValueAtTime(bis, t + d); k.Q.value = q; huelle(g, t, l, .002, d); s.connect(k).connect(g).connect(ziel); s.start(t, Math.random() * .5); s.stop(t + d + .02); }
  function kick(t) { osz(t, "sine", 145, .62, .002, .26, { ende: 42 }); zisch(t, .05, .02, 2500); musikBus.gain.setTargetAtTime(.8, t, .008); musikBus.gain.setTargetAtTime(1.25, t + .09, .09); }
  function sechzehntel(t, i) {
    const s = i % 16, takt = Math.floor(i / 16) % 4, r = m.rausch, st = r ? 5 : m.stufe, akk = AKK[takt], sw = s % 2 ? .018 : 0; t += sw;
    if (s === 0) akk.forEach((n, k) => { osz(t, "sawtooth", hz(n) * (1 + (k - 1.5) * .0016), .026, .5, SCHLAG * 4.1, { filter: [420 + st * 260, 300 + st * 120], nass: .5 }); osz(t, "triangle", hz(n + 12), .012, .8, SCHLAG * 3.6, { nass: .6 }); });
    if (st >= 1 && [0, 3, 6, 10, 11].includes(s)) osz(t, "triangle", hz(BASS[takt] + (s === 11 ? 12 : 0)), .3, .005, s === 0 ? .42 : .2, { filter: [700, 160] });
    if (st >= 1 && (s % 4 === 0 && (st >= 2 || s % 8 === 0))) kick(t);
    if (st >= 2 && s % 4 === 2) zisch(t, .085, .045, 8200);
    if (st >= 3 && s % 2 === 1) zisch(t, .035, .025, 9800);
    if (st >= 2 && (s === 4 || s === 12)) { zisch(t, .2, .13, 1700, "bandpass"); osz(t, "triangle", 190, .09, .002, .09, { ende: 120 }); }
    if (st >= 3 && [0, 2, 3, 5, 6, 8, 10, 11, 13, 14].includes(s)) saite(t, akk[(s * 3 + takt) % 4] + (s % 4 < 2 ? 12 : 24), .075);
    if (st >= 4 && s % 8 === 6) saite(t, PENTA[(i * 7 >> 3) % 5] + 24, .1);
    if (r && s % 2 === 0) osz(t, "square", hz(akk[(s / 2) % 4] + 24), .02, .004, .11, { filter: [3800, 900, 5], nass: .5 });
  }
  function plane() { const ac = m.ac; if (!ac || ac.state !== "running") return; if (naechster < ac.currentTime - .3) { naechster = ac.currentTime + .06; } while (naechster < ac.currentTime + .16) { if (m.laeuft) sechzehntel(naechster, schritt); schritt++; naechster += SCHLAG / 4; } }
  m.pruefung = async (sek, stufe, r) => { const ac = new OfflineAudioContext(2, 44100 * sek, 44100); bau(ac); m.stufe = stufe; m.rausch = r; for (let i = 0, t = .05; t < sek - .5; i++, t += SCHLAG / 4) sechzehntel(t, i); const b = await ac.startRendering(); m.ac = null; m.rausch = false; return b; };
  m.wecke = () => { // nur aus einer Berührung heraus
    if (!m.an) return; stimme.wecke();
    if (m.ac) { if (m.ac.state !== "running") m.ac.resume().catch(() => {}); return; }
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return; try { if (navigator.audioSession) navigator.audioSession.type = "playback"; } catch {}
    bau(new AC()); naechster = m.ac.currentTime + .08; t0 = naechster - schritt * SCHLAG / 4; if (!uhr) uhr = setInterval(plane, 35);
  };
  m.zu = () => { if (m.ac && m.ac.close) m.ac.close().catch(() => {}); m.ac = null; stimme.still(); };
  m.puls = () => { const t = m.ac && m.ac.state === "running" ? m.ac.currentTime - naechster + SCHLAG * 100 + (schritt % 4) * SCHLAG / 4 : performance.now() / 1000; const p = (t / SCHLAG) % 1; return Math.exp(-(p < 0 ? p + 1 : p) * 4.5); };
  const da = () => m.an && m.ac && m.ac.state === "running";
  const TON = [null, [[0, 4], [.4, 4]], [[0, -2], [.06, -2], [.32, 5]], [[0, 0], [.14, -5], [.24, -5], [.44, 1]], [[0, 7], [.3, -4]], [[0, 0], [.2, 0]]];
  m.greif = (ton, i) => { if (da()) saite(m.ac.currentTime, 62 + i * 3, .42, bus, TON[ton]); };
  m.boom = (kette, rauschig) => { if (!da()) return; const t = m.ac.currentTime, k = Math.min(kette, 14);
    osz(t, "sine", 110, .5, .003, .5, { ende: 36, ziel: bus }); zisch(t, .2, .5, 900, "bandpass", bus, .6, 5200);
    for (let i = 0; i < 4; i++) { const n = k + i, me = PENTA[n % 5] + 12 * Math.floor(n / 5) + 12; saite(t + i * SCHLAG / 8, me, .26 - i * .03, bus); osz(t + i * SCHLAG / 8, "sine", hz(me + 12), .05, .004, .5, { ziel: bus, nass: .8 }); }
    if (rauschig) osz(t, "sawtooth", hz(69), .05, .01, .5, { ziel: bus, filter: [5000, 300, 3], nass: 1 }); };
  m.dumpf = () => { if (!da()) return; const t = m.ac.currentTime; osz(t, "triangle", 130, .28, .004, .22, { ende: 78, ziel: bus }); osz(t, "triangle", 138, .2, .004, .22, { ende: 70, ziel: bus }); };
  m.platsch = l => { if (da()) osz(m.ac.currentTime, "sine", 420 + Math.random() * 260, Math.min(.05, l), .003, .07, { ende: 190, ziel: bus, nass: .4 }); };
  m.steig = () => { if (!da()) return; const t = m.ac.currentTime; zisch(t, .2, 1.1, 400, "bandpass", bus, 1.4, 9000); [0, 1, 2, 3, 4, 5, 6, 7].forEach(i => saite(t + i * SCHLAG / 4, PENTA[i % 5] + 12 * Math.floor(i / 5) + 12, .3, bus)); };
  m.ende = () => { if (!da()) return; const t = m.ac.currentTime; [69, 64, 60, 57, 45].forEach((n, i) => saite(t + i * .19, n, .4, bus)); osz(t, "sine", 160, .5, .01, 1.6, { ende: 30, ziel: bus }); };

  /* Stimme: ein <audio>-Element, beim ersten Tipp entsperrt; die Musik tritt dabei kurz zurück */
  const el = new Audio(), clips = new Map(); let wach = false, nr = 0;
  const stimme = m.stimme = {
    wecke() { if (wach) return; wach = true; el.src = "data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA="; el.play().catch(() => {}); },
    hole(k) { if (!clips.has(k)) clips.set(k, fetch(`../yunkai/a/${k}.mp3${TONSTAND}`).then(r => { if (!r.ok) throw 0; return r.blob(); }).then(b => URL.createObjectURL(b)).catch(() => { clips.delete(k); return null; })); return clips.get(k); },
    async sag(k) { if (!m.an) return; const n = ++nr, u = await stimme.hole(k); if (!u || n !== nr) return; el.src = u; if (da()) { bus.gain.setTargetAtTime(.38, m.ac.currentTime, .03); el.onended = () => { if (bus && da()) bus.gain.setTargetAtTime(1, m.ac.currentTime, .15); }; setTimeout(() => { if (n === nr && da()) bus.gain.setTargetAtTime(1, m.ac.currentTime, .15); }, 1600); } el.play().catch(() => {}); },
    still() { nr++; el.pause(); } };
  return m;
})();

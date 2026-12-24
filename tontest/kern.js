// Merkmale der Silbe: läuft unverändert im Browser und in Node.
import { analyse } from "./pitch.js";
export const K = 16;
const interp = (x, xs, ys) => {
  if (x <= xs[0]) return ys[0];
  for (let i = 1; i < xs.length; i++) if (x <= xs[i]) return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1]);
  return ys[ys.length - 1];
};
// Rückgabe null: zu wenig Stimme gefunden
export function silbe(x) {
  const { st, rms, peak } = analyse(x), n = st.length, e = [];
  for (let i = 0; i < n; i++) e.push(20 * Math.log10(rms[i] / peak + 1e-4));
  // stimmhafte Abschnitte; Lücken bis 150 ms (Knarrstimme bei Ton 3) gehören dazu
  let teile = [], t = null;
  for (let i = 0; i < n; i++) {
    if (isNaN(st[i]) || e[i] <= -32) continue;
    if (t && i - t.v[t.v.length - 1] <= 15) t.v.push(i); else teile.push(t = { v: [i], p: 0 });
    t.p += rms[i] * rms[i];
  }
  t = teile.sort((a, b) => b.p - a.p)[0];
  if (!t || t.v.length < 8) return null;
  const v = t.v, a = v[0], b = v[v.length - 1], ys = v.map(i => st[i]), alle = Array.from({ length: n }, (_, i) => i);
  const hoehe = [], laut = [], stimme = [], da = [...st].map(s => isNaN(s) ? 0 : 1);
  for (let k = 0; k < K; k++) {
    const p = a + (b - a) * k / (K - 1);
    hoehe.push(interp(p, v, ys)); laut.push(interp(p, alle, e)); stimme.push(interp(p, alle, da));
  }
  return { hoehe, laut, stimme, dauer: (b - a) / 100 };
}
// Stimmlage aus mehreren Aufnahmen: Mitte und halbe Spanne in Halbtönen
export function stimmlage(liste) {
  const q = liste.flatMap(s => s.hoehe).sort((a, b) => a - b), p = f => { const i = f * (q.length - 1), j = Math.floor(i); return q[j] + (i - j) * ((q[j + 1] ?? q[j]) - q[j]); };
  return { mitte: p(.5), spanne: Math.max(1.5, (p(.9) - p(.1)) / 2) };
}
export function merkmale(s, l) {
  const z = s.hoehe.map(h => (h - l.mitte) / l.spanne);
  const g = z.map((_, i) => i === 0 ? z[1] - z[0] : i === K - 1 ? z[i] - z[i - 1] : (z[i + 1] - z[i - 1]) / 2);
  return [...z, ...s.laut.map(v => v / 15), ...s.stimme, s.dauer * 2, Math.max(...z) - Math.min(...z), ...g];
}
// Wahrscheinlichkeit für Ton 1 bis 4
export function erkenne(f, modell) {
  const sum = [0, 0, 0, 0];
  for (const m of modell) {
    const x = f.map((v, i) => (v - m.mw[i]) / m.sd[i]);
    const h = m.b1.map((b, j) => Math.max(0, x.reduce((s, v, i) => s + v * m.w1[i][j], b)));
    const o = m.b2.map((b, j) => h.reduce((s, v, i) => s + v * m.w2[i][j], b)), mx = Math.max(...o), ex = o.map(v => Math.exp(v - mx)), S = ex.reduce((a, b) => a + b);
    ex.forEach((v, i) => sum[i] += v / S / modell.length);
  }
  return sum;
}

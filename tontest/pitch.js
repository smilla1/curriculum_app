// Tonhöhenverlauf aus 16-kHz-Mono, läuft unverändert im Browser und in Node.
export const SR = 16000, HOP = 160;
const FMIN = 65, FMAX = 480, W = 480;
export function analyse(x) {
  const lmin = Math.floor(SR / FMAX), lmax = Math.ceil(SR / FMIN);
  const n = Math.max(0, Math.floor((x.length - W - lmax) / HOP));
  const rms = new Float32Array(n), cands = [];
  let top = 0; for (const v of x) top = Math.max(top, Math.abs(v));
  for (let i = 0; i < n; i++) {
    const o = i * HOP; let m = 0, a = 0;
    for (let k = 0; k < W + lmax; k++) a = Math.max(a, Math.abs(x[o + k]));
    if (a < top * 0.01) { rms[i] = a / 2; cands.push([]); continue; }
    for (let k = 0; k < W + lmax; k++) m += x[o + k];
    m /= W + lmax;
    let e0 = 1e-9;
    for (let k = 0; k < W; k++) e0 += (x[o + k] - m) ** 2;
    rms[i] = Math.sqrt(e0 / W);
    const r = new Float32Array(lmax + 2);
    let e1 = 1e-9;
    for (let k = 0; k < W; k++) e1 += (x[o + k + lmin - 1] - m) ** 2;
    for (let l = lmin - 1; l <= lmax; l++) {
      let s = 0;
      for (let k = 0; k < W; k++) s += (x[o + k] - m) * (x[o + k + l] - m);
      r[l] = s / Math.sqrt(e0 * e1);
      e1 += (x[o + W + l] - m) ** 2 - (x[o + l] - m) ** 2;
    }
    const c = [];
    for (let l = lmin; l < lmax; l++) if (r[l] > 0.25 && r[l] >= r[l - 1] && r[l] > r[l + 1]) {
      const d = (r[l - 1] - r[l + 1]) / (2 * (r[l - 1] - 2 * r[l] + r[l + 1]) || 1);
      c.push([12 * Math.log2(SR / (l + d) / 100), r[l] - 0.0003 * l]);
    }
    c.sort((a, b) => b[1] - a[1]);
    cands.push(c.slice(0, 7));
  }
  const peak = [...rms].sort((a, b) => a - b)[Math.floor(n * 0.97)] || 1e-6;
  // Viterbi: Kandidat -1 = stimmlos
  const cost = [], back = [];
  for (let i = 0; i < n; i++) {
    const quiet = rms[i] < peak * 0.03;
    const opts = [[null, quiet ? 0 : 0.62], ...cands[i].map(c => [c[0], (quiet ? 0.6 : 0) + 1 - c[1]])];
    cost.push([]); back.push([]);
    opts.forEach(([p, c], j) => {
      if (!i) { cost[0][j] = c; back[0][j] = 0; return; }
      let best = 1e9, bj = 0;
      for (let k = 0; k < cost[i - 1].length; k++) {
        const q = k ? cands[i - 1][k - 1][0] : null;
        const t = p === null && q === null ? 0 : p === null || q === null ? 0.25 : Math.min(1.5, 0.09 * Math.abs(p - q));
        if (cost[i - 1][k] + t < best) { best = cost[i - 1][k] + t; bj = k; }
      }
      cost[i][j] = best + c; back[i][j] = bj;
    });
  }
  const st = new Float32Array(n).fill(NaN);
  if (n) {
    let j = cost[n - 1].indexOf(Math.min(...cost[n - 1]));
    for (let i = n - 1; i >= 0; i--) { if (j) st[i] = cands[i][j - 1][0]; j = back[i][j]; }
  }
  return { st, rms, peak };
}

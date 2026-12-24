import { silbe } from '../kern.js'; import fs from 'fs'; import { execFileSync } from 'child_process';
const [, , jf, of, s, S] = process.argv, out = [];
JSON.parse(fs.readFileSync(jf)).forEach((j, i) => {
  if (i % +S !== +s) return;
  const b = execFileSync('ffmpeg', ['-v', 'error', '-threads', '1', '-i', j.file, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], { maxBuffer: 1e8 });
  const x = new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + (b.length & ~3)));
  if (j.snr) { let p = 0; for (const v of x) p += v * v; p = Math.sqrt(p / x.length);
    let y = 0, seed = i + 1, lx = 0, hp = 0; const g = p * 10 ** (-j.snr / 20) * 1.8;
    for (let k = 0; k < x.length; k++) { seed = (seed * 1103515245 + 12345) % 2147483648; y = .8 * y + .6 * (seed / 1073741824 - 1); const v = x[k] + g * y; hp = .94 * (hp + v - lx); lx = v; x[k] = hp; } }
  out.push({ id: j.id, s: silbe(x) });
});
fs.writeFileSync(`${of}.${s}`, JSON.stringify(out));

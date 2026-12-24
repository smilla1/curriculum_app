import { silbe, stimmlage, merkmale, erkenne } from '../kern.js'; import M from '../modell.js'; import fs from 'fs'; import { execFileSync } from 'child_process';
const ein = `多|duō|viel|1 男|nán|Mann, männlich|2 马|mǎ|Pferd|3 卖|mài|verkaufen|4 深|shēn|tief|1 龙|lóng|Drache|2 走|zǒu|gehen|3 住|zhù|wohnen|4`;
const ueb = `开|kāi|öffnen|1 山|shān|Berg|1 书|shū|Buch|1 天|tiān|Himmel, Tag|1 花|huā|Blume|1 鸡|jī|Huhn|1 猪|zhū|Schwein|1 香|xiāng|duftend|1 牛|niú|Rind|2 羊|yáng|Schaf|2 鱼|yú|Fisch|2 茶|chá|Tee|2 门|mén|Tür|2 来|lái|kommen|2 人|rén|Mensch|2 国|guó|Land|2 小|xiǎo|klein|3 写|xiě|schreiben|3 狗|gǒu|Hund|3 水|shuǐ|Wasser|3 买|mǎi|kaufen|3 老|lǎo|alt|3 等|děng|warten|3 雪|xuě|Schnee|3 四|sì|vier|4 饿|è|hungrig|4 坐|zuò|sitzen|4 树|shù|Baum|4 笑|xiào|lachen|4 问|wèn|fragen|4 菜|cài|Gemüse, Gericht|4 话|huà|Rede, Worte|4`;
const auf = s => s.split(/ (?=\p{Script=Han}\|)/u).map(z => { const [zh, py, de, t] = z.split('|'); return { zh, py, de, t: +t }; });
const E = auf(ein), U = auf(ueb), ziel = new URL('..', import.meta.url).pathname, quelle = process.argv[2];
for (const w of [...E, ...U]) {
  w.a = [...w.zh].map(c => c.codePointAt(0).toString(16)).join('') + '.mp3';
  const q = `${quelle}/64k/hsk/cmn-${w.zh}.mp3`;
  fs.copyFileSync(q, `${ziel}a/${w.a}`);
  const b = execFileSync('ffmpeg', ['-v', 'error', '-i', q, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], { maxBuffer: 1e8 });
  w.x = silbe(new Float32Array(b.buffer.slice(b.byteOffset, b.byteOffset + (b.length & ~3))));
}
const l = stimmlage(E.map(w => w.x));
for (const w of [...E, ...U]) { const f = merkmale(w.x, l), p = erkenne(f, M); w.k = f.slice(0, 16).map(v => +v.toFixed(2)); if (p[w.t - 1] < .7) console.log(w.zh, w.t, p.map(v => v.toFixed(2)).join(' ')); delete w.x; }
fs.writeFileSync(`${ziel}daten.js`, '// Erzeugt von tontest/build/daten.mjs. k = Tonkurve der Sprecherin.\nexport const EINMESSEN = ' + JSON.stringify(E) + ';\nexport const UEBEN = ' + JSON.stringify(U) + ';\n');
console.log(l, E.length, U.length);

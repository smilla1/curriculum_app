/* Leben auf der Insel: bewegte Teile, Tag und Nacht nach Uhrzeit, Bewohner. Zeichnet die ganze Insel mit WebGL 2, welt.js liefert nur Kamera und Reihenfolge.
   Jedes Teil ist ein Rechteck, das die Grafikkarte verschiebt, dreht und einfärbt; so läuft alles mit der Bildrate des Geräts. Bei „Bewegung reduzieren“ steht alles still. */
"use strict";
window.LEBEN = (() => {
  const D = window.LEBENDATEN, GB = 384, GH = 535, API = { stunde: null, wer: null, daten: D, fps: 0 }, cv = document.createElement("canvas"), gl = cv.getContext("webgl2", { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: "high-performance" });
  const FUSS = { wohnung: [222, 424], innenstadt: [192, 430], schiff: [192, 424], spiele: [112, 404], tiere: [118, 416] }, { sin, cos, PI, min, max, floor, pow, hypot } = Math;

  /* ---------- Tageszeit ---------- */
  const TAG = [[0, 44, 58, 124, 1], [5, 50, 64, 130, 1], [6.5, 168, 138, 158, .6], [8, 255, 232, 214, 0], [10, 255, 255, 255, 0], [15.5, 255, 255, 255, 0], [17.3, 255, 218, 176, .15], [18.7, 226, 146, 126, .75], [20, 124, 98, 158, 1], [21.5, 48, 62, 128, 1], [24, 44, 58, 124, 1]];
  const stunde = API.uhr = () => { if (API.stunde != null) return API.stunde; const d = new Date(); return d.getHours() + d.getMinutes() / 60; };
  API.lage = () => { const h = stunde(); let i = 1; while (TAG[i][0] < h) i++; const a = TAG[i - 1], b = TAG[i], f = (h - a[0]) / (b[0] - a[0]), m = k => a[k] + (b[k] - a[k]) * f; return { f: [m(1) / 255, m(2) / 255, m(3) / 255], licht: m(4) }; };
  API.himmel = () => { const h = stunde(); return h < 5 || h >= 21 ? "nacht" : h < 10 ? "morgen" : h < 17 ? "tag" : "abend"; };
  API.gl = !!gl; if (!gl) return API;

  /* ---------- Grafikkarte ---------- */
  cv.id = "lebenc"; cv.setAttribute("aria-hidden", "true"); cv.hidden = true; document.querySelector("#inselc").before(cv);
  let U, bilder = {}, warte = [], b0 = 1, h0 = 1, zustand = -1, gebunden = null;
  function start() {
    const p = gl.createProgram(), s = (t, q) => { const o = gl.createShader(t); gl.shaderSource(o, q); gl.compileShader(o); gl.attachShader(p, o); };
    s(gl.VERTEX_SHADER, "#version 300 es\nin vec4 a;uniform vec2 R;out vec2 u;void main(){u=a.zw;gl_Position=vec4(a.x/R.x*2.-1.,1.-a.y/R.y*2.,0.,1.);}");
    s(gl.FRAGMENT_SHADER, "#version 300 es\nprecision mediump float;in vec2 u;uniform sampler2D T;uniform vec4 F;uniform float L;out vec4 o;void main(){vec4 t=texture(T,u);if(L>.5){vec3 c=t.rgb*F.rgb*F.a;o=vec4(c,max(c.r,max(c.g,c.b)));}else o=vec4(t.rgb*F.rgb,t.a)*F.a;}");
    gl.linkProgram(p); gl.useProgram(p); U = { R: gl.getUniformLocation(p, "R"), F: gl.getUniformLocation(p, "F"), L: gl.getUniformLocation(p, "L") }; gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, 64, gl.DYNAMIC_DRAW); const a = gl.getAttribLocation(p, "a"); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 4, gl.FLOAT, false, 0, 0); gl.enable(gl.BLEND); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); bilder = {}; warte = []; zustand = -1; gebunden = null; gemacht();
  }
  function textur(q, b, h) { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gebunden = null; gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, q); gl.generateMipmap(gl.TEXTURE_2D); for (const [k, v] of [["MIN_FILTER", "LINEAR_MIPMAP_LINEAR"], ["MAG_FILTER", "LINEAR"], ["WRAP_S", "CLAMP_TO_EDGE"], ["WRAP_T", "CLAMP_TO_EDGE"]]) gl.texParameteri(gl.TEXTURE_2D, gl["TEXTURE_" + k], gl[v]); return { t, b, h, seit: performance.now() }; }
  const quelle = n => D[n.split("_")[0]] ? (window.LEBENBILD ? LEBENBILD[n] : `insel/leben/${n}.webp`) : inselBild(n);
  function hole(n) { // lädt im Hintergrund, je Takt gehen nur so viele Bilder zur Grafikkarte, wie in 6 ms passen
    const q = bilder[n]; if (q) return q.t ? q : null; bilder[n] = {}; const b = new Image(); b.src = quelle(n); b.decode().then(() => warte.push([n, b]), () => delete bilder[n]); return null; }
  function gemacht() { // gerechnete Bilder: Kegel, Schein, Schatten, Ring, Sechseck
    const mache = (n, b, h, f) => { const c = document.createElement("canvas"); c.width = b; c.height = h; const x = c.getContext("2d"); f(x); bilder[n] = textur(c, b, h); };
    mache("#kegel", 256, 128, x => { const b = x.createImageData(256, 128); for (let i = 0; i < 256; i++) for (let j = 0; j < 128; j++) { const w = 5 + i * .21, q = Math.abs(j - 63.5) / w, a = q < 1 ? pow(1 - q * q, 1.6) * pow(1 - i / 255, 1.35) : 0, k = (j * 256 + i) * 4; b.data[k] = 255; b.data[k + 1] = 226; b.data[k + 2] = 150; b.data[k + 3] = 255 * a; } x.putImageData(b, 0, 0); });
    mache("#schein", 128, 128, x => { const g = x.createRadialGradient(64, 64, 0, 64, 64, 63); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(.12, "rgba(255,255,255,.8)"); g.addColorStop(.35, "rgba(255,255,255,.25)"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
    mache("#punkt", 64, 64, x => { const g = x.createRadialGradient(26, 22, 2, 32, 32, 30); g.addColorStop(0, "#fff"); g.addColorStop(.7, "#fbf3df"); g.addColorStop(1, "#d8cbb0"); x.fillStyle = g; x.beginPath(); x.arc(32, 32, 30, 0, 7); x.fill(); });
    mache("#schatten", 64, 64, x => { const g = x.createRadialGradient(32, 32, 8, 32, 32, 32); g.addColorStop(0, "#fff"); g.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = g; x.fillRect(0, 0, 64, 64); });
    mache("#ring", 64, 64, x => { x.strokeStyle = "#fff"; x.lineWidth = 5; x.beginPath(); x.arc(32, 32, 27, 0, 7); x.stroke(); });
    const sechs = (x, f) => { x.beginPath(); for (let i = 0; i < 6; i++) x.lineTo(128 + 124 * sin(i * PI / 3), 128 - 124 * cos(i * PI / 3)); x.closePath(); f(); }; mache("#platz", 256, 256, x => { x.fillStyle = "#fff"; sechs(x, () => x.fill()); }); mache("#rand", 256, 256, x => { x.strokeStyle = "#fff"; x.lineWidth = 5; sechs(x, () => x.stroke()); });
  }
  const V = new Float32Array(16);
  function male(t, e, u, f, a = 1, licht = 0) { // e: Ecken [x0,y0, x1,y1 (rechts), x2,y2 (unten), x3,y3], u: Ausschnitt [u0,v0,u1,v1]
    if (!t || a <= .003) return; if (gebunden !== t.t) gl.bindTexture(gl.TEXTURE_2D, gebunden = t.t); if (licht !== zustand) { zustand = licht; gl.uniform1f(U.L, licht); licht ? gl.blendFunc(gl.ONE, gl.ONE) : gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); }
    V[0] = e[0]; V[1] = e[1]; V[2] = u[0]; V[3] = u[1]; V[4] = e[2]; V[5] = e[3]; V[6] = u[2]; V[7] = u[1]; V[8] = e[4]; V[9] = e[5]; V[10] = u[0]; V[11] = u[3]; V[12] = e[6]; V[13] = e[7]; V[14] = u[2]; V[15] = u[3];
    gl.bufferSubData(gl.ARRAY_BUFFER, 0, V); gl.uniform4f(U.F, f[0], f[1], f[2], a); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }
  const GANZ = [0, 0, 1, 1], WEISS = [1, 1, 1], kasten = (x, y, b, h) => [x, y, x + b, y, x, y + h, x + b, y + h];
  const mitte = (n, x, y, b, h, f, a, licht) => male(bilder[n], kasten(x - b / 2, y - h / 2, b, h), GANZ, f, a, licht);

  /* ---------- Teile der fünf Stücke ---------- */
  const uhren = {}, S = id => uhren[id] || (uhren[id] = { zeit: Math.random() * 20, vor: 0, eil: 0 });
  API.tipp = id => { if (D[id]) S(id).eil = performance.now() + 2600; };
  // O: Lage des Stücks {x, y, s, a}, f: Farbe der Tageszeit. ab(px, py) bildet Bildpunkte des Stücks beliebig ab.
  function teil(id, n, O, f, ab, a = 1) { const t = hole(id + "_e"), m = D[id].t[n]; if (!t || !m) return; const e = []; for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const p = ab ? ab(m.x + i * m.b, m.y + j * m.h) : [m.x + i * m.b, m.y + j * m.h]; e.push(O.x + p[0] * O.s, O.y + p[1] * O.s); } male(t, e, [m.u / t.b, m.v / t.h, (m.u + m.b) / t.b, (m.v + m.h) / t.h], f, a * O.a); }
  const dreh = ([cx, cy], w, dx = 0, dy = 0) => { const c = cos(w), s = sin(w); return (x, y) => [cx + (x - cx) * c - (y - cy) * s + dx, cy + (x - cx) * s + (y - cy) * c + dy]; };
  const hell = (f, l) => f.map(v => v + (1 - v) * l), LICHTER = (id, O, l) => { const t = l > .01 && hole(id + "_n"); if (t) male(t, kasten(O.x, O.y, GB * O.s, GH * O.s), GANZ, WEISS, l * O.a, 1); };
  const mod = x => x - floor(x), zuf = n => mod(sin(n * 127.1) * 43758.5);
  const STUECK = {
    wohnung(O, f, l, t) { LICHTER("wohnung", O, l); // kleine weiße Wolken, jede wächst, steigt und treibt nach rechts
      const [u, v] = D.wohnung.p.rauch, n = 5, w = []; for (let i = 0; i < n; i++) w.push(mod(t / 8 + i / n), i, floor(t / 8 + i / n)); const r = []; for (let i = 0; i < n; i++) r.push([w[i * 3], w[i * 3 + 1] + w[i * 3 + 2] * n]); r.sort((a, b) => b[0] - a[0]);
      for (const [p, nr] of r) { const m = "puff" + nr % 3, k = D.wohnung.t[m], auf = 1 - pow(1 - min(1, p / .16), 3), weg = p > .8 ? 1 - pow((p - .8) / .2, 2) : 1, g = (.2 + .4 * pow(p, .8)) * auf * (.9 + .25 * zuf(nr)) * (.6 + .4 * weg), x = u + 4 + 58 * p * p + sin(p * 6 + nr * 2.1) * 5 * p, y = v + 4 - 150 * pow(p, .9) - k.h * g * .5; teil("wohnung", m, O, hell(f, .12 * l), (px, py) => [x + (px - k.x - k.b / 2) * g, y + (py - k.y - k.h / 2) * g], weg); } },
    innenstadt(O, f, l, t) { LICHTER("innenstadt", O, l); const p = D.innenstadt.p, m = D.innenstadt.t.tropfen, z = p.tropfen, g = hell(f, .85 * l).map((v, i) => v * [.8, .93, 1][i]);
      for (let i = 0; i < 9; i++) { const e = p["s" + String(7 + i).padStart(2, "0") + ".8"]; if (!e[2]) continue; for (let k = 0; k < 2; k++) { const q = mod(t * .8 + i * .37 + k / 2), b = (5 + 30 * q) * O.s; mitte("#ring", O.x + e[0] * O.s, O.y + (e[1] + 1) * O.s, b, b * .62, hell(g, .4), .75 * (1 - q) * O.a); } }
      for (let i = 0; i < 16; i++) { const oben = i < 7, n = oben ? 4 : 5, na = "s" + String(i).padStart(2, "0") + "."; for (let k = 0; k < n; k++) { const q = mod(t * (oben ? .95 : .8) + k / n + i * .618), w = (oben ? q * .7 + q * q * .3 : q * .55 + q * q * .45) * 8, j = min(7, floor(w)), a = p[na + j], b = p[na + (j + 1)], u = w - j; if (!(u < .5 ? a : b)[2]) continue; const x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u, gr = (oben ? .46 : .6) * (.8 + .4 * zuf(i * 9 + k)); teil("innenstadt", "tropfen", O, g, (px, py) => [x + (px - z[0]) * gr, y + (py - z[1]) * gr * 1.15]); } } },
    schiff(O, f, l, t) { const n = 36, r = hole("schiff_nt"); if (l > .01 && r) { const p = mod(t / TURM) * 2 % 1 * n, i = floor(p) % n; for (const [k, a] of [[i, 1 - p + floor(p)], [(i + 1) % n, p - floor(p)]]) male(r, kasten(O.x + 2 * O.s, O.y + 2 * O.s, (GB - 4) * O.s, (GH - 4) * O.s), [(k % 6 + .008) / 6, (floor(k / 6) + .008) / 6, (k % 6 + .992) / 6, (floor(k / 6) + .992) / 6], WEISS, l * a * O.a, 1); } },
    spiele(O, f, l, t) { const p = D.spiele.p, w = t / 15 * 2 * PI, g = hell(f, .55 * l), c = p.c, U_ = [p.ex[0] - c[0], p.ex[1] - c[1]], W = [p.ez[0] - c[0], p.ez[1] - c[1]], det = U_[0] * W[1] - U_[1] * W[0], cw = cos(w), sw = sin(w), ort = (z, a) => [z[0] + U_[0] * sin(a) + W[0] * cos(a), z[1] + U_[1] * sin(a) + W[1] * cos(a)];
      teil("spiele", "speichen", O, g, (x, y) => { x -= c[0]; y -= c[1]; const a = (x * W[1] - y * W[0]) / det, b = (U_[0] * y - U_[1] * x) / det, q = a * cw + b * sw, r = b * cw - a * sw; return [c[0] + q * U_[0] + r * W[0], c[1] + q * U_[1] + r * W[1]]; });
      for (let i = 0; i < 8; i++) { const n = i % 4, a0 = n * PI / 4, von = ort(c, a0), a = i * PI / 4 + w, z = ort(c, a); teil("spiele", "g" + n, O, g, dreh(von, .1 * sin(t * 1.7 + i * 1.3), z[0] - von[0], z[1] - von[1])); }
      teil("spiele", "ring", O, g); for (let i = 0; i < 24; i++) { const z = ort(p.bc, i * PI / 12 + w); mitte("#punkt", O.x + z[0] * O.s, O.y + z[1] * O.s, 7 * O.s, 7 * O.s, hell(f, l), O.a); } teil("spiele", "vorn", O, f); LICHTER("spiele", O, l);
      if (l > .01) for (let i = 0; i < 24; i++) { const z = ort(p.bc, i * PI / 12 + w); if (z[1] > c[1] + 34 && z[0] > c[0] + 34) continue; const an = .55 + .45 * sin(t * 4 + i * PI), b = 25 * O.s; mitte("#schein", O.x + z[0] * O.s, O.y + z[1] * O.s, b, b, i % 2 ? [1, .52, .36] : [1, .82, .4], l * an * O.a, 1); } },
    tiere(O, f, l, t) { LICHTER("tiere", O, l); const p = D.tiere.p, g = hell(f, .12 * l), kaut = pow(max(0, sin(t * .9)), .5), nick = sin(t * 9) * kaut, zu = mod(t / 3.7) < .035 || mod(t / 3.7 + .06) < .03;
      teil("tiere", zu ? "kopfzu" : "kopf", O, g, dreh(p.kopf, .055 * sin(t * .8) + .035 * sin(t * 2.1), 1.5 * sin(t * .8), 1.1 * nick)); teil("tiere", "arm", O, g, dreh(p.arm, -.13 * kaut + .012 * nick, -3 * kaut, -5 * kaut + .8 * nick)); }
  };
  const TURM = 11; // Sekunden je Umdrehung
  function strahl(O, kraft, t) { const o = D.schiff.p.lampe, X = O.x + o[0] * O.s, Y = O.y + o[1] * O.s, w0 = (18 / 180 + 2 * mod(t / TURM)) * PI, R = 600 * O.s, si = sin(40 * PI / 180);
    for (const k of [0, PI]) { const w = w0 + k, vorn = -sin(w), ex = cos(w), ey = -sin(w) * si + .08, l = hypot(ex, ey), nx = -ey / l * R * .2, ny = ex / l * R * .2; male(bilder["#kegel"], [X - nx, Y - ny, X + ex * R - nx, Y + ey * R - ny, X + nx, Y + ny, X + ex * R + nx, Y + ey * R + ny], GANZ, WEISS, kraft * (.72 + .2 * vorn), 1); const f = pow(max(0, vorn), 10) * kraft; mitte("#schein", X, Y, 190 * O.s, 190 * O.s, [1, .92, .7], f, 1); } }
  function figur(id, O, l) { // steigt hoch, winkt, solange gesprochen wird
    const b = hole(id + "_wer"); if (!b) return; const t = (performance.now() - API.wer.seit) / 1000, e = Himmel.ruhig.matches ? 1 : min(1, t / .45), g = e < 1 ? 1 + 1.7 * pow(e - 1, 3) + .7 * pow(e - 1, 2) : 1, winkt = !Himmel.ruhig.matches && (t < 3.2 || API.wer.redet && API.wer.redet()), n = winkt ? floor(t * 25) % 24 : 0, [u, v] = FUSS[id], h = 142 * g * O.s, w = h * 200 / 231, x = O.x + u * O.s, y = O.y + v * O.s;
    mitte("#schatten", x, y - O.s, 62 * g * O.s, 25 * g * O.s, [.06, .09, .19], .4); male(b, kasten(x - w / 2, y - h * .865, w, h), [n % 6 / 6 + .001, floor(n / 6) / 4 + .001, (n % 6 + 1) / 6 - .001, (floor(n / 6) + 1) / 4 - .001], [1 - .34 * l, 1 - .33 * l, 1 - .24 * l]); API.wer.x = x; }

  /* ---------- Ein Bild ---------- */
  let dichte = min(2, devicePixelRatio || 1), letzte = 0, mittel = 16, zaehler = 0;
  API.insel = (liste, plaetze) => { // liste: [{id, x, y, s, a}] von hinten nach vorn, plaetze: leere Sechsecke [x, y, breite, höhe, Füllung, Rand]
    const jetzt = performance.now(), dt = jetzt - letzte; letzte = jetzt; if (dt < 250) { mittel += (dt - mittel) * .05; API.fps = Math.round(1000 / mittel); if (++zaehler > 90) { zaehler = 0; if (mittel > 21 && dichte > 1.25 && !document.hidden) dichte = max(1.25, dichte - .25); } } // zu langsam: etwas gröber zeichnen
    if (cv.hidden) cv.hidden = false; const b = innerWidth, h = innerHeight, B = Math.round(b * dichte), H = Math.round(h * dichte); if (cv.width !== B || cv.height !== H) { cv.width = B; cv.height = H; } gl.viewport(0, 0, B, H); gl.uniform2f(U.R, b, h); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    while (warte.length && performance.now() - jetzt < 6) { const [n, q] = warte.shift(); bilder[n] = textur(q, q.naturalWidth, q.naturalHeight); }
    const l = API.lage(), ruhig = Himmel.ruhig.matches; let turm = null, wer = null;
    for (const [x, y, w, k, fu, ra] of plaetze) { mitte("#platz", x, y, w, k, l.f, fu); mitte("#rand", x, y, w, k, WEISS, ra); }
    for (const O of liste) { const id = O.id, q = hole(id), D_ = D[id]; if (!q) continue; O.a *= min(1, (jetzt - q.seit) / 300); male(q, kasten(O.x, O.y, GB * O.s, GH * O.s), GANZ, l.f, O.a); if (!D_) continue;
      const u = S(id), d = min(.1, (jetzt - u.vor) / 1000); u.vor = jetzt; if (!ruhig) u.zeit += d * (1 + 2.2 * min(1, max(0, (u.eil - jetzt) / 1300))); STUECK[id](O, l.f, l.licht, u.zeit); if (id === "schiff" && O.a > .9) turm = O; if (API.wer && API.wer.id === id) wer = O; }
    if (turm) strahl(turm, max(.1, l.licht), S("schiff").zeit); if (wer) figur(wer.id, wer, l.licht);
  };
  API.aus = () => { cv.hidden = true; };
  API.lade = () => { for (const id in D) { hole(id); hole(id + "_n"); if (Object.keys(D[id].t).length) hole(id + "_e"); hole(id + "_wer"); } hole("schiff_nt"); };
  cv.addEventListener("webglcontextlost", e => e.preventDefault()); cv.addEventListener("webglcontextrestored", start); start(); return API;
})();

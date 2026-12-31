/* Der Himmel: Wolken als Fragment-Shader. wolken 0…1 (klar … Sturm), Böen verschieben und lichten die Wolken unter dem Finger. */
"use strict";
window.Himmel = (() => {
  const cv = document.getElementById("himmel"), ruhig = matchMedia("(prefers-reduced-motion: reduce)");
  const gl = cv.getContext("webgl", { antialias: false, alpha: false, powerPreference: "low-power" });
  const PAL = { // Zenit, Mitte, Horizont, Licht
    morgen: ["1c3468", "66578f", "f2a184", "ffe3c4"], tag: ["103a73", "2b6fb0", "f0b27a", "fff0d0"],
    abend: ["1e1747", "7a3868", "f58b52", "ffd59a"], nacht: ["040819", "0d1d42", "2a4675", "c9d8ff"] };
  const rgb = h => [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16) / 255);
  const zeit = () => { const h = new Date().getHours(); return h < 5 || h >= 21 ? "nacht" : h < 10 ? "morgen" : h < 17 ? "tag" : "abend"; };
  const z = { wolken: .8, ziel: .8, atem: 0, blitz: 0, gestirn: 1, pal: PAL[zeit()].map(rgb), palziel: null, nacht: zeit() === "nacht" ? 1 : 0 };
  z.palziel = z.pal.map(c => [...c]); z.nachtziel = z.nacht;
  const boeen = []; // {x, y, dx, dy}
  const API = { z, ruhig,
    setze(w, sofort) { z.ziel = w; if (sofort) z.wolken = w; },
    boe(x, y, dx, dy) { // Bildschirmpunkte
      const h = innerHeight; boeen.push({ x: (x - innerWidth / 2) / h, y: (h / 2 - y) / h, dx: dx / h, dy: -dy / h }); if (boeen.length > 8) boeen.shift(); },
    blitz() { if (!ruhig.matches) z.blitz = 1; },
    farbe(name) { const n = name || zeit(); z.palziel = PAL[n].map(rgb); z.nachtziel = n === "nacht" ? 1 : 0; },
    pause: false, ohneMond: false, bild: () => null, gl: !!gl };
  if (!gl) return API;

  const VS = "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}";
  const FS = `precision highp float;
uniform vec2 R;uniform float T,C,F,N,B,S;uniform vec3 Z,M,H,L;uniform vec4 G[8];
float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float noise(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*noise(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.5;}return s;}
float fbm2(vec2 p){float s=0.,a=.6;for(int i=0;i<2;i++){s+=a*noise(p);p=p*2.1+3.1;a*=.45;}return s;}
float wolke(vec2 p){float s=0.,a=.52;for(int i=0;i<5;i++){float n=noise(p*1.9);s+=a*(i==0?n:1.-abs(2.*n-1.));p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;a*=.46;}return s*.92-.06;}
void main(){
 vec2 uv=gl_FragCoord.xy/R,p=(gl_FragCoord.xy-.5*R)/R.y,p0=p;float hole=0.;
 for(int i=0;i<8;i++){vec2 d=p-G[i].xy;float w=exp(-dot(d,d)*22.);p-=G[i].zw*w;hole+=length(G[i].zw)*w;}
 vec2 sonne=vec2(.13,mix(-.05,.27,1.-C));float hell=(1.-C)*S,sd=length(p0-sonne),rad=mix(.05,.036,N);
 vec3 sky=mix(H,M,smoothstep(-.02,.42,uv.y));sky=mix(sky,Z,smoothstep(.32,1.,uv.y));
 float scheibe=smoothstep(rad+.0022,rad-.0022,sd);
 for(int k=0;k<2;k++){float m=k==0?46.:21.;vec2 g=p0*m,id=floor(g);float h=hash(id+float(k)*31.),h2=hash(id+7.7+float(k));
  vec2 o=vec2(.25+.5*h2,.25+.5*fract(h2*17.3));float gr=(k==0?.055:.05)*(.6+.8*fract(h*53.));
  sky+=N*mix(vec3(.75,.85,1.),vec3(1.,.93,.82),h2)*step(k==0?.72:.8,h)*exp(-pow(length(fract(g)-o)/gr,2.))*(.55+.35*sin(T*(1.+h2*2.)+h*90.))*smoothstep(.05,.5,uv.y)*(1.-scheibe);}
 sky+=L*(exp(-sd*7.)*.5+exp(-sd*24.)*.5)*hell*mix(1.,.5,N);
 vec3 kugel=L*mix(1.05,.8+.25*fbm(p0*34.),N);sky=mix(sky,kugel,scheibe*smoothstep(.25,.6,hell));
 vec2 q=p*(1.-B*.1)*vec2(1.25,1.9)+vec2(T*.014,0.);
 q+=.34*vec2(fbm2(q*1.7+T*.012),fbm2(q*1.7+9.2-T*.01));
 vec2 ls=normalize(vec2(.35,.9)+(sonne-p)*.6)*.085;
 float n=wolke(q),n2=wolke(q+ls),n3=wolke(q+ls*2.4);
 float cov=mix(.60,-.05,pow(C,.85));
 float d=smoothstep(cov,cov+mix(.13,.24,C),n-hole*1.5+(uv.y-.45)*.12);
 float lit=clamp(.5+(n-n2)*2.1+(n-n3)*1.1,0.,1.);lit=lit*lit*(3.-2.*lit);
 vec3 grau=mix(vec3(.30,.35,.47),M*1.15+.04,.4);
 vec3 dunkel=mix(mix(Z,M,.6)+.02,mix(vec3(.085,.10,.165),Z*.8,.35),smoothstep(.1,.8,C)),licht=mix(mix(mix(H,L,.65),grau*1.5,N*.75),grau*mix(1.,.95,N),smoothstep(.1,.7,C));
 vec3 w=mix(dunkel,licht,lit);
 w+=L*exp(-sd*5.)*.35*(1.-d*.6)*(.2+hell);
 w+=F*vec3(.35,.38,.5)*exp(-length(p-vec2(-.15,.25))*3.);
 vec3 c=mix(sky,w,d*mix(.9,.99,C));
 c*=1.-.25*smoothstep(.35,.95,length(p0*vec2(.9,.85)));
 c+=(hash(gl_FragCoord.xy+fract(T))-.5)/140.;
 gl_FragColor=vec4(c,1.);}`;
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(o)); return o; };
  let U = {};
  function start() {
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const a = gl.getAttribLocation(pr, "a"); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
    U = Object.fromEntries(["R", "T", "C", "F", "N", "B", "S", "Z", "M", "H", "L", "G"].map(n => [n, gl.getUniformLocation(pr, n)]));
  }
  start();
  cv.addEventListener("webglcontextlost", e => e.preventDefault()); cv.addEventListener("webglcontextrestored", start);

  let guete = Math.min(1, 620 / innerHeight), t = 40, letzte = 0, langsam = 0;
  function male(b, h) {
    if (cv.width !== b || cv.height !== h) { cv.width = b; cv.height = h; }
    gl.viewport(0, 0, b, h); gl.uniform2f(U.R, b, h); gl.uniform1f(U.T, t); gl.uniform1f(U.C, z.wolken); gl.uniform1f(U.F, z.blitz); gl.uniform1f(U.N, z.nacht); gl.uniform1f(U.B, z.atem); gl.uniform1f(U.S, z.gestirn);
    ["Z", "M", "H", "L"].forEach((n, i) => gl.uniform3fv(U[n], z.pal[i]));
    const g = new Float32Array(32); boeen.forEach((b, i) => g.set([b.x, b.y, b.dx, b.dy], i * 4)); gl.uniform4fv(U.G, g);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  function takt(jetzt) {
    requestAnimationFrame(takt);
    if (API.pause || document.hidden || jetzt - letzte < (API.abstand || 30)) return;
    const roh = letzte ? jetzt - letzte : 33, dt = Math.min(.1, roh / 1000); letzte = jetzt;
    // zu langsames Gerät: Auflösung stufenweise senken, die Wolken sind ohnehin weich
    langsam = roh > 55 && roh < 1000 ? langsam + 1 : Math.max(0, langsam - .5); if (langsam > 12 && guete > .22) { guete *= .75; langsam = 0; }
    t += dt * (ruhig.matches ? .15 : 1);
    z.wolken += (z.ziel - z.wolken) * Math.min(1, dt * 1.7); z.blitz *= Math.pow(.02, dt); z.gestirn += ((API.ohneMond ? 0 : 1) - z.gestirn) * Math.min(1, dt * 3); z.nacht += (z.nachtziel - z.nacht) * Math.min(1, dt * 2);
    z.pal.forEach((c, i) => c.forEach((_, k) => { c[k] += (z.palziel[i][k] - c[k]) * Math.min(1, dt * 2); }));
    for (let i = boeen.length - 1; i >= 0; i--) { const b = boeen[i], f = Math.pow(.25, dt); b.x += b.dx * dt * .5; b.y += b.dy * dt * .5; b.dx *= f; b.dy *= f; if (Math.hypot(b.dx, b.dy) < .004) boeen.splice(i, 1); }
    male(Math.round(innerWidth * guete), Math.round(innerHeight * guete));
  }
  requestAnimationFrame(takt);
  API.bild = (b, h) => { // Standbild für die Karte zum Teilen
    const o = document.createElement("canvas"); o.width = b; o.height = h; male(b, h); o.getContext("2d").drawImage(cv, 0, 0); return o; };
  return API;
})();

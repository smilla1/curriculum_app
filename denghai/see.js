/* Die Welt: Nachthimmel, Berge und Wasser als Shader, darin Papierlaternen als Flächen und viele kleine Lichter als Punkte.
   Blickrichtung kommt aus app.js. Im Zimmer-Modus bleibt der Hintergrund durchsichtig, dahinter liegt das Kamerabild. */
"use strict";
window.See = (() => {
  const cv = document.getElementById("see"), gl = cv.getContext("webgl", { alpha: true, premultipliedAlpha: true, antialias: false }), MAX = 9, PMAX = 3200;
  const o = { gl: !!gl, laternen: [], punkte: 0, pos: new Float32Array(PMAX * 4), far: new Float32Array(PMAX * 4), PMAX, gier: 0, nick: 0, auge: [0, 1.5, 0], zimmer: 0, dunkel: 0, ringe: [], mond: [.42, .36, -.83], phase: .5, himmel: null, sterne: 1, fov: 62, f: 1, r: [1, 0, 0], u: [0, 1, 0], v: [0, 0, -1], male() {}, bild() {} };
  o.basis = () => { const a = o.gier, b = o.nick, c = Math.cos, s = Math.sin; o.v = [s(a) * c(b), s(b), -c(a) * c(b)]; o.r = [c(a), 0, s(a)]; o.u = [-s(a) * s(b), c(b), c(a) * s(b)]; o.f = 1 / Math.tan(o.fov * Math.PI / 360); };
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  o.zeige = p => { const d = [p[0] - o.auge[0], p[1] - o.auge[1], p[2] - o.auge[2]], z = dot(d, o.v), h = innerHeight / 2; return z < .1 ? null : { x: innerWidth / 2 + dot(d, o.r) * o.f / z * h, y: h - dot(d, o.u) * o.f / z * h, z, m: o.f / z * h }; };
  o.strahl = (x, y) => { const h = innerHeight / 2, a = (x - innerWidth / 2) / h, b = (h - y) / h, d = [0, 1, 2].map(i => o.v[i] * o.f + o.r[i] * a + o.u[i] * b), l = Math.hypot(...d); return d.map(q => q / l); };
  if (!gl) return o;
  const KOPF = `precision highp float;uniform float T;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973)*11.3);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float s=0.,a=.5;for(int i=0;i<4;i++){s+=a*no(p);p=mat2(1.6,1.2,-1.2,1.6)*p+5.1;a*=.5;}return s;}`;
  const FW = KOPF + `uniform vec2 R;uniform vec3 ro,cr,cu,cv,mo,z0,z1,z2;uniform float fo,ph,st,ar,dk;uniform vec4 L[${MAX}];uniform vec3 C[${MAX}];uniform vec4 G[4];
vec3 himmel(vec3 d,float scharf){float y=max(d.y,0.);vec3 c=mix(z2,z1,smoothstep(0.,.22,y));c=mix(c,z0,smoothstep(.12,.75,y));
 float mw=dot(d,mo),md=acos(clamp(mw,-1.,1.));
 c+=vec3(.55,.62,.8)*(exp(-md*9.)*.20+exp(-md*2.6)*.07)*(.35+.65*(1.-abs(ph*2.-1.)));
 vec2 a=d.xz/max(length(d.xz),.001);
 float wo=fbm(vec2(a.x*2.2+a.y*1.3,y*7.+a.y*2.)+T*.006);c+=(z1*.5+vec3(.02,.025,.05))*smoothstep(.45,.85,wo)*exp(-y*3.2)*.8;
 if(scharf>0.){
  vec3 q=d*72.,id=floor(q);float h=h3(id);vec3 e=fract(q)-.5-(vec3(h3(id+7.),h3(id+3.),h3(id+5.))-.5)*.5;
  c+=st*step(.91,h)*exp(-dot(e,e)*(70.+90.*fract(h*91.)))*(.55+.45*sin(T*(.6+h*2.)+h*80.))*smoothstep(.03,.35,y)*mix(vec3(.75,.85,1.),vec3(1.,.9,.75),fract(h*37.))*1.5;
  float band=exp(-pow(dot(d,normalize(vec3(.5,.62,.6)))*3.4,2.));c+=st*band*vec3(.10,.11,.19)*fbm(d.xz*5.+d.y*3.)*smoothstep(.0,.4,y);
  float r=.047;if(md<r){vec3 x=normalize(cross(vec3(0,1,0),mo)),yv=cross(mo,x);vec2 m=vec2(dot(d,x),dot(d,yv))/sin(r);float mz=sqrt(max(0.,1.-dot(m,m)));float w=ph*6.28318;float hell=smoothstep(-.06,.14,dot(vec3(m,mz),vec3(-sin(w),0.,-cos(w))));
   vec3 mf=vec3(1.,.96,.86)*(.72+.38*fbm(m*2.6+3.));c=mix(c,mix(c+.012,mf,hell),smoothstep(r,r*.93,md));}
 }
 for(int i=0;i<3;i++){float k=float(i),hm=(.155-.045*k)*(.45+1.05*fbm(a*(1.7+k*1.5)+k*9.1))+ .022*fbm(a*(9.+k*6.)+k);float m=smoothstep(hm+.0035,hm-.0035,y);vec3 bf=mix(z2*.62+z1*.18,z0*.55,(k+.6)/2.8);bf=mix(bf,z2*.8,exp(-y*(24.+k*8.))*.55);c=mix(c,bf,m);}
 return c;}
void main(){vec2 n=(gl_FragCoord.xy*2.-R)/R.y;vec3 rd=normalize(cv*fo+cr*n.x+cu*n.y),c=vec3(0);float al=1.;
 vec3 licht=vec3(0);
 for(int i=0;i<${MAX};i++){vec4 l=L[i];if(l.w<=.002)continue;vec3 d=l.xyz-ro;float t=max(dot(d,rd),0.);vec3 e=d-rd*t;float q=dot(e,e);licht+=C[i]*l.w*(.055/(q+.10)*exp(-q*.9)+.05*exp(-q*.35));}
 if(ar>.5){c=licht;al=clamp(.38+max(licht.r,max(licht.g,licht.b))*.5,0.,1.);}
 else if(rd.y>-.004){c=himmel(rd,1.)+licht;}
 else{float t=ro.y/-rd.y;vec3 p=ro+rd*t;float fern=exp(-t*.045);vec2 w=p.xz;
  float e=.06+t*.004;vec2 q1=w*.9+vec2(T*.10,T*.07),q2=w*2.7-vec2(T*.13,-T*.11);
  vec2 g=vec2(no(q1+vec2(e,0))-no(q1-vec2(e,0)),no(q1+vec2(0,e))-no(q1-vec2(0,e)))*.20+vec2(no(q2+vec2(e,0))-no(q2-vec2(e,0)),no(q2+vec2(0,e))-no(q2-vec2(0,e)))*.12;
  for(int i=0;i<4;i++){vec4 r=G[i];if(r.w<=0.)continue;vec2 v=w-r.xy;float l=length(v)+.001;float x=l-r.z*1.15;g+=v/l*sin(x*13.)*exp(-x*x*5.)*r.w*exp(-r.z*.7)*.20;}
  vec3 nn=normalize(vec3(-g.x*fern*1.6,1.,-g.y*fern*1.6)),rr=reflect(rd,nn);rr.y=abs(rr.y)+.002;rr=normalize(rr);
  float fr=.10+.90*pow(1.-max(dot(-rd,nn),0.),4.);
  c=himmel(rr,0.)*fr*.92+z0*.35;
  float mg=max(dot(rr,mo),0.);c+=vec3(1.,.95,.82)*(pow(mg,520.)*1.6+pow(mg,60.)*.10)*(1.-abs(ph*2.-1.))*fr*1.5;
  for(int i=0;i<${MAX};i++){vec4 l=L[i];if(l.w<=.002)continue;vec3 d=l.xyz-p;float tt=max(dot(d,rr),0.);vec3 x=d-rr*tt;float q=dot(x,x);c+=C[i]*l.w*(.075/(q+.05)*exp(-q*1.3)*(.3+fr*.9)+.10*exp(-dot(d,d)*.45));}
  c+=licht*.35;c=mix(c,z2*.75+z1*.1,smoothstep(26.,160.,t)*.75);}
 c*=1.-.28*smoothstep(.5,1.35,length(n*vec2(.9,.72)));c=1.-exp(-c*1.55);c*=1.-dk;
 c+=(h1(gl_FragCoord.xy+fract(T))-.5)/150.;gl_FragColor=vec4(ar>.5?c:max(c,0.),ar>.5?max(al,dk):1.);}`;
  const VP = `uniform vec3 ro,cr,cu,cv;uniform float fo,as;vec4 pr(vec3 w){vec3 d=w-ro;float z=dot(d,cv);return vec4(dot(d,cr)*fo/as,dot(d,cu)*fo,0.,z);}`;
  const VL = `attribute vec2 a;uniform vec3 P;uniform float sp,gr,ne;varying vec2 u;` + VP + `void main(){u=a;vec3 f=normalize(vec3(P.x-ro.x,0.,P.z-ro.z)),s=vec3(-f.z,0.,f.x);vec2 q=vec2(a.x,a.y*1.5)*gr*.5;q=mat2(cos(ne),sin(ne),-sin(ne),cos(ne))*q;vec3 w=P+s*q.x+vec3(0,q.y,0);if(sp>.5)w.y=-w.y;gl_Position=pr(w);}`;
  const FL = `precision highp float;varying vec2 u;uniform sampler2D X;uniform vec3 co;uniform float I,T,sp,dk,ap,ar;
void main(){vec2 v=u;if(sp>.5){v.x+=sin(u.y*17.+T*1.7)*.045+sin(u.y*31.-T*2.3)*.02;}vec4 t=texture2D(X,v*.5+.5);float fl=.93+.07*sin(T*7.3)*sin(T*4.1+1.);float d=length((v-vec2(0.,-.34))*vec2(1.,1.15));
 vec3 e=t.rgb*(vec3(.13,.155,.25)*(ar>.5?2.2:1.)+co*I*fl*(.42+1.55*exp(-d*d*2.6)));e+=vec3(1.,.85,.55)*t.a*I*fl*exp(-d*d*16.)*.55*t.r;
 e=1.-exp(-e*1.5);float al=t.a*ap*(sp>.5?.42*smoothstep(1.,-.7,v.y):1.);gl_FragColor=vec4(e*al*(1.-dk),al);}`;
  const VQ = `attribute vec4 a;attribute vec4 c;uniform float sp,ph2;varying vec4 k;` + VP + `void main(){vec3 w=a.xyz;if(sp>.5)w.y=-w.y;gl_Position=pr(w);gl_PointSize=clamp(a.w*ph2*fo/max(gl_Position.w,.2),1.,90.);k=c;if(sp>.5)k*=.38;}`;
  const FQ = `precision mediump float;varying vec4 k;uniform float dk;void main(){vec2 p=gl_PointCoord*2.-1.;float d=dot(p,p);float a=exp(-d*3.2)*.55+exp(-d*22.);a*=smoothstep(1.,.6,d);gl_FragColor=vec4(k.rgb*a*k.a*(1.-dk),0.);}`;
  const prog = (v, f, namen, att) => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v.startsWith("precision") ? v : "precision highp float;" + v], [gl.FRAGMENT_SHADER, f]]) { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(x)); gl.attachShader(p, x); } att.forEach((n, i) => gl.bindAttribLocation(p, i, n)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) console.error(gl.getProgramInfoLog(p)); return { p, u: Object.fromEntries(namen.map(n => [n, gl.getUniformLocation(p, n)])) }; };
  let W, La, Pu, quad, pb, cb; const K = ["ro", "cr", "cu", "cv", "fo", "as", "T", "dk"];
  function start() {
    W = prog("attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}", FW, [...K, "R", "mo", "z0", "z1", "z2", "ph", "st", "ar", "L", "C", "G"], ["a"]); La = prog(VL, FL, [...K, "P", "sp", "gr", "ne", "X", "co", "I", "ap", "ar"], ["a"]); Pu = prog(VQ, FQ, [...K, "sp", "ph2"], ["a", "c"]);
    quad = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW); pb = gl.createBuffer(); cb = gl.createBuffer(); gl.enableVertexAttribArray(0); gl.enable(gl.BLEND); o.laternen.forEach(l => { l.tex = null; });
  }
  start(); cv.addEventListener("webglcontextlost", e => e.preventDefault()); cv.addEventListener("webglcontextrestored", start);
  const cam = p => { gl.useProgram(p.p); gl.uniform3fv(p.u.ro, o.auge); gl.uniform3fv(p.u.cr, o.r); gl.uniform3fv(p.u.cu, o.u); gl.uniform3fv(p.u.cv, o.v); gl.uniform1f(p.u.fo, o.f); gl.uniform1f(p.u.as, innerWidth / innerHeight); gl.uniform1f(p.u.T, zeit); gl.uniform1f(p.u.dk, o.dunkel); };
  function textur(l) { l.tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, l.tex); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, l.bild); for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v); }
  o.vergiss = l => { if (l.tex) gl.deleteTexture(l.tex); l.tex = null; };
  const wunsch = +(new URLSearchParams(location.search).get("q") || 0); let guete = wunsch || Math.min(1.5, devicePixelRatio || 1), lahm = 0, zeit = 0;
  o.male = (t, dt) => {
    zeit = t % 4000; if (!wunsch) { lahm = dt > .027 && dt < .5 ? lahm + 1 : Math.max(0, lahm - .4); if (lahm > 24 && guete > .45) { guete *= .82; lahm = 0; } }
    const b = Math.round(innerWidth * guete), h = Math.round(innerHeight * guete); if (cv.width !== b || cv.height !== h) { cv.width = b; cv.height = h; } gl.viewport(0, 0, b, h); o.basis();
    const l = o.laternen.slice(0, MAX), A = new Float32Array(MAX * 4), C = new Float32Array(MAX * 3), G = new Float32Array(16); l.forEach((q, i) => { A.set([q.p[0], q.p[1] - .12, q.p[2], q.licht * q.sicht], i * 4); C.set(q.farbe, i * 3); }); o.ringe.slice(-4).forEach((r, i) => G.set([r.x, r.z, r.t, r.k], i * 4));
    gl.blendFunc(gl.ONE, gl.ZERO); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); gl.disableVertexAttribArray(1); cam(W);
    gl.uniform2f(W.u.R, b, h); gl.uniform3fv(W.u.mo, o.mond); gl.uniform1f(W.u.ph, o.phase); gl.uniform1f(W.u.st, o.sterne); gl.uniform1f(W.u.ar, o.zimmer); ["z0", "z1", "z2"].forEach((n, i) => gl.uniform3fv(W.u[n], o.himmel[i])); gl.uniform4fv(W.u.L, A); gl.uniform3fv(W.u.C, C); gl.uniform4fv(W.u.G, G); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    if (o.punkte) { cam(Pu); gl.blendFunc(gl.ONE, gl.ONE); gl.uniform1f(Pu.u.ph2, h / 2); gl.enableVertexAttribArray(1); gl.bindBuffer(gl.ARRAY_BUFFER, pb); gl.bufferData(gl.ARRAY_BUFFER, o.pos.subarray(0, o.punkte * 4), gl.DYNAMIC_DRAW); gl.vertexAttribPointer(0, 4, gl.FLOAT, false, 0, 0); gl.bindBuffer(gl.ARRAY_BUFFER, cb); gl.bufferData(gl.ARRAY_BUFFER, o.far.subarray(0, o.punkte * 4), gl.DYNAMIC_DRAW); gl.vertexAttribPointer(1, 4, gl.FLOAT, false, 0, 0); for (const s of o.zimmer ? [0] : [1, 0]) { gl.uniform1f(Pu.u.sp, s); gl.drawArrays(gl.POINTS, 0, o.punkte); } }
    gl.disableVertexAttribArray(1); gl.bindBuffer(gl.ARRAY_BUFFER, quad); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0); cam(La); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.uniform1i(La.u.X, 0); gl.uniform1f(La.u.ar, o.zimmer);
    const dist = q => Math.hypot(q.p[0] - o.auge[0], q.p[1] - o.auge[1], q.p[2] - o.auge[2]);
    for (const q of [...o.laternen].sort((x, y) => dist(y) - dist(x))) { if (!q.tex) textur(q); gl.bindTexture(gl.TEXTURE_2D, q.tex); gl.uniform3fv(La.u.P, q.p); gl.uniform1f(La.u.gr, q.gr); gl.uniform1f(La.u.ne, q.neig); gl.uniform3fv(La.u.co, q.farbe); gl.uniform1f(La.u.I, q.licht); gl.uniform1f(La.u.ap, q.sicht); for (const s of o.zimmer ? [0] : [1, 0]) { gl.uniform1f(La.u.sp, s); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); } }
  };
  return o;
})();

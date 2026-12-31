/* Flüssigkeit: alle Tropfen als weiche Distanzfelder in einem Fragment-Shader, samt Licht, Stoßwellen und Hintergrund. */
"use strict";
window.Tropfen = (() => {
  const MAX = 44, cv = document.getElementById("saft"), gl = cv.getContext("webgl", { antialias: false, alpha: false });
  const o = { MAX, gl: !!gl, liste: [], faeden: [], wellen: [], takt: 0, rausch: 0, gefahr: 0, linie: 0, feld: [0, 1],
    farben: [[.05, .03, .12], [.20, .05, .32], [.03, .16, .30]], male() {} };
  if (!gl) return o;
  const FS = `precision highp float;
uniform vec2 R,X;uniform float P,T,N,SN,E,F,A,Y;uniform vec4 D[${MAX}];uniform vec3 K[${MAX}];uniform vec4 S[4];uniform vec4 W[5];uniform vec3 c1,c2,c3;
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
vec3 grund(vec2 p){vec2 u=p/R.y;float t=T*.05;vec2 q=vec2(no(u*2.3+t),no(u*2.3+4.7-t));float a=no(u*1.7+q*1.9+vec2(0.,t*2.)),b=no(u*3.1-q*1.6+8.);
 vec3 c=mix(c1,c2,smoothstep(.25,.85,a));c=mix(c,c3,smoothstep(.45,.95,b)*.8);
 float s=pow(1.-abs(2.*fract(a*3.+b*.8+t)-1.),9.);c+=(c2+c3)*s*(.10+.16*E+.45*F);
 return c*(.65+.55*u.y);}
void main(){
 vec2 p=gl_FragCoord.xy/P;p.y=R.y-p.y;float ring=0.;
 for(int i=0;i<5;i++){vec4 w=W[i];if(w.w<=0.)continue;vec2 v=p-w.xy;float l=length(v)+.01,k=(l-w.z*620.)/(26.+w.z*60.);float r=exp(-k*k)*w.w*max(0.,1.-w.z*1.25);p-=v/l*r*20.;ring+=r;}
 float s=1e-20,rr=0.,hl=0.;vec2 g=vec2(0);vec3 col=vec3(0);
 for(int i=0;i<${MAX};i++){if(float(i)>=N)break;vec4 d=D[i];vec2 v=p-d.xy;float l=length(v)+.01,w=exp(-min(l-d.z,90.)*.24);if(l-d.z>90.)w*=.02;s+=w;g+=w*v/l;col+=w*K[i];rr+=w*d.z;hl+=w*d.w;}
 for(int i=0;i<4;i++){if(float(i)>=SN)break;vec2 a=S[i].xy,b=S[i].zw-a,v=p-a;v-=b*clamp(dot(v,b)/max(dot(b,b),.01),0.,1.);float l=length(v)+.01,w=exp(-min(l-6.,90.)*.24);s+=w;g+=w*v/l;col+=w*vec3(1.,.93,.72);rr+=w*9.;hl+=w;}
 float d=-log(s)/.24;g/=s;col/=s;rr=max(rr/s,1.);hl/=s;
 vec3 b=grund(p);
 float nah=exp(-max(d,0.)/15.),fern=exp(-max(d,0.)/52.);
 vec3 c=b+col*(nah*.34+fern*.10)*(1.+E*.8+F*.9);
 c+=vec3(.75,.85,1.)*ring*.32;
 float li=Y>0.?exp(-abs(p.y-Y)*.9)*step(X.x,p.x)*step(p.x,X.y)*(.28+A*.8)*(.6+.4*sin(p.x*.16-T*3.)):0.;c=mix(c,vec3(1.,.35,.42),clamp(li,0.,1.));
 c+=vec3(.9,.08,.2)*A*A*smoothstep(.35,1.05,length((p/R-.5)*1.5))*(.5+.5*sin(T*9.))*.6;
 float in_=smoothstep(.8,-.8,d);
 if(in_>0.){
  float t=clamp(-d/rr,0.,1.),e=1.-t,nz=sqrt(max(0.,1.-e*e));vec3 n=normalize(vec3(g*e,nz+.02)),L=normalize(vec3(-.42,-.72,.62));
  float di=max(dot(n,L),0.),tr=pow(max(dot(n.xy,normalize(vec2(.42,.72))),0.),1.6),fr=pow(1.-nz,2.4);
  float sp=pow(max(dot(reflect(-L,n),vec3(0,0,1)),0.),46.),fen=smoothstep(.10,.0,length((n.xy-vec2(-.42,-.60))*vec2(.8,1.7))-.16);
  vec3 k=col*(.62+.46*di)+col*col*tr*.62+vec3(1.)*(sp*.55+fen*.42)+mix(col,vec3(1.),.55)*fr*.42;
  k=mix(k,grund(p-g*e*46.)*1.8+k*.6,.16+.14*fr);
  k+=col*(E*.10+F*.16)+vec3(1.,.95,.8)*hl*(.12+fr*.9);
  k*=1.-.32*smoothstep(.75,1.,e)*(1.-tr);
  c=mix(c,k,in_);}
 c+=(h2(gl_FragCoord.xy+fract(T))-.5)/120.;
 gl_FragColor=vec4(c,1.);}`;
  const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(x)); return x; };
  let U;
  function start() {
    const p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}")); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(p); gl.useProgram(p);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const a = gl.getAttribLocation(p, "a"); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
    U = Object.fromEntries(["R", "X", "P", "T", "N", "SN", "E", "F", "A", "Y", "D", "K", "S", "W", "c1", "c2", "c3"].map(n => [n, gl.getUniformLocation(p, n)]));
  }
  start(); cv.addEventListener("webglcontextlost", e => e.preventDefault()); cv.addEventListener("webglcontextrestored", start);
  const D = new Float32Array(MAX * 4), K = new Float32Array(MAX * 3), S = new Float32Array(16), W = new Float32Array(20), wunsch = +(new URLSearchParams(location.search).get("q") || 0);
  let guete = wunsch || Math.min(1.6, devicePixelRatio || 1), lahm = 0;
  o.male = (t, dt) => {
    if (!wunsch) { lahm = dt > .026 && dt < .5 ? lahm + 1 : Math.max(0, lahm - .4); if (lahm > 24 && guete > .5) { guete *= .82; lahm = 0; } }
    const b = Math.round(innerWidth * guete), h = Math.round(innerHeight * guete); if (cv.width !== b || cv.height !== h) { cv.width = b; cv.height = h; } gl.viewport(0, 0, b, h);
    const l = o.liste, n = Math.min(MAX, l.length); for (let i = 0; i < n; i++) { D.set([l[i].x, l[i].y, l[i].r, l[i].glut || 0], i * 4); K.set(l[i].farbe, i * 3); }
    const f = o.faeden.slice(0, 4); f.forEach((q, i) => S.set(q, i * 4)); W.fill(0); o.wellen.slice(-5).forEach((w, i) => W.set([w.x, w.y, w.t, w.k], i * 4));
    gl.uniform2f(U.R, innerWidth, innerHeight); gl.uniform2f(U.X, o.feld[0], o.feld[1]); gl.uniform1f(U.P, guete); gl.uniform1f(U.T, t % 5000); gl.uniform1f(U.N, n); gl.uniform1f(U.SN, f.length); gl.uniform1f(U.E, o.takt); gl.uniform1f(U.F, o.rausch); gl.uniform1f(U.A, o.gefahr); gl.uniform1f(U.Y, o.linie);
    gl.uniform4fv(U.D, D); gl.uniform3fv(U.K, K); gl.uniform4fv(U.S, S); gl.uniform4fv(U.W, W); gl.uniform3fv(U.c1, o.farben[0]); gl.uniform3fv(U.c2, o.farben[1]); gl.uniform3fv(U.c3, o.farben[2]);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
  return o;
})();

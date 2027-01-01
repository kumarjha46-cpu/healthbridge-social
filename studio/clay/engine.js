// Clay studio: 3D stop-motion look (three.js in a headless browser). Basic shapes, materials, camera, overlay text, captions, end card.
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {TTFLoader} from 'three/addons/loaders/TTFLoader.js';
import {Font} from 'three/addons/loaders/FontLoader.js';
import {TextGeometry} from 'three/addons/geometries/TextGeometry.js';
export {THREE};
export const W = 1080, H = 1920, PI = Math.PI, V = (x, y, z) => new THREE.Vector3(x, y, z);
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a+(b-a)*t;
export const eo = x => { x = clamp(x); return 1-(1-x)**3; }, eio = x => { x = clamp(x); return x*x*(3-2*x); }, ei = x => { x = clamp(x); return x*x; };
export const back = (x, k = 1.9) => { x = clamp(x); return 1+(k+1)*(x-1)**3+k*(x-1)**2; };
export const elastic = x => x <= 0 ? 0 : x >= 1 ? 1 : 1-Math.cos(x*13)*Math.exp(-x*5);
export const sin = Math.sin, cos = Math.cos, abs = Math.abs;
export const hash = n => { const s = Math.sin(n*127.1+311.7)*43758.5453; return s-Math.floor(s); };
export const mix = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));

// ---------------------------------------------------------------- renderer, light, scene
export const gl = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: true, alpha: false});
gl.setSize(W, H, false); gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFSoftShadowMap; gl.toneMapping = THREE.NeutralToneMapping; gl.toneMappingExposure = 1.0;
export const world = new THREE.Scene(), cam = new THREE.PerspectiveCamera(32, W/H, .05, 120);
const pm = new THREE.PMREMGenerator(gl); world.environment = pm.fromScene(new RoomEnvironment(), .04).texture; world.environmentIntensity = .42;
export const sun = new THREE.DirectionalLight('#fff0d8', 2.5); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03; sun.shadow.radius = 5;
export const hemi = new THREE.HemisphereLight('#dff0ff', '#c98f5c', .75), rim = new THREE.DirectionalLight('#9fd0ff', .9); world.add(sun, sun.target, hemi, rim, rim.target);
// shot camera: position, target, field of view; the sun follows the target. size = half width of the lit area
export function shot(px, py, pz, tx, ty, tz, fov = 32, size = 6, roll = 0, sunDir = [4.5, 8, 6]) {
  cam.position.set(px, py, pz); cam.up.set(sin(roll), cos(roll), 0); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(tx, ty, tz);
  sun.position.set(tx+sunDir[0], ty+sunDir[1], tz+sunDir[2]); sun.target.position.set(tx, ty, tz); rim.position.set(tx-5, ty+4, tz-6); rim.target.position.set(tx, ty, tz);
  const s = sun.shadow.camera; s.left = s.bottom = -size; s.right = s.top = size; s.near = .5; s.far = 30; s.updateProjectionMatrix();
}
export const shake = (t, t0, a, d = .45) => { const u = t-t0; return u >= 0 && u < d ? [a*(1-u/d)*sin(u*70), a*(1-u/d)*cos(u*57)] : [0, 0]; };
export function sky(top, bottom, mid) { const c = document.createElement('canvas'); c.width = 4; c.height = 512; const g = c.getContext('2d'), q = g.createLinearGradient(0, 0, 0, 512); q.addColorStop(0, top); mid && q.addColorStop(.55, mid); q.addColorStop(1, bottom); g.fillStyle = q; g.fillRect(0, 0, 4, 512); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }

// ---------------------------------------------------------------- clay: soft, slightly lumpy, with finger marks
const bump = (() => { const n = 512, c = document.createElement('canvas'); c.width = c.height = n; const g = c.getContext('2d'); g.fillStyle = '#808080'; g.fillRect(0, 0, n, n); let k = 1; const r = () => hash(k++);
  const wrap = f => { for (const dx of [-n, 0, n]) for (const dy of [-n, 0, n]) { g.save(); g.translate(dx, dy); f(); g.restore(); } };
  for (let i = 0; i < 70; i++) { const x = r()*n, y = r()*n, q = 25+r()*70, a = r() > .5 ? 255 : 0; wrap(() => { const z = g.createRadialGradient(x, y, 0, x, y, q); z.addColorStop(0, `rgba(${a},${a},${a},.16)`); z.addColorStop(1, `rgba(${a},${a},${a},0)`); g.fillStyle = z; g.fillRect(x-q, y-q, 2*q, 2*q); }); }
  for (let i = 0; i < 16; i++) { const x = r()*n, y = r()*n, a0 = r()*6.28; wrap(() => { for (let j = 0; j < 7; j++) { g.beginPath(); g.ellipse(x, y, 5+j*5, 4+j*4, a0, .3, 2.6); g.strokeStyle = 'rgba(30,30,30,.16)'; g.lineWidth = 2; g.stroke(); } }); }
  for (let i = 0; i < 2600; i++) { const a = r() > .5 ? 255 : 0; g.fillStyle = `rgba(${a},${a},${a},.07)`; g.fillRect(r()*n, r()*n, 2+r()*3, 2+r()*3); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1.5, 1); return t; })();
const MATS = {};
export function clay(hex, o = {}) { const k = hex+JSON.stringify(o); return MATS[k] ??= new THREE.MeshStandardMaterial({color: hex, roughness: o.r ?? .68, metalness: o.m ?? 0, bumpMap: o.smooth ? null : bump, bumpScale: o.b ?? 4, emissive: o.e ?? '#000', emissiveIntensity: o.ei ?? 1, side: o.two ? THREE.DoubleSide : THREE.FrontSide, transparent: !!o.a, opacity: o.a ?? 1}); }
export const shiny = hex => clay(hex, {r: .16, smooth: 1}), lightUp = (hex, i = 1.2) => clay(hex, {e: hex, ei: i, smooth: 1});
export const boil = f => bump.offset.set(hash(f)*.02, hash(f+9)*.02);   // the surface lives a little, as if touched between two photos

export function add(p, geo, mat, x = 0, y = 0, z = 0, sx = 1, sy = sx, sz = sx, rx = 0, ry = 0, rz = 0) { const m = new THREE.Mesh(geo, typeof mat === 'string' ? clay(mat) : mat); m.position.set(x, y, z); m.scale.set(sx, sy, sz); m.rotation.set(rx, ry, rz); m.castShadow = m.receiveShadow = true; p.add(m); return m; }
const G = {}, geo = (k, f) => G[k] ??= f();
export const SPH = () => geo('s', () => new THREE.SphereGeometry(1, 36, 26));
export const ball = (p, mat, r, x, y, z, sx = 1, sy = 1, sz = 1, rx = 0, ry = 0, rz = 0) => add(p, SPH(), mat, x, y, z, r*sx, r*sy, r*sz, rx, ry, rz);
export const shell = (p, mat, r, ps, pl, ts, tl, x, y, z, sx = 1, sy = 1, sz = 1) => add(p, new THREE.SphereGeometry(r, 40, 24, ps, pl, ts, tl), typeof mat === 'string' ? clay(mat, {two: 1}) : mat, x, y, z, sx, sy, sz);
export const cap = (p, mat, r, len, x, y, z, rx = 0, ry = 0, rz = 0) => add(p, geo(`c${r},${len}`, () => new THREE.CapsuleGeometry(r, len, 8, 18)), mat, x, y, z, 1, 1, 1, rx, ry, rz);
export const cyl = (p, mat, r0, r1, h, x, y, z, rx = 0, ry = 0, rz = 0) => add(p, geo(`y${r0},${r1},${h}`, () => new THREE.CylinderGeometry(r0, r1, h, 32)), mat, x, y, z, 1, 1, 1, rx, ry, rz);
export const cone = (p, mat, r, h, x, y, z, rx = 0, ry = 0, rz = 0) => cyl(p, mat, r*.08, r, h, x, y, z, rx, ry, rz);
export const block = (p, mat, w, h, d, x, y, z, rx = 0, ry = 0, rz = 0, r = .06) => add(p, geo(`b${w},${h},${d},${r}`, () => new RoundedBoxGeometry(w, h, d, 4, Math.min(r, w/2.01, h/2.01, d/2.01))), mat, x, y, z, 1, 1, 1, rx, ry, rz);
export const ring = (p, mat, R, r, x, y, z, rx = 0, ry = 0, rz = 0, arc = 2*PI) => add(p, geo(`t${R},${r},${arc}`, () => new THREE.TorusGeometry(R, r, 14, 40, arc)), mat, x, y, z, 1, 1, 1, rx, ry, rz);
export const grp = (p, x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); p.add(g); return g; };
export function lathe(p, mat, pts, x = 0, y = 0, z = 0) { const c = new THREE.SplineCurve(pts.map(q => new THREE.Vector2(...q))); return add(p, new THREE.LatheGeometry(c.getPoints(30), 40), mat, x, y, z); }

// bendy limb that is re-shaped on every frame. prof(u) = radius along it
export class Hose {
  constructor(p, mat, prof, seg = 18, rad = 14) { this.prof = typeof prof === 'number' ? () => prof : prof; this.s = seg; this.r = rad; const g = this.g = new THREE.BufferGeometry(), n = (seg+1)*(rad+1); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n*3), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(n*3), 3)); const uv = new Float32Array(n*2), ix = [];
    for (let i = 0; i <= seg; i++) for (let j = 0; j <= rad; j++) { uv[(i*(rad+1)+j)*2] = j/rad; uv[(i*(rad+1)+j)*2+1] = i/seg; if (i < seg && j < rad) { const a = i*(rad+1)+j, b = a+rad+1; ix.push(a, a+1, b, a+1, b+1, b); } }
    g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(ix); this.m = add(p, g, mat); this.m.frustumCulled = false; this.c0 = ball(p, mat, 1, 0, 0, 0); this.c1 = ball(p, mat, 1, 0, 0, 0); }
  set(...pts) { const q = pts.map(a => V(...a)), cv = q.length === 2 ? new THREE.LineCurve3(...q) : q.length === 3 ? new THREE.QuadraticBezierCurve3(...q) : q.length === 4 ? new THREE.CubicBezierCurve3(...q) : new THREE.CatmullRomCurve3(q), P = this.g.attributes.position, N = this.g.attributes.normal, a = V(), T = V(), nn = V(.13, .21, .97), b = V(), o = V(); let prev = null;
    for (let i = 0; i <= this.s; i++) { const u = i/this.s; cv.getPoint(u, a); cv.getTangent(u, T); if (!prev) { if (abs(T.dot(nn)) > .9) nn.set(1, .1, 0); } nn.addScaledVector(T, -nn.dot(T)).normalize(); prev = 1; b.crossVectors(T, nn); const r = this.prof(u);
      for (let j = 0; j <= this.r; j++) { const z = j/this.r*2*PI, k = i*(this.r+1)+j; o.copy(nn).multiplyScalar(cos(z)).addScaledVector(b, sin(z)); N.setXYZ(k, o.x, o.y, o.z); P.setXYZ(k, a.x+o.x*r, a.y+o.y*r, a.z+o.z*r); } }
    P.needsUpdate = N.needsUpdate = true; const e0 = cv.getPoint(0), e1 = cv.getPoint(1); this.c0.position.copy(e0); this.c0.scale.setScalar(this.prof(0)); this.c1.position.copy(e1); this.c1.scale.setScalar(this.prof(1)); this.tip = e1; this.dir = cv.getTangent(1); return this; }
  show(v) { this.m.visible = this.c0.visible = this.c1.visible = v; }
}
// eye with a pupil that looks around and a lid. lid: 0 open, .5 sleepy or sly, 1 shut
export class Eye {
  constructor(p, r, x, y, z, skin, iris = null, pr = .5) { this.r = r; const g = this.g = grp(p, x, y, z); this.w = ball(g, shiny('#ffffff'), r, 0, 0, 0); this.pg = grp(g); iris && ball(this.pg, shiny(iris), r, 0, 0, r*.5, pr*1.35, pr*1.35, .56); ball(this.pg, shiny('#14100f'), r, 0, 0, r*(iris ? .56 : .52), pr, pr, .56); ball(this.pg, lightUp('#ffffff', .8), r*.17, r*.2, r*.24, r*1.02); this.lid = add(g, new THREE.SphereGeometry(r*1.09, 28, 14, 0, 2*PI, 0, PI/2), typeof skin === 'string' ? clay(skin, {two: 1}) : skin); this.low = add(g, new THREE.SphereGeometry(r*1.075, 28, 14, 0, 2*PI, PI/2, PI/2), typeof skin === 'string' ? clay(skin, {two: 1}) : skin); }
  set(look, lid, wide = 0, low = 0) { this.pg.rotation.set(-look[1]*.55, look[0]*.6, 0); this.pg.scale.set(1-.2*wide, 1-.2*wide, 1+.05*wide); this.lid.rotation.x = lerp(-.95, 1.18, lid); this.low.rotation.x = lid > .9 ? .25 : lerp(1.0, .62, low); this.w.scale.setScalar(this.r*(1+.06*wide)); }
}
export const blink = (t, seed) => { const b = (t*.9+seed*1.37)%3.3; return b < .14 ? 1 : 0; };

// ---------------------------------------------------------------- text: fonts, 3D digits, signs
export const LG = new URLSearchParams(location.search).get('lang') || 'en', AR = LG === 'ar';
const FF = {en: 'Baloo', fr: 'Baloo', ru: 'Rounded', bn: 'BalooBn', ar: 'BalooAr'}[LG], FAM = `${FF}, Baloo, Rounded, sans-serif`;
export const dig = n => String(n).replace(/\d/g, d => ({ar: '٠١٢٣٤٥٦٧٨٩', bn: '০১২৩৪৫৬৭৮৯'}[LG] || '0123456789')[d]);
export let FONT3, FONTL; const mc = document.createElement('canvas').getContext('2d');
export async function loadFonts(base) {
  for (const [f, file, r] of [['Baloo', 'baloo-2-latin', 'U+0000-00FF,U+0152-0153,U+2000-206F,U+20AC'], ['Baloo', 'baloo-2-latin-ext', 'U+0100-0151,U+0154-024F'], ['BalooBn', 'baloo-da-2-bengali', 'U+0951-0952,U+0964-0965,U+0980-09FE,U+200C-200D,U+25CC'], ['BalooBn', 'baloo-da-2-latin', 'U+0000-00FF,U+2000-200B,U+2010-206F'], ['BalooAr', 'baloo-bhaijaan-2-arabic', 'U+0600-06FF,U+0750-077F,U+200C-200E,U+2010-2011,U+FB50-FDFF,U+FE70-FEFC'], ['BalooAr', 'baloo-bhaijaan-2-latin', 'U+0000-00FF,U+2012-206F'], ['Rounded', 'm-plus-rounded-1c-cyrillic', 'U+0400-045F,U+0490-0491,U+2116'], ['Rounded', 'm-plus-rounded-1c-latin', 'U+0000-00FF,U+2000-206F']]) { const q = new FontFace(f, `url(${base}clay/fonts/${file}-800-normal.woff2)`, {unicodeRange: r, weight: '800'}); document.fonts.add(await q.load()); }
  const f3 = {ar: 'clay/fonts/digits-ar.ttf', bn: 'clay/fonts/digits-bn.ttf'}[LG] || 'clay/fonts/digits.ttf'; FONT3 = new Font(new TTFLoader().parse(await (await fetch(base+f3)).arrayBuffer())); FONTL = new Font(new TTFLoader().parse(await (await fetch(base+'clay/fonts/digits.ttf')).arrayBuffer()));
}
export function glyph(p, s, mat, size = 1, depth = .28) { const g = new TextGeometry(s, {font: s === '%' ? FONTL : FONT3, size, depth, curveSegments: 10, bevelEnabled: true, bevelThickness: .07*size, bevelSize: .045*size, bevelSegments: 4}); g.computeBoundingBox(); const b = g.boundingBox; g.translate(-(b.min.x+b.max.x)/2, 0, -depth/2); const m = add(p, g, mat); m.userData.w = b.max.x-b.min.x; return m; }
export const fnt = px => `800 ${px}px ${FAM}`;
export function fit(g, s, px, maxw) { g.font = fnt(px); while (g.measureText(s).width > maxw && px > 12) { px -= 2; g.font = fnt(px); } return px; }
// flat sign texture drawn with f(g, w, h)
export function tex(w, h, f) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.textAlign = 'center'; g.textBaseline = 'middle'; g.direction = AR ? 'rtl' : 'ltr'; g.lineJoin = 'round'; f(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t; }
export function decal(p, t, w, h, x, y, z, rx = 0, ry = 0, rz = 0) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({map: t, transparent: true, roughness: .8, polygonOffset: true, polygonOffsetFactor: -2})); m.position.set(x, y, z); m.rotation.set(rx, ry, rz); m.receiveShadow = true; p.add(m); return m; }
export const words = (s, k = '#14233a', px = 150, two = false) => (g, w, h) => { g.fillStyle = k; const ws = s.split(' '); if (two && ws.length > 1) { let best = [1e9]; for (let i = 1; i < ws.length; i++) { const a = ws.slice(0, i).join(' '), b = ws.slice(i).join(' '); g.font = fnt(100); const m = Math.max(g.measureText(a).width, g.measureText(b).width); if (m < best[0]) best = [m, a, b]; } const q = Math.min(fit(g, best[1], Math.min(px, h*.42), w*.9), fit(g, best[2], Math.min(px, h*.42), w*.9)); g.font = fnt(q); g.fillText(best[1], w/2, h*.5-q*.5); g.fillText(best[2], w/2, h*.5+q*.56); } else { fit(g, s, Math.min(px, h*.75), w*.9); g.fillText(s, w/2, h*.53); } };

// ---------------------------------------------------------------- 2D overlay on top of the 3D picture
export const out = document.createElement('canvas'); out.width = W; out.height = H; export const o2 = out.getContext('2d', {willReadFrequently: false}); o2.textAlign = 'center'; o2.textBaseline = 'middle'; o2.lineJoin = 'round';
const tmp = document.createElement('canvas'); tmp.width = W/4; tmp.height = H/4; const t2 = tmp.getContext('2d'); const vig = document.createElement('canvas'); vig.width = W/4; vig.height = H/4; { const g = vig.getContext('2d'), q = g.createRadialGradient(W/8, H/8, H*.11, W/8, H/8, H*.165); q.addColorStop(0, 'rgba(40,15,30,0)'); q.addColorStop(1, 'rgba(40,15,30,.34)'); g.fillStyle = q; g.fillRect(0, 0, W/4, H/4); }
export function grade(top = .2, bottom = .16) {   // miniature look: soft top and bottom edge, dark corners
  o2.setTransform(1, 0, 0, 1, 0, 0); o2.globalAlpha = 1; o2.drawImage(gl.domElement, 0, 0, W, H);
  if (top+bottom > 0) { t2.globalCompositeOperation = 'source-over'; t2.clearRect(0, 0, W/4, H/4); t2.filter = 'blur(3px)'; t2.drawImage(gl.domElement, 0, 0, W/4, H/4); t2.filter = 'none'; t2.globalCompositeOperation = 'destination-in'; const q = t2.createLinearGradient(0, 0, 0, H/4); q.addColorStop(0, 'rgba(0,0,0,1)'); q.addColorStop(top, 'rgba(0,0,0,0)'); q.addColorStop(1-bottom, 'rgba(0,0,0,0)'); q.addColorStop(1, 'rgba(0,0,0,1)'); t2.fillStyle = q; t2.fillRect(0, 0, W/4, H/4); o2.drawImage(tmp, 0, 0, W, H); }
  o2.drawImage(vig, 0, 0, W, H);
}
export const at2 = (x, y, rot, sc, f) => { if (sc <= .01) return; o2.save(); o2.translate(x, y); o2.rotate(rot); o2.scale(sc, sc); f(o2); o2.restore(); };
export function txt(s, x, y, px, k, {maxw = 980, stroke = 0, sk = '#14233a', align = 'center'} = {}) { const g = o2; g.direction = AR ? 'rtl' : 'ltr'; g.textAlign = align; px = fit(g, s, px, maxw); const b = y+px*.05; if (stroke) { g.strokeStyle = sk; g.lineWidth = stroke; g.strokeText(s, x, b); } g.fillStyle = k; g.fillText(s, x, b); g.textAlign = 'center'; return px; }
export const tw = (s, px) => { mc.font = fnt(px); return mc.measureText(s).width; };
// a strip of cut paper with slightly uneven edges
export function paper(w, h, k, seed = 1, sh = true) { const g = o2, e = i => (hash(seed*7.3+i)-.5)*7; g.save(); if (sh) { g.shadowColor = 'rgba(30,10,20,.38)'; g.shadowBlur = 22; g.shadowOffsetY = 10; } g.fillStyle = k; g.beginPath(); const n = 7; g.moveTo(-w/2, -h/2+e(0)); for (let i = 1; i <= n; i++) g.lineTo(-w/2+w*i/n, -h/2+e(i)); g.lineTo(w/2+e(20), h/2+e(21)); for (let i = n-1; i >= 0; i--) g.lineTo(-w/2+w*i/n, h/2+e(30+i)); g.closePath(); g.fill(); g.restore(); }
// captions: word by word on paper strips, in the colour of whoever speaks
export let TL; export function timeline(j) {
  TL = j; TL.caps = []; const lim = {ar: 20, bn: 20, ru: 19}[LG] || 18;
  j.lines.forEach((l, i) => { const ws = l.replace(/ ([!?:;»])/g, '\u00a0$1').split(' '), wt = ws.map(w => w.length+1.5+(/[.!?؟।]$/.test(w) ? 3 : /[,،]$/.test(w) ? 1.5 : 0)), tot = wt.reduce((a, b) => a+b); let t = j.T[i], cur = []; const st = ws.map((w, k) => { const s = t; t += wt[k]/tot*(j.E[i]-j.T[i]); return s; }), ch = [];
    ws.forEach((w, k) => { cur.push([w, st[k]]); const s = cur.map(q => q[0]).join(' '); if (cur.length === 4 || s.length > lim || /[.!?؟।,،]$/.test(w)) { ch.push(cur); cur = []; } }); cur.length && ch.push(cur); ch.forEach(c => TL.caps.push({i, ws: c, t0: c[0][1], t1: 0})); });
  TL.caps.forEach((c, k) => { const n = TL.caps[k+1], e = TL.E[c.i]; c.t1 = n && n.i === c.i ? n.t0 : Math.min(e+.3, n ? n.t0 : 1e9); });
  TL.sent = i => { const r = [TL.T[i]]; TL.caps.filter(c => c.i === i).forEach((c, k, a) => { if (k && /[.!?؟।]$/.test(a[k-1].ws.at(-1)[0])) r.push(c.t0); }); return r; };
}
export const SPK = {fox: ['#e2541b', '#fff4e6'], eleph: ['#3f6f9f', '#eef6ff'], mouse: ['#c7264e', '#fff0f4'], owl: ['#1f8a78', '#ecfbf6']};
export function captions(t, y = 1452, skip = []) {
  const c = TL.caps.find(c => t >= c.t0-.02 && t < c.t1); if (!c || skip.includes(c.i)) return; const [k, bg] = SPK[TL.who[c.i]], ws = c.ws.map(w => w[0].replace(/\.\.\.$/, '…').replace(/[.,،।]$/, '')); let px = {ar: 78, bn: 78, ru: 66}[LG] || 80, w, gap; for (;;) { gap = px*.26; w = ws.map(s => tw(s, px)); if (w.reduce((a, b) => a+b)+gap*(ws.length-1) <= 900) break; px -= 2; }
  const tot = w.reduce((a, b) => a+b)+gap*(ws.length-1), u = back((t-c.t0+.05)/.16, 1.4); at2(W/2, y, (hash(c.t0)-.5)*.035, .8+.2*u, g => { paper(tot+78, px*1.5, bg, c.t0); let x = AR ? tot/2 : -tot/2; ws.forEach((s, j) => { const on = t >= c.ws[j][1]-.02 && (j === ws.length-1 || t < c.ws[j+1][1]-.02), cx = AR ? x-w[j]/2 : x+w[j]/2; if (on) { g.fillStyle = k; g.beginPath(); g.roundRect(cx-w[j]/2-13, -px*.62, w[j]+26, px*1.24, 18); g.fill(); } txt(s, cx, 0, px, on ? '#ffffff' : '#241a2b', {maxw: 2000}); x += (AR ? -1 : 1)*(w[j]+gap); }); });
}
export const mouth = (who, t) => { const i = TL.T.findIndex((a, i) => t >= a && t <= TL.E[i]+.05); return i >= 0 && TL.who[i] === who ? TL.env[Math.min(TL.env.length-1, Math.round(t*30))] : 0; };
export const shownText = (s, x, y, px, k, bg, rot, sc, seed = 3, maxw = 900) => at2(x, y, rot, sc, () => { px = Math.min(px, px*maxw/Math.max(1, tw(s, px))); paper(tw(s, px)+70, px*1.5, bg, seed); txt(s, 0, 0, px, k); });
// flat flag icon and the row of five flags at the top
export function flagIcon(x, y, s, on, t, n) { at2(x, y, 0, s, g => { g.strokeStyle = on ? '#6b4129' : 'rgba(255,255,255,.75)'; g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); g.moveTo(-34, 48); g.lineTo(-34, -46); g.stroke(); const f = on ? 5*sin(t*6+n) : 0; g.beginPath(); g.moveTo(-32, -44); g.bezierCurveTo(-8, -58+f, 14, -30-f, 42, -44); g.lineTo(42, 8); g.bezierCurveTo(14, 22-f, -8, -6+f, -32, 8); g.closePath(); g.fillStyle = on ? '#e3262f' : 'rgba(255,255,255,.28)'; g.fill(); g.lineWidth = 5; g.strokeStyle = on ? '#a3141f' : 'rgba(255,255,255,.75)'; g.stroke(); if (on) txt(dig(n), 5, -18, 40, '#fff'); }); }
export function flags(t, when, y = 214) { if (t < when[0]-.1) return; const a = back((t-when[0]+.1)/.3); at2(W/2, y, 0, a, () => { o2.fillStyle = 'rgba(38,22,44,.55)'; o2.beginPath(); o2.roundRect(-330, -76, 660, 152, 76); o2.fill(); when.forEach((w, i) => { const on = t >= w, p = on ? 1+.9*Math.exp(-(t-w)*7)*abs(cos((t-w)*16)) : 1; flagIcon((i-2)*124*(AR ? -1 : 1), 2, 1.05*p, on, t, i+1); }); }); }
export function logo2(x, y, s) { at2(x, y, 0, s/480, g => { const b = (x, y, w, h, r, k) => { g.fillStyle = k; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); }; b(-240, -240, 480, 480, 120, '#14233a'); b(-150, -140, 70, 280, 18, '#16c8e0'); b(80, -140, 70, 280, 18, '#16c8e0'); g.beginPath(); g.moveTo(-122, -18); g.bezierCurveTo(-50, -100, 50, -100, 122, -18); g.lineWidth = 28; g.lineCap = 'round'; g.strokeStyle = '#ffb15c'; g.stroke(); g.fillStyle = '#e8fcff'; g.beginPath(); g.arc(0, 10, 40, 0, 7); g.fill(); }); }

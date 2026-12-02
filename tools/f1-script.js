import { mountActivity } from "../../../../../engine/engine.js?v=31";
import { getLang } from "../../../../../engine/i18n.js?v=10";
import "../../../../../engine/weather.js?v=1";
import { mysteryCard } from "../../../../../engine/game/mystery.js?v=26";

const L = (en, es) => getLang() === "es" ? es : en;
const COVERS = [0, 50, 100], RAINS = [100, 50, 150];
const STORES = {
  run: { color: "#2a8fb5", name: () => L("Runoff", "Escorrentía"), short: () => L("Runoff", "Escorr.") },
  inf: { color: "#8a5a2b", name: () => L("Infiltration", "Infiltración"), short: () => L("Soaks in", "Se infiltra") },
  sto: { color: "#3aa99f", name: () => L("Surface storage", "Almacén superficial"), short: () => L("Puddles", "Charcos") }
};
const SKEY = ["run", "inf", "sto"];
const SERIES = { 100: "#1f6f9c", 50: "#c79a1f", 150: "#C9453B" };
/* the teaching model (brief): runoff = R[0.9I + 0.2(1-I)], infiltration = R*0.7(1-I), storage = 0.1R */
const MODEL = (R, c) => { const I = c / 100; const f = x => Math.round(x * 100) / 100; return { run: f(R * (0.9 * I + 0.2 * (1 - I))), inf: f(R * 0.7 * (1 - I)), sto: f(R * 0.1) }; };
const fmt = v => (Math.round(v * 10) / 10).toString();

/* ---------- small SVG helpers ---------- */
function houseSVG(w = 120) {
  return `<svg viewBox="0 0 120 90" width="${w}" role="img" aria-label="${L("A roof: a hard, impervious surface", "Un tejado: una superficie dura e impermeable")}"><rect y="70" width="120" height="20" fill="#8c96a3"/><rect x="24" y="36" width="72" height="36" fill="#e9d8b8"/><path d="M14 38L60 8l46 30z" fill="#b5483a"/><rect x="52" y="48" width="16" height="24" fill="#7a5a3a"/><path d="M104 40q6 18 0 34" stroke="#2a8fb5" stroke-width="3" fill="none" stroke-dasharray="3 4"/></svg>`;
}
function gardenSVG(w = 120) {
  return `<svg viewBox="0 0 120 90" width="${w}" role="img" aria-label="${L("A planted garden: a pervious surface", "Un jardín plantado: una superficie permeable")}"><rect y="50" width="120" height="40" fill="#7a5c3a"/><rect y="46" width="120" height="10" fill="#4c9a56"/><circle cx="30" cy="40" r="14" fill="#3f8f4e"/><circle cx="62" cy="34" r="17" fill="#58a860"/><circle cx="94" cy="42" r="13" fill="#3f8f4e"/><path d="M40 8v52M70 4v56M96 12v48" stroke="#2a8fb5" stroke-width="3" stroke-dasharray="3 5"/><circle cx="40" cy="64" r="3" fill="#2a8fb5"/><circle cx="70" cy="70" r="3" fill="#2a8fb5"/></svg>`;
}
function roadSVG(w = 120) {
  return `<svg viewBox="0 0 120 90" width="${w}" role="img" aria-label="${L("A road: a hard, impervious surface", "Una calle: una superficie dura e impermeable")}"><rect width="120" height="90" fill="#bcc3cb"/><rect y="28" width="120" height="34" fill="#4a4f57"/><path d="M0 45h120" stroke="#f2e6a0" stroke-width="3" stroke-dasharray="14 10"/><path d="M20 62q30 8 80 6" stroke="#2a8fb5" stroke-width="3" fill="none" stroke-dasharray="3 4"/></svg>`;
}

/* ---------- graph: runoff vs impervious cover ---------- */
function graphSVG(runs) {
  const W = 420, Hh = 260, m = { l: 48, r: 14, t: 18, b: 44 };
  const x = c => m.l + c / 100 * (W - m.l - m.r), y = v => Hh - m.b - v / 150 * (Hh - m.t - m.b);
  let s = `<svg class="sl-graph" viewBox="0 0 ${W} ${Hh}" role="img" aria-label="${L("Runoff against impervious cover", "Escorrentía según la cobertura impermeable")}">`;
  for (let v = 0; v <= 150; v += 50) s += `<line x1="${m.l}" x2="${W - m.r}" y1="${y(v)}" y2="${y(v)}" stroke="#23282d22"/><text x="${m.l - 6}" y="${y(v) + 4}" text-anchor="end" font-size="11" fill="#48515a">${v}</text>`;
  COVERS.forEach(c => s += `<text x="${x(c)}" y="${Hh - m.b + 16}" text-anchor="middle" font-size="12" fill="#48515a">${c}</text>`);
  s += `<text x="${(m.l + W - m.r) / 2}" y="${Hh - 6}" text-anchor="middle" font-size="12" font-weight="700" fill="#23282d">${L("Impervious cover (%)", "Cobertura impermeable (%)")}</text>`;
  s += `<text transform="translate(12 ${(m.t + Hh - m.b) / 2}) rotate(-90)" text-anchor="middle" font-size="12" font-weight="700" fill="#23282d">${L("Runoff (L)", "Escorrentía (L)")}</text>`;
  const list = Object.values(runs);
  RAINS.forEach(R => {
    const pts = COVERS.map(c => { const r = list.find(q => q.rain === R && q.cover === c); return r ? [c, r.runoff] : null; }).filter(Boolean);
    const col = SERIES[R];
    if (pts.length > 1) s += `<polyline points="${pts.map(p => x(p[0]) + "," + y(p[1])).join(" ")}" fill="none" stroke="${col}" stroke-width="2.5" stroke-dasharray="${R === 100 ? "0" : "6 4"}"/>`;
    pts.forEach(p => s += `<circle cx="${x(p[0])}" cy="${y(p[1])}" r="5.5" fill="${col}" stroke="#fff" stroke-width="1.5"/>`);
  });
  if (!list.length) s += `<text x="${W / 2}" y="${Hh / 2}" text-anchor="middle" font-size="13" fill="#727b84">${L("Your graph appears as you save runs", "Tu gráfico aparece al guardar ejecuciones")}</text>`;
  return s + `</svg>`;
}

/* ---------- 3D scene (optional: everything works without it) ---------- */
function makeScene(wrap) {
  if (!window.THREE) return null;
  const T = window.THREE; const C = h => new T.Color(h).convertSRGBToLinear();
  let renderer;
  try { renderer = new T.WebGLRenderer({ antialias: true }); } catch (e) { return null; }
  renderer.outputEncoding = T.sRGBEncoding; renderer.toneMapping = T.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  const cv = renderer.domElement; cv.tabIndex = 0; cv.setAttribute("aria-label", L("3D model neighbourhood. Drag or use arrow keys to look around.", "Barrio a escala en 3D. Arrastra o usa las flechas para mirar."));
  wrap.prepend(cv);
  const scene = new T.Scene(); scene.fog = new T.Fog(C(0xcfe3f0), 32, 80);
  const rnd = (() => { let a = 11; return () => { a = (a * 16807) % 2147483647; return a / 2147483647; }; })();
  const canv = (w, h, fn) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); const t = new T.CanvasTexture(c); t.encoding = T.sRGBEncoding; return t; };
  scene.background = canv(4, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#6aa6d8"); gr.addColorStop(.6, "#bcd9ec"); gr.addColorStop(1, "#e8f1f4"); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const cam = new T.PerspectiveCamera(42, 4 / 3, .1, 160);
  scene.add(new T.HemisphereLight(0xdcecff, 0x7a6a45, .8));
  const sun = new T.DirectionalLight(0xfff1d6, 1.0); sun.position.set(9, 18, 8); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -18, right: 18, top: 16, bottom: -16, near: 1, far: 60 }); scene.add(sun);

  /* ground */
  const grassTex = canv(256, 256, (g, w, h) => { g.fillStyle = "#6fae5d"; g.fillRect(0, 0, w, h); for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${40 + rnd() * 60 | 0},${90 + rnd() * 70 | 0},40,.28)`; g.fillRect(rnd() * w, rnd() * h, 2, 3); } });
  grassTex.wrapS = grassTex.wrapT = T.RepeatWrapping; grassTex.repeat.set(10, 8);
  const ground = new T.Mesh(new T.PlaneGeometry(80, 60), new T.MeshStandardMaterial({ map: grassTex, roughness: 1 })); ground.rotation.x = -Math.PI / 2; ground.position.y = -.02; ground.receiveShadow = true; scene.add(ground);
  /* hills backdrop */
  [[-26, -30, 9, 14], [-6, -36, 12, 18], [18, -32, 10, 15], [34, -26, 7, 10]].forEach(([x, z, h, r]) => { const m = new T.Mesh(new T.SphereGeometry(r, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), new T.MeshStandardMaterial({ color: C(0x5f9a5a), roughness: 1 })); m.scale.y = h / r; m.position.set(x, -.2, z); scene.add(m); });

  /* tile grid: 4 x 4 */
  const N = 4, TS = 2.2, GAP = .14, tiles = [];
  const roofMat = [new T.MeshStandardMaterial({ color: C(0xb5483a), roughness: .8 }), new T.MeshStandardMaterial({ color: C(0x3f5f8a), roughness: .8 })];
  const wallMat = new T.MeshStandardMaterial({ color: C(0xe9d8b8), roughness: .9 });
  const asphalt = new T.MeshStandardMaterial({ color: C(0x4a4f57), roughness: .55 });
  const paving = new T.MeshStandardMaterial({ color: C(0xaab2bb), roughness: .8 });
  const soilMat = new T.MeshStandardMaterial({ color: C(0x7a5c3a), roughness: 1 });
  const leafMats = [new T.MeshStandardMaterial({ color: C(0x3f8f4e), roughness: .85 }), new T.MeshStandardMaterial({ color: C(0x58a860), roughness: .85 })];
  for (let r = 0; r < N; r++) for (let c = 0; c < N; c++) {
    const g = new T.Group(); g.position.set((c - (N - 1) / 2) * (TS + GAP), 0, (r - (N - 1) / 2) * (TS + GAP) - .8);
    const base = new T.Mesh(new T.BoxGeometry(TS, .16, TS), paving); base.position.y = .08; base.receiveShadow = true; g.add(base);
    const hard = new T.Group(), soft = new T.Group();
    const kindRoad = (r * N + c) % 3 === 0;
    if (kindRoad) { const rd = new T.Mesh(new T.BoxGeometry(TS - .12, .06, TS - .12), asphalt); rd.position.y = .19; rd.receiveShadow = true; hard.add(rd); const ln = new T.Mesh(new T.BoxGeometry(.12, .02, TS - .5), new T.MeshStandardMaterial({ color: C(0xf2e6a0) })); ln.position.y = .23; hard.add(ln); }
    else { const w = new T.Mesh(new T.BoxGeometry(1.5, .9, 1.4), wallMat); w.position.y = .6; w.castShadow = true; hard.add(w); const ro = new T.Mesh(new T.ConeGeometry(1.25, .75, 4), roofMat[(r + c) % 2]); ro.rotation.y = Math.PI / 4; ro.position.y = 1.4; ro.castShadow = true; hard.add(ro); }
    const sd = new T.Mesh(new T.BoxGeometry(TS - .12, .1, TS - .12), soilMat); sd.position.y = .2; sd.receiveShadow = true; soft.add(sd);
    for (let k = 0; k < 5; k++) { const b = new T.Mesh(new T.SphereGeometry(.28 + rnd() * .2, 10, 8), leafMats[k % 2]); b.position.set((rnd() - .5) * 1.5, .5 + rnd() * .12, (rnd() - .5) * 1.5); b.scale.y = .8; b.castShadow = true; soft.add(b); }
    g.add(hard); g.add(soft); scene.add(g);
    tiles.push({ g, hard, soft, r, c, amt: 0, tgt: 0, kindRoad });
  }
  /* stream */
  const flowTex = canv(128, 64, (g, w, h) => { g.fillStyle = "#3a9bc8"; g.fillRect(0, 0, w, h); g.strokeStyle = "rgba(255,255,255,.5)"; g.lineWidth = 3; for (let i = 0; i < 9; i++) { const y = rnd() * h, x = rnd() * w; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 14, y - 5, x + 30, y); g.stroke(); } });
  flowTex.wrapS = flowTex.wrapT = T.RepeatWrapping; flowTex.repeat.set(6, 1);
  const bank = new T.Mesh(new T.BoxGeometry(34, .3, 3.4), new T.MeshStandardMaterial({ color: C(0x7a6a45), roughness: 1 })); bank.position.set(0, .05, 7.6); bank.receiveShadow = true; scene.add(bank);
  const stream = new T.Mesh(new T.BoxGeometry(34, .3, 2.4), new T.MeshStandardMaterial({ map: flowTex, roughness: .25, metalness: .1, transparent: true, opacity: .92 })); stream.position.set(0, .2, 7.6); scene.add(stream);
  const streamLabel = (() => { const s = sprite(L("STREAM", "ARROYO"), "#1f6f9c"); s.position.set(-9.5, 1.5, 7.6); scene.add(s); return s; })();

  /* three glass tanks */
  const tanks = {};
  SKEY.forEach((k, i) => {
    const grp = new T.Group(); grp.position.set(11.2, 0, -3.4 + i * 3.8);
    const glass = new T.Mesh(new T.BoxGeometry(2.2, 3.2, 2.2), new T.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: .18, roughness: .05, metalness: 0, side: T.DoubleSide })); glass.position.y = 1.7; grp.add(glass);
    const frame = new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(2.2, 3.2, 2.2)), new T.LineBasicMaterial({ color: 0x23282d })); frame.position.y = 1.7; grp.add(frame);
    const water = new T.Mesh(new T.BoxGeometry(2.0, 1, 2.0), new T.MeshStandardMaterial({ color: C(STORES[k].color), roughness: .2, transparent: true, opacity: .85 })); water.scale.y = .001; water.position.y = .12; grp.add(water);
    const lab = sprite(STORES[k].name(), STORES[k].color); lab.position.set(0, 4.1, 0); grp.add(lab);
    scene.add(grp); tanks[k] = { water, grp };
  });
  function sprite(text, color) {
    const c = canv(256, 96, (g, w, h) => { g.fillStyle = "rgba(255,255,255,.94)"; g.beginPath(); g.roundRect ? g.roundRect(4, 8, w - 8, h - 16, 18) : g.rect(4, 8, w - 8, h - 16); g.fill(); g.lineWidth = 5; g.strokeStyle = color; g.stroke(); g.fillStyle = "#1d2b25"; g.font = "800 34px sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, w / 2, h / 2 + 2, w - 24); });
    const sp = new T.Sprite(new T.SpriteMaterial({ map: c, transparent: true, depthTest: false })); sp.scale.set(2.6, .98, 1); sp.renderOrder = 5; return sp;
  }
  /* clouds + rain */
  const clouds = new T.Group();
  for (let i = 0; i < 6; i++) { const g = new T.Group(); for (let j = 0; j < 4; j++) { const s = new T.Mesh(new T.SphereGeometry(1.7 + rnd() * 1.1, 12, 8), new T.MeshStandardMaterial({ color: C(0xe4e9ee), roughness: 1, transparent: true, opacity: .92 })); s.position.set(j * 1.9 - 3, rnd() * .8, rnd() * 1.4); g.add(s); } g.position.set(-14 + i * 6, 13 + rnd() * 2, -6 + rnd() * 6); clouds.add(g); }
  scene.add(clouds);
  const NR = 900, rg = new T.BufferGeometry(), rp = new Float32Array(NR * 3);
  for (let i = 0; i < NR; i++) { rp[i * 3] = (rnd() - .5) * 20; rp[i * 3 + 1] = rnd() * 14; rp[i * 3 + 2] = (rnd() - .5) * 18; }
  rg.setAttribute("position", new T.BufferAttribute(rp, 3));
  const rain = new T.Points(rg, new T.PointsMaterial({ color: C(0x9fd0ee), size: .13, transparent: true, opacity: .85, depthWrite: false })); rain.visible = false; scene.add(rain);
  /* water particles: runoff, infiltration, puddles */
  const NP = 260, pg = new T.BufferGeometry(), pp = new Float32Array(NP * 3), pc = new Float32Array(NP * 3), parts = [];
  for (let i = 0; i < NP; i++) { parts.push({ life: 0, kind: 0, vx: 0, vy: 0, vz: 0 }); pp[i * 3 + 1] = -50; }
  pg.setAttribute("position", new T.BufferAttribute(pp, 3)); pg.setAttribute("color", new T.BufferAttribute(pc, 3));
  const pts = new T.Points(pg, new T.PointsMaterial({ size: .3, vertexColors: true, transparent: true, opacity: .95, depthWrite: false })); pts.frustumCulled = false; scene.add(pts);
  const KC = SKEY.map(k => new T.Color(STORES[k].color).convertSRGBToLinear());

  /* camera rig */
  const rig = { th: .35, ph: 1.0, r: 21 }, want = { th: .35, ph: 1.0, r: 21 };
  const VIEWS = { wide: { th: .35, ph: 1.0, r: 21 }, close: { th: -.25, ph: .78, r: 12 }, top: { th: 0, ph: .35, r: 24 } };
  function view(n) { Object.assign(want, VIEWS[n] || VIEWS.wide); }
  let drag = null; cv.style.touchAction = "none";
  cv.addEventListener("pointerdown", e => { drag = { x: e.clientX, y: e.clientY }; try { cv.setPointerCapture(e.pointerId); } catch (_) {} });
  cv.addEventListener("pointermove", e => { if (!drag) return; want.th = Math.max(-1.4, Math.min(1.4, want.th - (e.clientX - drag.x) * .006)); want.ph = Math.max(.25, Math.min(1.35, want.ph - (e.clientY - drag.y) * .005)); drag = { x: e.clientX, y: e.clientY }; });
  cv.addEventListener("pointerup", () => { drag = null; }); cv.addEventListener("pointercancel", () => { drag = null; });
  cv.addEventListener("wheel", e => { e.preventDefault(); want.r = Math.max(10, Math.min(34, want.r + e.deltaY * .01)); }, { passive: false });
  cv.addEventListener("keydown", e => { const s = .12; if (e.key === "ArrowLeft") want.th -= s; else if (e.key === "ArrowRight") want.th += s; else if (e.key === "ArrowUp") want.ph = Math.max(.25, want.ph - s); else if (e.key === "ArrowDown") want.ph = Math.min(1.35, want.ph + s); else if (e.key === "+" || e.key === "=") want.r = Math.max(10, want.r - 1.5); else if (e.key === "-") want.r = Math.min(34, want.r + 1.5); else return; e.preventDefault(); });

  /* state driven from the UI */
  let stormOn = false, shares = { run: .5, inf: .3, sto: .2 }, punch = 0, tClock = 0, lastT = performance.now();
  function setCover(I) {
    tiles.forEach(t => { t.tgt = I >= 100 ? 1 : I >= 50 ? ((t.r + t.c) % 2 === 0 ? 1 : 0) : 0; });
  }
  function setTanks(v, R) { SKEY.forEach(k => { tanks[k].water.scale.y = Math.max(.001, v[k] / 150 * 3.0); tanks[k].water.position.y = .12 + tanks[k].water.scale.y / 2; }); stream.position.y = .2 + Math.min(.35, v.run / 150 * .5); }
  function setStorm(t, res, on) { stormOn = on; rain.visible = on; if (res) { const R = res.R; shares = { run: res.run / R, inf: res.inf / R, sto: res.sto / R }; setTanks({ run: res.run * t, inf: res.inf * t, sto: res.sto * t }, R); } }
  function resetTanks() { setTanks({ run: 0, inf: 0, sto: 0 }, 100); stormOn = false; rain.visible = false; }
  function punchCam() { punch = 1; }
  function spawn() {
    const free = parts.findIndex(p => p.life <= 0); if (free < 0) return; const p = parts[free];
    const u = rnd(), kind = u < shares.run ? 0 : u < shares.run + shares.inf ? 1 : 2;
    let pool = tiles.filter(t => kind === 1 ? t.amt < .5 : t.amt > .5); if (!pool.length) pool = tiles; const t = pool[(rnd() * pool.length) | 0];
    p.kind = kind; p.life = 1; p.x = t.g.position.x + (rnd() - .5) * 1.6; p.z = t.g.position.z + (rnd() - .5) * 1.6; p.y = kind === 1 ? .35 : .3; p.vx = (rnd() - .5) * .3; p.vz = kind === 0 ? 3.2 + rnd() * 1.2 : 0; p.vy = kind === 1 ? -1.1 : 0;
    const k = KC[kind]; const i = free; pc[i * 3] = k.r; pc[i * 3 + 1] = k.g; pc[i * 3 + 2] = k.b;
  }
  const calm = () => document.documentElement.getAttribute("data-reduced-motion") === "on";
  let alive = true, ro = null;
  function resize() { const w = wrap.clientWidth || 640, h = wrap.clientHeight || 480; renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
  if (window.ResizeObserver) { ro = new ResizeObserver(resize); ro.observe(wrap); } resize();
  function frame(now) {
    if (!alive) return; requestAnimationFrame(frame); const dt = Math.min(.05, (now - lastT) / 1000); lastT = now; tClock += dt;
    tiles.forEach(t => { t.amt += (t.tgt - t.amt) * Math.min(1, dt * 5); t.hard.scale.set(1, Math.max(.001, t.amt), 1); t.hard.visible = t.amt > .02; const s = 1 - t.amt; t.soft.scale.set(1, Math.max(.001, s), 1); t.soft.visible = s > .02; });
    flowTex.offset.x -= dt * (stormOn ? .5 : .12); clouds.children.forEach((c, i) => { c.position.x += dt * .25 * (calm() ? 0 : 1); if (c.position.x > 24) c.position.x = -24; });
    if (stormOn && !calm()) {
      const a = rp; for (let i = 0; i < NR; i++) { a[i * 3 + 1] -= dt * 16; if (a[i * 3 + 1] < 0) a[i * 3 + 1] = 14; } rg.attributes.position.needsUpdate = true;
      for (let n = 0; n < 5; n++) spawn();
    } else if (stormOn) { for (let n = 0; n < 2; n++) spawn(); }
    for (let i = 0; i < NP; i++) { const p = parts[i]; if (p.life <= 0) { pp[i * 3 + 1] = -50; continue; } p.life -= dt * (p.kind === 2 ? .6 : .55); p.x += p.vx * dt; p.z += p.vz * dt; p.y += p.vy * dt; if (p.kind === 0 && p.z > 6.4) p.life = 0; if (p.kind === 1 && p.y < -.1) p.life -= dt; pp[i * 3] = p.x; pp[i * 3 + 1] = p.y; pp[i * 3 + 2] = p.z; }
    pg.attributes.position.needsUpdate = true; pg.attributes.color.needsUpdate = true;
    ["th", "ph", "r"].forEach(k => { rig[k] += (want[k] - rig[k]) * Math.min(1, dt * 4); });
    const rr = rig.r - punch * 2.2; punch = Math.max(0, punch - dt * 2.2);
    cam.position.set(Math.sin(rig.th) * Math.sin(rig.ph) * rr + 4, Math.cos(rig.ph) * rr + .5, Math.cos(rig.th) * Math.sin(rig.ph) * rr + 1); cam.lookAt(4, .8, 1);
    renderer.render(scene, cam);
  }
  requestAnimationFrame(frame);
  function dispose() { alive = false; ro && ro.disconnect(); try { renderer.dispose(); } catch (_) {} }
  return { setCover, setStorm, resetTanks, view, punch: punchCam, dispose, canvas: cv };
}

/* ---------- the simulation ---------- */
const simulation = {
  orient(host, sim) {
    const bits = [
      { t: L("What changes", "Qué cambia"), d: L("Impervious cover: 0%, 50% or 100% of a fixed model catchment.", "Cobertura impermeable: 0 %, 50 % o 100 % de una cuenca a escala fija.") },
      { t: L("What is measured", "Qué se mide"), d: L("Immediate runoff in litres from a 100 L model rain event (plus infiltration and surface storage).", "Escorrentía inmediata en litros de un episodio de lluvia de 100 L (además de infiltración y almacenamiento superficial).") },
      { t: L("What stays the same", "Qué se mantiene"), d: L("100 L of rain, same catchment size, slope, drainage and starting soil moisture. Change cover only.", "100 L de lluvia, mismo tamaño de cuenca, pendiente, drenaje y humedad inicial del suelo. Cambia solo la cobertura.") }
    ];
    host.innerHTML = `<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(9rem,1fr));gap:.6rem;background:linear-gradient(#bcd9ec,#e8f1f4);border:1px solid var(--line);border-radius:12px;padding:.6rem">${houseSVG(150)}${roadSVG(150)}${gardenSVG(150)}</div>
    <p class="q__hint" style="margin-top:.8rem">${L("Tap each card to reveal how the investigation is designed.", "Toca cada tarjeta para ver cómo está diseñada la investigación.")}</p><div class="sl-obs" id="sl-bits"></div>`;
    const grid = host.querySelector("#sl-bits");
    bits.forEach(b => { const c = document.createElement("div"); c.className = "sl-obs__card"; c.innerHTML = `<strong>${b.t}</strong>`; const btn = document.createElement("button"); btn.type = "button"; btn.className = "sl-obs__btn"; btn.textContent = L("Reveal", "Mostrar"); btn.addEventListener("click", () => { btn.textContent = b.d; btn.classList.add("is-done"); }); c.append(btn); grid.append(c); });
  },

  observation(host, sim) {
    host.innerHTML = `<p class="q__hint">${L("Look at the three surfaces. Tap to notice details. Keep what you SEE separate from why you think it happens: you will explain later.", "Mira las tres superficies. Toca para fijarte en los detalles. Separa lo que VES de por qué crees que ocurre: lo explicarás después.")}</p><div class="sl-obs" id="sl-obsg"></div>`;
    const cards = [
      { svg: houseSVG(), name: L("Roof", "Tejado"), notes: [L("Water slides down the slope towards the gutter.", "El agua resbala por la pendiente hacia el canalón."), L("No water seems to go inside the tiles.", "No parece que el agua entre en las tejas.")] },
      { svg: roadSVG(), name: L("Road", "Calle"), notes: [L("A shiny film of water lies on the dark surface.", "Una película brillante de agua cubre la superficie oscura."), L("The water runs sideways towards the edge.", "El agua corre hacia el borde.")] },
      { svg: gardenSVG(), name: L("Garden", "Jardín"), notes: [L("The water on the soil seems to vanish.", "El agua sobre la tierra parece desaparecer."), L("The soil looks darker where the rain landed.", "La tierra se ve más oscura donde cayó la lluvia.")] }
    ];
    const g = host.querySelector("#sl-obsg");
    cards.forEach(cd => { const c = document.createElement("div"); c.className = "sl-obs__card"; c.innerHTML = `${cd.svg}<strong>${cd.name}</strong>`;
      cd.notes.forEach((n, i) => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-obs__btn"; b.textContent = L("Notice something #", "Fíjate en algo n.º ") + (i + 1); b.addEventListener("click", () => { if (b.classList.contains("is-done")) return; b.textContent = n; b.classList.add("is-done"); sim.mark && sim.mark("observed_surfaces"); }); c.append(b); });
      g.append(c); });
  },

  investigate(host, sim) {
    host.innerHTML = "";
    const st = sim.state; st.runs = st.runs || {}; if (st.R == null) st.R = 100; if (st.I == null) st.I = 50; st.xp = st.xp || 0; st.fin = st.fin || false;
    sim.setScienceMethod({ variables: {
      independent: L("Impervious surface cover (0%, 50% or 100% of the catchment).", "Cobertura de superficie impermeable (0 %, 50 % o 100 % de la cuenca)."),
      dependent: L("Immediate runoff (L), with infiltration (L) and surface storage (L) as the other two stores.", "Escorrentía inmediata (L), con la infiltración (L) y el almacenamiento superficial (L) como los otros dos almacenes."),
      controlled: L("100 L of rain in the core comparison, same catchment size, slope, drainage and starting soil moisture. The 50 L and 150 L runs are a separate sensitivity extension. The model is deterministic, so repeat clicks are not replicates.", "100 L de lluvia en la comparación principal, mismo tamaño de cuenca, pendiente, drenaje y humedad inicial. Las ejecuciones de 50 L y 150 L son una extensión de sensibilidad aparte. El modelo es determinista, así que repetir clics no son réplicas.") } });
    const root = document.createElement("div"); root.className = "sl-lab"; host.append(root);
    const left = document.createElement("div"); left.className = "sl-stagecol";
    const stage = document.createElement("div"); stage.className = "sl-stage"; stage.style.background = "linear-gradient(#9ec9e8,#dcecf5)";
    stage.innerHTML = `<div class="sl-hud"><span class="sl-chip" id="sl-month">${L("Ready", "Listo")}</span><span class="sl-chip sl-chip--warn">${L("MODEL DATA · synthetic", "DATOS DEL MODELO · sintéticos")}</span></div>`;
    left.append(stage);
    const viewRow = document.createElement("div"); viewRow.className = "sl-row"; left.append(viewRow);
    const tankbar = document.createElement("div"); tankbar.className = "panel stack"; tankbar.innerHTML = `<p class="eyebrow">${L("Where did the water go? (litres)", "¿Adónde fue el agua? (litros)")}</p><div id="fb-bars" style="display:grid;gap:.4rem"></div><div id="fb-sum" class="sl-fb" aria-live="polite"></div>`;
    left.append(tankbar);
    const gcard = document.createElement("div"); gcard.className = "panel stack"; gcard.innerHTML = `<p class="eyebrow">${L("Your graph (built from your saved runs)", "Tu gráfico (con tus ejecuciones guardadas)")}</p><div id="sl-graph"></div><div class="sl-legend" id="fb-leg"></div><p class="sl-model">${L("Model data, not field measurements", "Datos del modelo, no mediciones de campo")}</p>`;
    left.append(gcard);
    const right = document.createElement("div"); right.className = "stack";
    root.append(left, right);
    const $ = id => host.querySelector("#" + id);

    const scene = makeScene(stage);
    if (scene) { [["wide", L("Wide view", "Vista amplia")], ["close", L("Close-up", "Primer plano")], ["top", L("From above", "Desde arriba")]].forEach(([k, t]) => { const b = document.createElement("button"); b.type = "button"; b.className = "btn"; b.textContent = t; b.addEventListener("click", () => scene.view(k)); viewRow.append(b); }); scene.setCover(st.I); }
    else { stage.insertAdjacentHTML("beforeend", `<div style="position:absolute;inset:0;display:grid;place-items:center;padding:1rem;text-align:center;color:#17324a;font-weight:700">${L("3D view is not available on this device. Use the controls and the water bars: everything still works.", "La vista 3D no está disponible en este dispositivo. Usa los controles y las barras de agua: todo sigue funcionando.")}</div>`); }

    /* controls */
    const ctl = document.createElement("div"); ctl.className = "panel stack";
    ctl.innerHTML = `<p class="eyebrow">${L("1 · Pave the catchment", "1 · Pavimenta la cuenca")}</p><div class="sl-seg" id="fb-cover"></div>
      <p class="eyebrow">${L("2 · Rainfall", "2 · Lluvia")}</p><div class="sl-seg" id="fb-rain"></div><p class="q__hint" id="fb-rainnote"></p>
      <p class="eyebrow">${L("3 · Guess first: how many litres will run off?", "3 · Adivina primero: ¿cuántos litros correrán?")}</p>
      <label class="field__label" for="fb-guess">${L("My guess", "Mi estimación")}: <b id="fb-gv">50</b> L</label><input id="fb-guess" type="range" min="0" max="150" step="5" value="50" style="width:100%;accent-color:var(--accent)">
      <button type="button" class="btn btn--signal" id="fb-run">${L("4 · Start the cloudburst ▶", "4 · Empezar el chaparrón ▶")}</button>
      <div class="sl-fb" id="fb-msg" aria-live="polite"></div>`;
    right.append(ctl);
    const pg = document.createElement("div"); pg.className = "panel stack"; pg.innerHTML = `<p class="eyebrow">${L("Your runs (tap a box to set it up)", "Tus ejecuciones (toca una casilla para prepararla)")}</p><div class="sl-grid" id="fb-grid"></div><p class="q__hint" id="fb-prog"></p><div class="sl-row"><span class="sl-chip" id="fb-xp" style="background:#23805F">XP 0</span></div>`;
    right.append(pg);

    const mk = (id, vals, key, label, sub) => { const w = $(id); w.innerHTML = ""; vals.forEach(v => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.dataset.v = v; b.innerHTML = `${label(v)}<small>${sub(v)}</small>`; b.addEventListener("click", () => { if (running) return; st[key] = v; sim.saveState(); sync(); if (key === "I" && scene) scene.setCover(v); }); w.append(b); }); };
    mk("fb-cover", COVERS, "I", v => `${v}%`, v => v === 0 ? L("all garden", "todo jardín") : v === 100 ? L("all hard", "todo duro") : L("half and half", "mitad y mitad"));
    mk("fb-rain", [50, 100, 150], "R", v => `${v} L`, v => v === 100 ? L("core test", "prueba principal") : L("extension", "extensión"));
    $("fb-guess").addEventListener("input", e => { $("fb-gv").textContent = e.target.value; });
    let running = false;
    const runKey = (R, I) => R + "-" + I;
    function sync() {
      host.querySelectorAll("#fb-cover .sl-opt").forEach(b => { b.setAttribute("aria-pressed", +b.dataset.v === st.I); b.classList.toggle("is-done", !!st.runs[runKey(st.R, +b.dataset.v)]); });
      host.querySelectorAll("#fb-rain .sl-opt").forEach(b => b.setAttribute("aria-pressed", +b.dataset.v === st.R));
      $("fb-rainnote").textContent = st.R === 100 ? L("100 L is the core comparison: change cover only.", "100 L es la comparación principal: cambia solo la cobertura.") : L("Extension: a separate sensitivity study. Do not mix it into the core comparison.", "Extensión: un estudio de sensibilidad aparte. No lo mezcles con la comparación principal.");
      const g = $("fb-grid"); g.innerHTML = `<span></span>${COVERS.map(c => `<strong style="text-align:center">${c}%</strong>`).join("")}`;
      [100, 50, 150].forEach(R => { g.insertAdjacentHTML("beforeend", `<strong>${R} L</strong>`); COVERS.forEach(c => { const done = !!st.runs[runKey(R, c)]; const b = document.createElement("button"); b.type = "button"; b.className = "sl-cell" + (done ? " is-on" : ""); b.style.border = "0"; b.style.cursor = "pointer"; b.textContent = done ? st.runs[runKey(R, c)].runoff + " L" : "·"; b.setAttribute("aria-label", `${R} L, ${c}%`); b.addEventListener("click", () => { if (running) return; st.R = R; st.I = c; sim.saveState(); sync(); scene && scene.setCover(c); }); g.append(b); }); });
      const core = COVERS.filter(c => st.runs[runKey(100, c)]).length, ext = Object.keys(st.runs).length - core;
      $("fb-prog").textContent = L(`Core comparison: ${core}/3 runs. Extension: ${ext}/6 runs.`, `Comparación principal: ${core}/3 ejecuciones. Extensión: ${ext}/6 ejecuciones.`);
      $("fb-xp").textContent = "XP " + st.xp;
      $("sl-graph").innerHTML = graphSVG(st.runs);
      $("fb-leg").innerHTML = RAINS.map(R => `<span><i style="width:14px;height:4px;background:${SERIES[R]};display:inline-block"></i> ${R} L</span>`).join("");
      bars(st.last || null, 1);
    }
    function bars(res, t) {
      const R = res ? res.R : 100, vals = res ? { run: res.run * t, inf: res.inf * t, sto: res.sto * t } : { run: 0, inf: 0, sto: 0 };
      $("fb-bars").innerHTML = SKEY.map(k => `<div style="display:grid;grid-template-columns:7.5rem 1fr 3.6rem;gap:.5rem;align-items:center"><span style="font-weight:800;color:${STORES[k].color}">${STORES[k].name()}</span><div class="olp-bar" aria-hidden="true" style="height:16px;display:block"><i style="display:block;height:100%;width:${Math.min(100, vals[k] / R * 100)}%;background:${STORES[k].color}"></i></div><b>${fmt(vals[k])} L</b></div>`).join("");
    }
    function balance() {
      const r = st.last; if (!r) return;
      $("fb-sum").innerHTML = `<button type="button" class="btn" id="fb-chk">${L("Check the water balance", "Comprobar el balance de agua")}</button>`;
      $("fb-chk").addEventListener("click", () => { const tot = Math.round((r.run + r.inf + r.sto) * 100) / 100; $("fb-sum").className = "sl-fb ok"; $("fb-sum").style.color = "#0f5b43"; $("fb-sum").textContent = `✓ ${fmt(r.run)} + ${fmt(r.inf)} + ${fmt(r.sto)} = ${fmt(tot)} L = ${L("the rain", "la lluvia")} (${r.R} L). ${L("No water is lost: it is conserved.", "No se pierde agua: se conserva.")}`; st.xp += 5; sim.saveState(); scene && scene.punch(); sim.mark && sim.mark("checked_balance"); $("fb-xp").textContent = "XP " + st.xp; });
    }
    function finishCheck() {
      const core = COVERS.filter(c => st.runs[runKey(100, c)]).length;
      if (core === 3 && !st.fin) { st.fin = true; sim.saveState();
        sim.unlock && sim.unlock({ key: "core-runs", lang: getLang(), title: L("Core comparison complete!", "¡Comparación principal completa!"), sub: L("Three runs: 0%, 50% and 100% cover. Now explain the pattern, try the 50 L and 150 L extension, or play Follow the Drop.", "Tres ejecuciones: 0 %, 50 % y 100 % de cobertura. Ahora explica el patrón, prueba la extensión de 50 L y 150 L, o juega a Sigue la gota."), go: L("Show me the bonus game", "Ver el juego extra"), later: L("Keep investigating", "Seguir investigando"), onGo: () => { const r = host.querySelector(".sl-drop"); r && r.scrollIntoView({ behavior: "smooth" }); } }); }
    }
    function run() {
      if (running) return; const R = st.R, I = st.I, res = { R, cover: I, ...MODEL(R, I) }, key = runKey(R, I), guess = +$("fb-guess").value; running = true;
      const btn = $("fb-run"); btn.disabled = true; btn.textContent = L("Storm in progress...", "Tormenta en marcha...");
      $("fb-sum").textContent = ""; $("fb-sum").className = "sl-fb"; st.last = res;
      if (scene) { scene.view("wide"); scene.setCover(I); scene.resetTanks(); scene.setStorm(0, res, true); }
      const calm = document.documentElement.getAttribute("data-reduced-motion") === "on", DUR = calm ? 2500 : 7500, t0 = Date.now();
      const iv = setInterval(() => {
        const t = Math.min(1, (Date.now() - t0) / DUR); scene && scene.setStorm(t, res, t < 1); bars(res, t); $("sl-month").textContent = L("Rain falling", "Cayendo la lluvia") + " " + Math.round(t * R) + " / " + R + " L";
        if (t >= 1) { clearInterval(iv); done(); }
      }, 60);
      function done() {
        running = false; btn.disabled = false; btn.textContent = L("4 · Start the cloudburst ▶", "4 · Empezar el chaparrón ▶"); scene && scene.punch(); $("sl-month").textContent = L("Storm over", "Tormenta terminada");
        const diff = Math.abs(guess - res.run), msg = diff <= 5 ? L("Great estimate!", "¡Gran estimación!") : diff <= 20 ? L("Close. Compare it with the water bars.", "Cerca. Compárala con las barras de agua.") : L("Surprising? Check where the water went.", "¿Sorprendente? Mira adónde fue el agua.");
        $("fb-msg").textContent = `${msg} ${L("You guessed", "Estimaste")} ${guess} L, ${L("runoff was", "la escorrentía fue")} ${fmt(res.run)} L.`;
        if (st.runs[key]) { sim.toast(L("Already saved: identical settings give identical results (not a new replicate). Try a different setting.", "Ya guardada: los mismos ajustes dan los mismos resultados (no es una réplica nueva). Prueba otro ajuste."), "info"); balance(); return; }
        st.runs[key] = { rain: R, cover: I, runoff: res.run, infil: res.inf, store: res.sto }; st.xp += 25 + (diff <= 5 ? 10 : 0); sim.saveState();
        sim.recordTrial({ rain: R, cover: I, runoff: res.run, infil: res.inf, store: res.sto });
        sim.toast(L(`Saved: ${R} L, ${I}% hard. Runoff ${fmt(res.run)} L, soaks in ${fmt(res.inf)} L, puddles ${fmt(res.sto)} L.`, `Guardado: ${R} L, ${I} % dura. Escorrentía ${fmt(res.run)} L, se infiltra ${fmt(res.inf)} L, charcos ${fmt(res.sto)} L.`), "correct");
        sync(); balance(); finishCheck();
      }
    }
    $("fb-run").addEventListener("click", run);
    sync(); if (st.last) balance();

    /* ----- bonus: Follow the Drop ----- */
    const drop = document.createElement("section"); drop.className = "sl-rescue sl-drop"; host.append(drop);
    const D = st.drop = st.drop || { round: 0, score: 0, started: false };
    const ITEMS = [
      { t: L("Rain sliding off a tiled roof into the gutter", "Lluvia que resbala por un tejado hasta el canalón"), a: "run" },
      { t: L("Water soaking into a flower bed", "Agua que se mete en un parterre"), a: "inf" },
      { t: L("A puddle held in a dip in the road", "Un charco retenido en un hueco de la calle"), a: "sto" },
      { t: L("A sheet of water streaming across tarmac to a drain", "Una lámina de agua que cruza el asfalto hacia un desagüe"), a: "run" },
      { t: L("Water sinking into the lawn", "Agua que se hunde en el césped"), a: "inf" },
      { t: L("A film of water sitting on a leaf", "Una película de agua sobre una hoja"), a: "sto" }
    ];
    const HOOK = { run: L("Runoff is water that runs over the surface towards the stream.", "La escorrentía es agua que corre por la superficie hacia el arroyo."), inf: L("Infiltration is water soaking down into the soil.", "La infiltración es agua que se mete hacia abajo en el suelo."), sto: L("Storage is water held on the surface for a while.", "El almacenamiento es agua retenida un rato en la superficie.") };
    const BAL = [{ v: [20, 70, 10], ok: true }, { v: [60, 45, 10], ok: false }, { v: [55, 35, 10], ok: true }, { v: [90, 10, 10], ok: false }];
    function renderDrop() {
      drop.innerHTML = `<p class="eyebrow" style="color:#bfe6ff">${L("Bonus · optional · 3-5 minutes", "Extra · opcional · 3-5 minutos")}</p><h3>${L("Follow the Drop", "Sigue la gota")}</h3>`;
      if (!D.started) { drop.insertAdjacentHTML("beforeend", `<p>${L("Route each drop into the right store, then spot the water balances that do not add up to 100 L. No timer, no lives.", "Lleva cada gota al almacén correcto y detecta los balances de agua que no suman 100 L. Sin reloj, sin vidas.")}</p>`); const b = document.createElement("button"); b.type = "button"; b.className = "btn btn--signal"; b.textContent = L("Play", "Jugar"); b.addEventListener("click", () => { D.started = true; sim.saveState(); renderDrop(); }); drop.append(b); return; }
      if (D.round > 1) { drop.insertAdjacentHTML("beforeend", `<p><strong>${L("Nice routing!", "¡Buen trabajo!")}</strong> ${L("Score", "Puntos")} ${D.score}/10. ${L("Remember: runoff + infiltration + storage always equals the rain.", "Recuerda: escorrentía + infiltración + almacenamiento siempre es igual a la lluvia.")}</p>`); const b = document.createElement("button"); b.type = "button"; b.className = "btn"; b.textContent = L("Play again", "Jugar otra vez"); b.addEventListener("click", () => { D.round = 0; D.score = 0; sim.saveState(); renderDrop(); }); drop.append(b); return; }
      const box = document.createElement("div"); box.className = "sl-rq"; drop.append(box);
      const fb = document.createElement("div"); fb.className = "sl-fb";
      if (D.round === 0) {
        box.innerHTML = `<strong>${L("Round 1: which store does each drop go to?", "Ronda 1: ¿a qué almacén va cada gota?")}</strong>`; let remaining = ITEMS.length;
        ITEMS.forEach(it => { const row = document.createElement("div"); row.style.cssText = "display:grid;gap:.4rem;background:rgba(255,255,255,.08);border-radius:10px;padding:.5rem"; row.innerHTML = `<span>${it.t}</span>`; const o = document.createElement("div"); o.className = "sl-row";
          SKEY.forEach(k => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.style.minWidth = "7rem"; b.textContent = STORES[k].name(); b.addEventListener("click", () => { if (row.dataset.done) return; if (k === it.a) { row.dataset.done = 1; b.style.background = "#c6f3d6"; D.score++; remaining--; fb.className = "sl-fb ok"; fb.textContent = "✓ " + HOOK[it.a]; if (!remaining) { D.round = 1; sim.saveState(); setTimeout(renderDrop, 900); } } else { b.disabled = true; b.style.opacity = .5; fb.className = "sl-fb no"; fb.textContent = L("Not quite. Try another store.", "Casi. Prueba con otro almacén."); } }); o.append(b); });
          row.append(o); box.append(row); });
      } else {
        box.innerHTML = `<strong>${L("Round 2: tap the balances that do NOT add up to a 100 L storm", "Ronda 2: toca los balances que NO suman una tormenta de 100 L")}</strong>`; let found = 0; const need = BAL.filter(b => !b.ok).length;
        BAL.forEach(bl => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.style.cssText = "width:100%;grid-auto-flow:column;justify-content:space-between"; const sum = bl.v[0] + bl.v[1] + bl.v[2]; b.innerHTML = `<span>${L("Runoff", "Escorr.")} ${bl.v[0]} + ${L("Soak", "Infiltr.")} ${bl.v[1]} + ${L("Puddle", "Charco")} ${bl.v[2]}</span><span>= ?</span>`;
          b.addEventListener("click", () => { if (b.dataset.done) return; b.dataset.done = 1; b.lastChild.textContent = "= " + sum + " L"; if (!bl.ok) { found++; D.score += 2; b.style.background = "#c6f3d6"; fb.className = "sl-fb ok"; fb.textContent = "✓ " + L(`${sum} L is not 100 L, so this balance is broken.`, `${sum} L no es 100 L, así que este balance está roto.`); } else { b.style.background = "#ffe9bf"; fb.className = "sl-fb no"; fb.textContent = L("This one adds up to 100 L: it is a valid balance.", "Este suma 100 L: es un balance válido."); } if (found === need && box.querySelectorAll("[data-done]").length >= 1) { D.round = 2; sim.saveState(); setTimeout(renderDrop, 1100); } }); box.append(b); });
      }
      box.append(fb);
    }
    renderDrop();

    /* Second bonus option: Mystery Game (shared game kit) with its own bonus questions */
    drop.after(mysteryCard({ lang: getLang(), questions: [
      { q: L("What is a catchment?", "¿Qué es una cuenca?"), options: [L("An area of land that drains water towards one outlet", "Un área de terreno que drena el agua hacia una salida"), L("A kind of fish net used in rivers", "Un tipo de red de pesca usada en los ríos"), L("The deepest part of a lake", "La parte más profunda de un lago")], answer: 0, hook: L("Rain falling anywhere in a catchment ends up at the same outlet.", "La lluvia que cae en cualquier punto de una cuenca acaba en la misma salida.") },
      { q: L("Which surface lets the most rain soak in?", "¿Qué superficie deja que se infiltre más lluvia?"), options: [L("A tarmac car park", "Un aparcamiento de asfalto"), L("A tiled roof", "Un tejado de tejas"), L("A planted garden bed", "Un parterre plantado")], answer: 2, hook: L("Soil and plants take water in; hard surfaces do not.", "El suelo y las plantas absorben agua; las superficies duras no.") },
      { q: L("What does impervious mean?", "¿Qué significa impermeable?"), options: [L("Water cannot easily pass through it", "El agua no puede atravesarlo fácilmente"), L("It is very cold", "Es muy frío"), L("It grows quickly", "Crece rápido")], answer: 0, hook: L("Impervious surfaces stop infiltration.", "Las superficies impermeables impiden la infiltración.") },
      { q: L("In the model, runoff + infiltration + storage always equals...", "En el modelo, escorrentía + infiltración + almacenamiento siempre es igual a..."), options: [L("Twice the rainfall", "El doble de la lluvia"), L("The rainfall", "La lluvia"), L("Zero", "Cero")], answer: 1, hook: L("Water is conserved: none is created or lost.", "El agua se conserva: no se crea ni se pierde.") },
      { q: L("A model gives identical results every time you run the same settings. What is it called?", "Un modelo da resultados idénticos cada vez que ejecutas los mismos ajustes. ¿Cómo se llama?"), options: [L("Random", "Aleatorio"), L("Deterministic", "Determinista"), L("Natural", "Natural")], answer: 1, hook: L("Repeat clicks of a deterministic model are not replicates.", "Repetir clics de un modelo determinista no son réplicas.") },
      { q: L("A large runoff volume tells us...", "Un gran volumen de escorrentía nos dice..."), options: [L("Exactly where it will flood", "Exactamente dónde habrá inundación"), L("That more water leaves the surface quickly, but not alone whether flooding happens", "Que sale más agua de la superficie rápido, pero por sí solo no si habrá inundación"), L("That rain is not important", "Que la lluvia no importa")], answer: 1, hook: L("Flood risk also needs pipes, storm length, soil wetness and exposure.", "El riesgo de inundación necesita también tuberías, duración, humedad del suelo y exposición.") },
      { type: "order", topic: L("Impervious cover, smallest to largest", "Cobertura impermeable, de menor a mayor"), q: L("Which comes {pos}?", "¿Cuál es el {pos}?"), pos: "first", items: [L("0%", "0 %"), L("25%", "25 %"), L("50%", "50 %"), L("100%", "100 %")], hook: L("0% means no hard surface at all.", "0 % significa ninguna superficie dura.") },
      { type: "match", topic: L("Water words", "Palabras del agua"), q: L("Which meaning matches {a}?", "¿Qué significado corresponde a {a}?"), pairs: [[L("Runoff", "Escorrentía"), L("Water flowing over the surface", "Agua que fluye por la superficie")], [L("Infiltration", "Infiltración"), L("Water soaking into soil", "Agua que entra en el suelo")], [L("Catchment", "Cuenca"), L("Land draining to one outlet", "Terreno que drena a una salida")], [L("Impervious", "Impermeable"), L("Water cannot pass through", "El agua no pasa")]], hook: L("Exact words make clear science.", "Las palabras exactas hacen una ciencia clara.") }
    ], onFinish(r) { sim.toast(L(`Mystery game complete - score ${r.score}, ${r.accuracy}% accuracy.`, `Juego sorpresa completo - puntaje ${r.score}, ${r.accuracy}% de acierto.`), "info"); } }));
  }
};

mountActivity({ simulation }).catch(e => {
  console.error("Activity failed to start:", e);
  const r = document.getElementById("lab-root");
  if (r) r.innerHTML = '<p class="nav-empty">Something went wrong. Please refresh.</p>';
});

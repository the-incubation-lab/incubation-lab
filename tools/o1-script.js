import { mountActivity } from "../../../../../engine/engine.js?v=31";
import { getLang } from "../../../../../engine/i18n.js?v=10";
import "../../../../../engine/weather.js?v=1";
import { mysteryCard } from "../../../../../engine/game/mystery.js?v=26";

const L = (en, es) => getLang() === "es" ? es : en;
const TYPES = ["A", "B", "C"], INDS = [1, 2, 3], HOURS = [0, 2, 4];
const RATE = { A: 2, B: 5, C: 8 }, MULT = { 1: .9, 2: 1.0, 3: 1.1 };
const COL = { A: "#23805F", B: "#C79A1F", C: "#C9453B" };
const MARK = { A: "circle", B: "square", C: "tri" };
const DASH = { A: "0", B: "7 4", C: "2 4" };
/* the teaching model (brief): loss = rate x multiplier x hours, bounded 0-100 */
const LOSS = (T, j, h) => Math.round(Math.min(100, Math.max(0, RATE[T] * MULT[j] * h)) * 100) / 100;
const fmt = v => (Math.round(v * 10) / 10).toString();
const tname = T => L("Type " + T, "Tipo " + T);
const TDESC = {
  A: () => L("smooth domed covering", "cubierta lisa en forma de cúpula"),
  B: () => L("ridged covering that partly closes", "cubierta con crestas que se cierra en parte"),
  C: () => L("soft body, no covering", "cuerpo blando, sin cubierta")
};

/* ---------- SVG helpers ---------- */
function animalSVG(T, w = 130) {
  const c = COL[T];
  const shapes = {
    A: `<path d="M22 66q4-44 38-44t38 44z" fill="#d9c9a8" stroke="#6b5a3a" stroke-width="3"/><path d="M36 64q3-26 24-26" stroke="#bba67c" stroke-width="3" fill="none"/>`,
    B: `<path d="M20 66q2-30 40-36t42 36z" fill="#c9a87e" stroke="#6b4a2a" stroke-width="3"/><path d="M34 64q0-24 12-30M50 64q0-26 8-32M66 64q0-24 6-30M82 64q0-20 4-26" stroke="#8a6a3e" stroke-width="3" fill="none"/>`,
    C: `<ellipse cx="60" cy="52" rx="38" ry="16" fill="#e9a0a0" stroke="#a04848" stroke-width="3"/><path d="M30 44q4-18 14-14M60 38q0-20 10-14M82 44q6-16 14-10" stroke="#a04848" stroke-width="4" fill="none" stroke-linecap="round"/>`
  };
  return `<svg viewBox="0 0 120 90" width="${w}" role="img" aria-label="${tname(T)}: ${TDESC[T]()} (${L("fictional", "ficticio")})"><rect y="66" width="120" height="24" fill="#8a8f98"/>${shapes[T]}<rect x="2" y="2" width="26" height="22" rx="6" fill="${c}"/><text x="15" y="19" text-anchor="middle" font-size="16" font-weight="800" fill="#fff" font-family="sans-serif">${T}</text></svg>`;
}
function marker(T, x, y, r, extra = "") {
  const c = COL[T];
  if (MARK[T] === "square") return `<rect x="${x - r}" y="${y - r}" width="${2 * r}" height="${2 * r}" fill="${c}" ${extra}/>`;
  if (MARK[T] === "tri") return `<polygon points="${x},${y - r * 1.2} ${x - r * 1.1},${y + r} ${x + r * 1.1},${y + r}" fill="${c}" ${extra}/>`;
  return `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${extra}/>`;
}

/* ---------- graph: mean loss vs time, raw points ---------- */
function graphSVG(runs) {
  const W = 420, Hh = 270, m = { l: 48, r: 14, t: 18, b: 44 };
  const x = h => m.l + h / 4 * (W - m.l - m.r), y = v => Hh - m.b - v / 40 * (Hh - m.t - m.b);
  let s = `<svg class="sl-graph" viewBox="0 0 ${W} ${Hh}" role="img" aria-label="${L("Mean water loss against exposure time for three types", "Pérdida media de agua según el tiempo de exposición para tres tipos")}">`;
  for (let v = 0; v <= 40; v += 10) s += `<line x1="${m.l}" x2="${W - m.r}" y1="${y(v)}" y2="${y(v)}" stroke="#23282d22"/><text x="${m.l - 6}" y="${y(v) + 4}" text-anchor="end" font-size="11" fill="#48515a">${v}</text>`;
  HOURS.forEach(h => s += `<text x="${x(h)}" y="${Hh - m.b + 16}" text-anchor="middle" font-size="12" fill="#48515a">${h}</text>`);
  s += `<text x="${(m.l + W - m.r) / 2}" y="${Hh - 6}" text-anchor="middle" font-size="12" font-weight="700" fill="#23282d">${L("Exposure time (model hours)", "Tiempo de exposición (horas del modelo)")}</text>`;
  s += `<text transform="translate(12 ${(m.t + Hh - m.b) / 2}) rotate(-90)" text-anchor="middle" font-size="12" font-weight="700" fill="#23282d">${L("Water loss (% initial mass)", "Pérdida de agua (% masa inicial)")}</text>`;
  const list = Object.values(runs);
  TYPES.forEach(T => {
    const means = HOURS.map(h => { const r = list.filter(q => q.type === T && q.hrs === h); return r.length ? [h, r.reduce((a, q) => a + q.loss, 0) / r.length] : null; }).filter(Boolean);
    if (means.length > 1) s += `<polyline points="${means.map(p => x(p[0]) + "," + y(p[1])).join(" ")}" fill="none" stroke="${COL[T]}" stroke-width="2.5" stroke-dasharray="${DASH[T]}"/>`;
    list.filter(q => q.type === T).forEach(q => { s += marker(T, x(q.hrs) + (q.ind - 2) * 5, y(q.loss), 3.2, `opacity=".55"`); });
    means.forEach(p => { s += marker(T, x(p[0]), y(p[1]), 6, `stroke="#fff" stroke-width="1.5"`); });
    if (means.length) { const last = means[means.length - 1]; s += `<text x="${x(last[0]) - 8}" y="${y(last[1]) - 10}" text-anchor="end" font-size="12" font-weight="800" fill="${COL[T]}">${T}</text>`; }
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
  const cv = renderer.domElement; cv.tabIndex = 0; cv.setAttribute("aria-label", L("3D rocky shore cross-section. Drag or use arrow keys to look around.", "Sección 3D de una costa rocosa. Arrastra o usa las flechas para mirar."));
  wrap.prepend(cv);
  const scene = new T.Scene(); scene.fog = new T.Fog(C(0xcfe3f0), 34, 90);
  const rnd = (() => { let a = 7; return () => { a = (a * 16807) % 2147483647; return a / 2147483647; }; })();
  const canv = (w, h, fn) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); const t = new T.CanvasTexture(c); t.encoding = T.sRGBEncoding; return t; };
  scene.background = canv(4, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#5f9fd6"); gr.addColorStop(.6, "#bcd9ec"); gr.addColorStop(1, "#f1f1e6"); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const cam = new T.PerspectiveCamera(42, 4 / 3, .1, 160);
  scene.add(new T.HemisphereLight(0xdcecff, 0x8a7a55, .85));
  const sun = new T.DirectionalLight(0xfff1d6, 1.0); sun.position.set(-8, 16, 10); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -16, right: 16, top: 14, bottom: -14, near: 1, far: 60 }); scene.add(sun);

  /* sloping shore: height h(z) from +2.6 at the back to -1.4 at the sea */
  const H = z => z < -2 ? 2.6 - (z + 10) * .02 : 2.4 - (z + 2) * .38;
  const sandTex = canv(256, 256, (g, w, h) => { g.fillStyle = "#cdb98a"; g.fillRect(0, 0, w, h); for (let i = 0; i < 3000; i++) { g.fillStyle = `rgba(${120 + rnd() * 60 | 0},${100 + rnd() * 50 | 0},60,.22)`; g.fillRect(rnd() * w, rnd() * h, 2, 2); } });
  sandTex.wrapS = sandTex.wrapT = T.RepeatWrapping; sandTex.repeat.set(8, 6);
  const geo = new T.PlaneGeometry(40, 26, 40, 26); geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position; for (let i = 0; i < pos.count; i++) { const z = pos.getZ(i); pos.setY(i, H(z) + (rnd() - .5) * .08); } geo.computeVertexNormals();
  const ground = new T.Mesh(geo, new T.MeshStandardMaterial({ map: sandTex, roughness: 1 })); ground.receiveShadow = true; ground.position.z = 0; scene.add(ground);
  /* rock shelf where the animals live */
  const rockMat = new T.MeshStandardMaterial({ color: C(0x6e6b66), roughness: .95 });
  [[-6, .6, 6, 1.8, 1.2], [0, .5, 6.4, 2.4, 1.4], [6, .4, 6.2, 2.0, 1.1]].forEach(([x, y, z, sx, sz]) => { const r = new T.Mesh(new T.DodecahedronGeometry(1.2, 0), rockMat); r.scale.set(sx, .5, sz); r.position.set(x, H(z - 1) + .2, z - 1); r.castShadow = true; r.receiveShadow = true; scene.add(r); });
  /* water (transparent block, occluded by the shore as the tide goes out) */
  const waterTex = canv(128, 64, (g, w, h) => { g.fillStyle = "#3a9bc8"; g.fillRect(0, 0, w, h); g.strokeStyle = "rgba(255,255,255,.5)"; g.lineWidth = 3; for (let i = 0; i < 9; i++) { const y = rnd() * h, x = rnd() * w; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 14, y - 5, x + 30, y); g.stroke(); } });
  waterTex.wrapS = waterTex.wrapT = T.RepeatWrapping; waterTex.repeat.set(4, 2);
  const water = new T.Mesh(new T.BoxGeometry(40, 8, 26), new T.MeshStandardMaterial({ map: waterTex, color: 0xcfe9ff, roughness: .2, metalness: .1, transparent: true, opacity: .62, depthWrite: false })); water.position.set(0, 0, 4); scene.add(water);
  const setLevel = y => { water.position.y = y - 4; };
  setLevel(2.4);

  /* the three fictional animals on the shelf */
  const animals = {};
  const mat = (hex, r = .7) => new T.MeshStandardMaterial({ color: C(hex), roughness: r });
  TYPES.forEach((Tp, i) => {
    const g = new T.Group(); const z = 3.4 + (i === 1 ? .2 : 0); g.position.set(-4 + i * 4, H(z) + .02, z);
    const body = new T.Group(); g.add(body);
    if (Tp === "A") { const d = new T.Mesh(new T.SphereGeometry(.95, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), mat(0xd9c9a8, .45)); d.castShadow = true; body.add(d); }
    if (Tp === "B") { const d = new T.Mesh(new T.SphereGeometry(.95, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), mat(0xc9a87e, .6)); d.scale.set(1.15, .85, 1); d.castShadow = true; body.add(d); for (let k = 0; k < 5; k++) { const rb = new T.Mesh(new T.TorusGeometry(.8 - k * .1, .045, 6, 22, Math.PI), mat(0x8a6a3e, .8)); rb.position.y = .05 + k * .02; rb.rotation.set(Math.PI / 2, 0, 0); rb.rotation.y = 0; rb.scale.set(1.15, 1, .85); body.add(rb); } }
    if (Tp === "C") { const d = new T.Mesh(new T.SphereGeometry(.9, 18, 12), mat(0xe9a0a0, .5)); d.scale.set(1.2, .55, 1); d.position.y = .3; d.castShadow = true; body.add(d); for (let k = 0; k < 7; k++) { const a = k / 7 * Math.PI * 2; const f = new T.Mesh(new T.CylinderGeometry(.05, .09, .6, 6), mat(0xd77f86, .5)); f.position.set(Math.cos(a) * .6, .55, Math.sin(a) * .5); f.rotation.z = Math.cos(a) * .4; f.rotation.x = Math.sin(a) * .4; body.add(f); } }
    scene.add(g); animals[Tp] = { g, body, s0: 1 };
    const sp = sprite(Tp, COL[Tp]); sp.position.set(g.position.x, g.position.y + 2.5, g.position.z); scene.add(sp);
  });
  function sprite(text, color) {
    const c = canv(128, 128, (g, w, h) => { g.fillStyle = "rgba(255,255,255,.95)"; g.beginPath(); g.arc(64, 64, 52, 0, Math.PI * 2); g.fill(); g.lineWidth = 8; g.strokeStyle = color; g.stroke(); g.fillStyle = "#1d2b25"; g.font = "800 66px sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, 64, 68); });
    const sp = new T.Sprite(new T.SpriteMaterial({ map: c, transparent: true, depthTest: false })); sp.scale.set(1.3, 1.3, 1); sp.renderOrder = 5; return sp;
  }
  /* sun disc and gentle evaporation wisps */
  const sunD = new T.Mesh(new T.SphereGeometry(1.6, 16, 12), new T.MeshBasicMaterial({ color: 0xffe9a8 })); sunD.position.set(-16, 14, -16); scene.add(sunD);
  const NW = 150, wg = new T.BufferGeometry(), wp = new Float32Array(NW * 3), wl = new Float32Array(NW), wt = [];
  for (let i = 0; i < NW; i++) { wp[i * 3 + 1] = -50; wl[i] = 0; wt.push(0); }
  wg.setAttribute("position", new T.BufferAttribute(wp, 3));
  const wisps = new T.Points(wg, new T.PointsMaterial({ color: 0xffffff, size: .22, transparent: true, opacity: .6, depthWrite: false })); wisps.frustumCulled = false; scene.add(wisps);
  /* far sea horizon band */
  const sea = new T.Mesh(new T.PlaneGeometry(120, 40), new T.MeshStandardMaterial({ color: C(0x2d86b4), roughness: .3 })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, -1.9, 38); scene.add(sea);

  /* camera rig */
  const rig = { th: .25, ph: 1.05, r: 18 }, want = { th: .25, ph: 1.05, r: 18 };
  const VIEWS = { wide: { th: .25, ph: 1.05, r: 18 }, close: { th: -.2, ph: .95, r: 10 }, side: { th: 1.25, ph: 1.2, r: 20 } };
  function view(n) { Object.assign(want, VIEWS[n] || VIEWS.wide); }
  let drag = null; cv.style.touchAction = "none";
  cv.addEventListener("pointerdown", e => { drag = { x: e.clientX, y: e.clientY }; try { cv.setPointerCapture(e.pointerId); } catch (_) {} });
  cv.addEventListener("pointermove", e => { if (!drag) return; want.th = Math.max(-1.5, Math.min(1.5, want.th - (e.clientX - drag.x) * .006)); want.ph = Math.max(.35, Math.min(1.4, want.ph - (e.clientY - drag.y) * .005)); drag = { x: e.clientX, y: e.clientY }; });
  cv.addEventListener("pointerup", () => { drag = null; }); cv.addEventListener("pointercancel", () => { drag = null; });
  cv.addEventListener("wheel", e => { e.preventDefault(); want.r = Math.max(8, Math.min(32, want.r + e.deltaY * .01)); }, { passive: false });
  cv.addEventListener("keydown", e => { const s = .12; if (e.key === "ArrowLeft") want.th -= s; else if (e.key === "ArrowRight") want.th += s; else if (e.key === "ArrowUp") want.ph = Math.max(.35, want.ph - s); else if (e.key === "ArrowDown") want.ph = Math.min(1.4, want.ph + s); else if (e.key === "+" || e.key === "=") want.r = Math.max(8, want.r - 1.5); else if (e.key === "-") want.r = Math.min(32, want.r + 1.5); else return; e.preventDefault(); });

  let punch = 0, tClock = 0, lastT = performance.now(), active = {};
  /* progress: tide level 0..1 (1 = high tide in), mass remaining per type (1 = full) */
  function setTide(p) { setLevel(2.4 - (1 - p) * 4.1); }
  function setMass(Tp, frac) { const a = animals[Tp]; if (!a) return; const s = .9 + .1 * frac; a.body.scale.set(1, s, 1); }
  function setActive(map) { active = map || {}; }
  function reset() { TYPES.forEach(t => setMass(t, 1)); setTide(1); active = {}; }
  const calm = () => document.documentElement.getAttribute("data-reduced-motion") === "on";
  let alive = true, ro = null;
  function resize() { const w = wrap.clientWidth || 640, h = wrap.clientHeight || 480; renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
  if (window.ResizeObserver) { ro = new ResizeObserver(resize); ro.observe(wrap); } resize();
  let spawnAcc = 0;
  function frame(now) {
    if (!alive) return; requestAnimationFrame(frame); const dt = Math.min(.05, (now - lastT) / 1000); lastT = now; tClock += dt;
    waterTex.offset.x -= dt * .06; sunD.position.y = 14 + Math.sin(tClock * .3) * .3;
    spawnAcc += dt;
    if (spawnAcc > .06 && !calm()) { spawnAcc = 0; TYPES.forEach(Tp => { const r = active[Tp]; if (!r) return; if (Math.random() < r * .35) { const i = wt.findIndex(l => l <= 0); if (i >= 0) { const a = animals[Tp].g; wt[i] = 1; wp[i * 3] = a.position.x + (Math.random() - .5) * 1.1; wp[i * 3 + 1] = a.position.y + .9; wp[i * 3 + 2] = a.position.z + (Math.random() - .5) * 1.1; } } }); }
    for (let i = 0; i < NW; i++) { if (wt[i] <= 0) { wp[i * 3 + 1] = -50; continue; } wt[i] -= dt * .5; wp[i * 3 + 1] += dt * .9; wp[i * 3] += Math.sin(tClock * 2 + i) * dt * .15; }
    wg.attributes.position.needsUpdate = true;
    ["th", "ph", "r"].forEach(k => { rig[k] += (want[k] - rig[k]) * Math.min(1, dt * 4); });
    const rr = rig.r - punch * 2; punch = Math.max(0, punch - dt * 2.2);
    cam.position.set(Math.sin(rig.th) * Math.sin(rig.ph) * rr, Math.cos(rig.ph) * rr + 1, Math.cos(rig.th) * Math.sin(rig.ph) * rr + 3.5); cam.lookAt(0, .6, 3.4);
    renderer.render(scene, cam);
  }
  requestAnimationFrame(frame);
  function dispose() { alive = false; ro && ro.disconnect(); try { renderer.dispose(); } catch (_) {} }
  return { setTide, setMass, setActive, reset, view, punch() { punch = 1; }, dispose, canvas: cv };
}

/* ---------- the simulation ---------- */
const simulation = {
  orient(host, sim) {
    const bits = [
      { t: L("What changes", "Qué cambia"), d: L("Air-exposure duration: 0, 2 or 4 model hours.", "Duración de la exposición al aire: 0, 2 o 4 horas del modelo.") },
      { t: L("What is measured", "Qué se mide"), d: L("Water loss as a percentage of initial mass, for three fictional animal types.", "Pérdida de agua como porcentaje de la masa inicial, para tres tipos de animal ficticios.") },
      { t: L("What stays the same", "Qué se mantiene"), d: L("Same starting mass, air temperature, humidity, wind and starting hydration. Each type keeps its own fixed water-loss rate.", "Misma masa inicial, temperatura del aire, humedad, viento e hidratación inicial. Cada tipo mantiene su propia tasa fija de pérdida de agua.") }
    ];
    host.innerHTML = `<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(9rem,1fr));gap:.6rem;background:linear-gradient(#bcd9ec,#f1f1e6);border:1px solid var(--line);border-radius:12px;padding:.6rem">${animalSVG("A", 150)}${animalSVG("B", 150)}${animalSVG("C", 150)}</div>
    <p class="q__hint" style="margin-top:.8rem">${L("Tap each card to reveal how the investigation is designed. The animals are fictional and nothing real is dried.", "Toca cada tarjeta para ver cómo está diseñada la investigación. Los animales son ficticios y no se seca nada real.")}</p><div class="sl-obs" id="sl-bits"></div>`;
    const grid = host.querySelector("#sl-bits");
    bits.forEach(b => { const c = document.createElement("div"); c.className = "sl-obs__card"; c.innerHTML = `<strong>${b.t}</strong>`; const btn = document.createElement("button"); btn.type = "button"; btn.className = "sl-obs__btn"; btn.textContent = L("Reveal", "Mostrar"); btn.addEventListener("click", () => { btn.textContent = b.d; btn.classList.add("is-done"); }); c.append(btn); grid.append(c); });
  },

  observation(host, sim) {
    host.innerHTML = `<p class="q__hint">${L("Look at the three fictional shore animals. Tap to notice details. Keep what you SEE separate from why you think it happens: you will explain later.", "Mira los tres animales ficticios de la orilla. Toca para fijarte en los detalles. Separa lo que VES de por qué crees que ocurre: lo explicarás después.")}</p><div class="sl-obs" id="sl-obsg"></div>`;
    const cards = {
      A: [L("The covering is smooth and dome-shaped with no gaps.", "La cubierta es lisa, en forma de cúpula y sin huecos."), L("It sits flat against the rock.", "Está pegada a la roca.")],
      B: [L("The covering has ridges and can close part of the way.", "La cubierta tiene crestas y se puede cerrar en parte."), L("Some of the body shows between the ridges.", "Se ve parte del cuerpo entre las crestas.")],
      C: [L("The body is soft and has no covering at all.", "El cuerpo es blando y no tiene ninguna cubierta."), L("Thin arms spread out from the body.", "Salen brazos finos del cuerpo.")]
    };
    const g = host.querySelector("#sl-obsg");
    TYPES.forEach(Tp => { const c = document.createElement("div"); c.className = "sl-obs__card"; c.innerHTML = `${animalSVG(Tp)}<strong>${tname(Tp)} (${L("fictional", "ficticio")})</strong>`;
      cards[Tp].forEach((n, i) => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-obs__btn"; b.textContent = L("Notice something #", "Fíjate en algo n.º ") + (i + 1); b.addEventListener("click", () => { if (b.classList.contains("is-done")) return; b.textContent = n; b.classList.add("is-done"); sim.mark && sim.mark("observed_animals"); }); c.append(b); });
      g.append(c); });
  },

  investigate(host, sim) {
    host.innerHTML = "";
    const st = sim.state; st.runs = st.runs || {}; if (!st.T) st.T = "A"; if (!st.J) st.J = 1; if (st.H == null) st.H = 2; st.xp = st.xp || 0; st.fin = st.fin || false;
    sim.setScienceMethod({ variables: {
      independent: L("Air-exposure duration (0, 2 or 4 model hours).", "Duración de la exposición al aire (0, 2 o 4 horas del modelo)."),
      dependent: L("Water loss as a percentage of initial mass.", "Pérdida de agua como porcentaje de la masa inicial."),
      controlled: L("Same initial mass, air temperature, humidity, wind and starting hydration. Three virtual individuals per type at each time. The model is deterministic: each type has a fixed rate, so identical settings give identical numbers.", "Misma masa inicial, temperatura del aire, humedad, viento e hidratación inicial. Tres individuos virtuales por tipo en cada tiempo. El modelo es determinista: cada tipo tiene una tasa fija, así que los mismos ajustes dan los mismos números.") } });
    const root = document.createElement("div"); root.className = "sl-lab"; host.append(root);
    const left = document.createElement("div"); left.className = "sl-stagecol";
    const stage = document.createElement("div"); stage.className = "sl-stage"; stage.style.background = "linear-gradient(#9ec9e8,#f1f1e6)";
    stage.innerHTML = `<div class="sl-hud"><span class="sl-chip" id="sl-month">${L("Ready", "Listo")}</span><span class="sl-chip sl-chip--warn">${L("MODEL DATA · synthetic", "DATOS DEL MODELO · sintéticos")}</span></div>`;
    left.append(stage);
    const viewRow = document.createElement("div"); viewRow.className = "sl-row"; left.append(viewRow);
    const meter = document.createElement("div"); meter.className = "panel stack"; meter.innerHTML = `<p class="eyebrow">${L("Mass meter: water lost (% of initial mass)", "Medidor de masa: agua perdida (% de la masa inicial)")}</p><div id="om-bars" style="display:grid;gap:.4rem"></div><div id="om-msg" class="sl-fb" aria-live="polite"></div>`;
    left.append(meter);
    const gcard = document.createElement("div"); gcard.className = "panel stack"; gcard.innerHTML = `<p class="eyebrow">${L("Your graph: mean water loss against time (lines), raw points faded", "Tu gráfico: pérdida media de agua según el tiempo (líneas), puntos individuales atenuados")}</p><div id="sl-graph"></div><div class="sl-legend" id="om-leg"></div><p class="sl-model">${L("Model data, not field measurements", "Datos del modelo, no mediciones de campo")}</p>`;
    left.append(gcard);
    const right = document.createElement("div"); right.className = "stack";
    root.append(left, right);
    const $ = id => host.querySelector("#" + id);

    const scene = makeScene(stage);
    if (scene) { [["wide", L("Wide view", "Vista amplia")], ["close", L("Close-up", "Primer plano")], ["side", L("Side-on (cross-section)", "De lado (sección)")]].forEach(([k, t]) => { const b = document.createElement("button"); b.type = "button"; b.className = "btn"; b.textContent = t; b.addEventListener("click", () => scene.view(k)); viewRow.append(b); }); }
    else { stage.insertAdjacentHTML("beforeend", `<div style="position:absolute;inset:0;display:grid;place-items:center;padding:1rem;text-align:center;color:#17324a;font-weight:700">${L("3D view is not available on this device. Use the controls and the mass meter: everything still works.", "La vista 3D no está disponible en este dispositivo. Usa los controles y el medidor de masa: todo sigue funcionando.")}</div>`); }

    /* controls */
    const ctl = document.createElement("div"); ctl.className = "panel stack";
    ctl.innerHTML = `<p class="eyebrow">${L("1 · Choose an animal type", "1 · Elige un tipo de animal")}</p><div class="sl-seg" id="om-type"></div>
      <p class="eyebrow">${L("2 · Choose an individual", "2 · Elige un individuo")}</p><div class="sl-seg" id="om-ind"></div>
      <p class="eyebrow">${L("3 · How long is the tide out?", "3 · ¿Cuánto tiempo está baja la marea?")}</p><div class="sl-seg" id="om-hrs"></div>
      <p class="eyebrow">${L("4 · Guess first: how much water will it lose?", "4 · Adivina primero: ¿cuánta agua perderá?")}</p>
      <label class="field__label" for="om-guess">${L("My guess", "Mi estimación")}: <b id="om-gv">10</b> %</label><input id="om-guess" type="range" min="0" max="40" step="1" value="10" style="width:100%;accent-color:var(--accent)">
      <button type="button" class="btn btn--signal" id="om-run">${L("5 · Tide goes out ▶ (this animal)", "5 · Baja la marea ▶ (este animal)")}</button>
      <button type="button" class="btn" id="om-all">${L("Run all three types together ▶", "Ejecutar los tres tipos juntos ▶")}</button>
      <div class="sl-fb" id="om-note" aria-live="polite"></div>`;
    right.append(ctl);
    const pg = document.createElement("div"); pg.className = "panel stack"; pg.innerHTML = `<p class="eyebrow">${L("Your runs (tap a box to set it up)", "Tus ejecuciones (toca una casilla para prepararla)")}</p><div class="sl-grid" id="om-grid"></div><p class="q__hint" id="om-prog"></p><div class="sl-row"><span class="sl-chip" id="om-xp" style="background:#23805F">XP 0</span></div>`;
    right.append(pg);

    const mk = (id, vals, key, label, sub) => { const w = $(id); w.innerHTML = ""; vals.forEach(v => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.dataset.v = v; b.innerHTML = `${label(v)}<small>${sub(v)}</small>`; b.addEventListener("click", () => { if (running) return; st[key] = v; sim.saveState(); sync(); }); w.append(b); }); };
    mk("om-type", TYPES, "T", v => tname(v), v => TDESC[v]());
    mk("om-ind", INDS, "J", v => `#${v}`, v => L("virtual animal", "animal virtual"));
    mk("om-hrs", HOURS, "H", v => `${v} h`, v => v === 0 ? L("baseline", "línea base") : L("model hours", "horas del modelo"));
    $("om-guess").addEventListener("input", e => { $("om-gv").textContent = e.target.value; });
    let running = false;
    const key = (T, j, h) => `${T}${j}-${h}`;
    const total = TYPES.length * INDS.length * HOURS.length;
    function sync() {
      host.querySelectorAll("#om-type .sl-opt").forEach(b => { b.setAttribute("aria-pressed", b.dataset.v === st.T); b.classList.toggle("is-done", HOURS.every(h => INDS.every(j => !!st.runs[key(b.dataset.v, j, h)]))); });
      host.querySelectorAll("#om-ind .sl-opt").forEach(b => b.setAttribute("aria-pressed", +b.dataset.v === st.J));
      host.querySelectorAll("#om-hrs .sl-opt").forEach(b => { b.setAttribute("aria-pressed", +b.dataset.v === st.H); b.classList.toggle("is-done", TYPES.every(T => INDS.every(j => !!st.runs[key(T, j, +b.dataset.v)]))); });
      const g = $("om-grid"); g.style.gridTemplateColumns = "auto repeat(3,1fr)"; g.innerHTML = `<span></span>${HOURS.map(h => `<strong style="text-align:center">${h} h</strong>`).join("")}`;
      TYPES.forEach(T => INDS.forEach(j => { g.insertAdjacentHTML("beforeend", `<strong style="color:${COL[T]}">${T}${j}</strong>`); HOURS.forEach(h => { const r = st.runs[key(T, j, h)]; const b = document.createElement("button"); b.type = "button"; b.className = "sl-cell" + (r ? " is-on" : ""); b.style.border = "0"; b.style.cursor = "pointer"; b.textContent = r ? fmt(r.loss) + "%" : "·"; b.setAttribute("aria-label", `${tname(T)} #${j}, ${h} h`); b.addEventListener("click", () => { if (running) return; st.T = T; st.J = j; st.H = h; sim.saveState(); sync(); }); g.append(b); }); }));
      const n = Object.keys(st.runs).length;
      $("om-prog").textContent = L(`Saved runs: ${n}/${total}. Aim for three individuals per type at every time, including 0 h.`, `Ejecuciones guardadas: ${n}/${total}. Intenta tres individuos por tipo en cada tiempo, incluido 0 h.`);
      $("om-xp").textContent = "XP " + st.xp;
      $("sl-graph").innerHTML = graphSVG(st.runs);
      $("om-leg").innerHTML = TYPES.map(T => `<span><i style="width:16px;height:4px;background:${COL[T]};display:inline-block"></i> ${tname(T)}</span>`).join("");
      if (!running) bars(st.last || null, 1);
    }
    function bars(res, t) {
      const rows = TYPES.map(T => { const v = res && res[T] != null ? res[T] * t : 0; return `<div style="display:grid;grid-template-columns:5.5rem 1fr 3.8rem;gap:.5rem;align-items:center"><span style="font-weight:800;color:${COL[T]}">${tname(T)}</span><div class="olp-bar" aria-hidden="true" style="height:16px;display:block"><i style="display:block;height:100%;width:${Math.min(100, v / 40 * 100)}%;background:${COL[T]}"></i></div><b>${fmt(v)} %</b></div>`; });
      $("om-bars").innerHTML = rows.join("");
    }
    function finishCheck() {
      if (Object.keys(st.runs).length >= total && !st.fin) { st.fin = true; sim.saveState();
        sim.unlock && sim.unlock({ key: "all-runs", lang: getLang(), title: L("Full comparison complete!", "¡Comparación completa!"), sub: L("27 runs: three types, three individuals, three times. Now read your graph, explain the pattern, or play Tide-Time Tactics.", "27 ejecuciones: tres tipos, tres individuos, tres tiempos. Ahora lee tu gráfico, explica el patrón o juega a Tácticas de marea."), go: L("Show me the bonus game", "Ver el juego extra"), later: L("Keep investigating", "Seguir investigando"), onGo: () => { const r = host.querySelector(".sl-tide"); r && r.scrollIntoView({ behavior: "smooth" }); } }); }
    }
    function run(types) {
      if (running) return; const j = st.J, h = st.H, guess = +$("om-guess").value; running = true;
      const res = {}; types.forEach(T => { res[T] = LOSS(T, j, h); });
      const b1 = $("om-run"), b2 = $("om-all"); b1.disabled = b2.disabled = true; $("om-note").textContent = ""; $("om-note").className = "sl-fb"; st.last = res;
      if (scene) { scene.view("wide"); scene.reset(); const act = {}; types.forEach(T => { act[T] = RATE[T] * MULT[j] / 8; }); scene.setActive(h > 0 ? act : {}); }
      const calm = document.documentElement.getAttribute("data-reduced-motion") === "on", DUR = h === 0 ? 1200 : (calm ? 2500 : 7000), t0 = Date.now();
      const iv = setInterval(() => {
        const t = Math.min(1, (Date.now() - t0) / DUR), tide = h === 0 ? 1 : Math.max(0, 1 - t / .25), exp = h === 0 ? 0 : Math.max(0, (t - .25) / .75) * h;
        if (scene) { scene.setTide(tide); types.forEach(T => scene.setMass(T, 1 - (res[T] * (h === 0 ? 0 : Math.max(0, (t - .25) / .75))) / 100 * 1)); }
        bars(res, h === 0 ? 0 : Math.max(0, (t - .25) / .75));
        $("sl-month").textContent = h === 0 ? L("High tide: no exposure", "Marea alta: sin exposición") : tide > 0 ? L("Tide going out...", "La marea baja...") : L("Exposed to air", "Expuesto al aire") + " " + fmt(exp) + " / " + h + " h";
        if (t >= 1) { clearInterval(iv); done(); }
      }, 60);
      function done() {
        running = false; b1.disabled = b2.disabled = false; scene && (scene.punch(), scene.setActive({})); $("sl-month").textContent = L("Tide cycle done", "Ciclo de marea terminado");
        const first = types[0], diff = Math.abs(guess - res[first]);
        $("om-note").className = "sl-fb ok"; $("om-note").style.color = "#0f5b43";
        $("om-note").textContent = `${diff <= 2 ? L("Great estimate!", "¡Gran estimación!") : diff <= 8 ? L("Close. Compare it with the mass meter.", "Cerca. Compárala con el medidor de masa.") : L("Surprising? Check the meter.", "¿Sorprendente? Mira el medidor.")} ${L("You guessed", "Estimaste")} ${guess} %, ${tname(first)} ${L("lost", "perdió")} ${fmt(res[first])} %. ${L("This is water loss, not a survival score.", "Esto es pérdida de agua, no una puntuación de supervivencia.")}`;
        let added = 0;
        types.forEach(T => { const k = key(T, j, h); if (st.runs[k]) return; st.runs[k] = { type: T, ind: j, hrs: h, loss: res[T] }; added++; sim.recordTrial({ type: T, ind: j, hrs: h, loss: res[T] }); });
        if (added) { st.xp += 15 * added + (diff <= 2 ? 10 : 0); sim.saveState(); sim.toast(L(`Saved ${added} run(s): individual #${j}, ${h} h.`, `Guardadas ${added} ejecuciones: individuo n.º ${j}, ${h} h.`), "correct"); }
        else sim.toast(L("Already saved: identical settings give identical results (not a new replicate). Try a different individual or time.", "Ya guardada: los mismos ajustes dan los mismos resultados (no es una réplica nueva). Prueba otro individuo u otro tiempo."), "info");
        sync(); finishCheck();
      }
    }
    $("om-run").addEventListener("click", () => run([st.T]));
    $("om-all").addEventListener("click", () => run(TYPES.slice()));
    sync(); if (scene) scene.reset();

    /* ----- bonus: Tide-Time Tactics ----- */
    const tide = document.createElement("section"); tide.className = "sl-rescue sl-tide"; host.append(tide);
    const D = st.tide = st.tide || { round: 0, score: 0, started: false };
    const TRAITS = { seal: L("Close a tight covering", "Cerrar una cubierta ajustada"), crev: L("Hide in a damp, shaded crevice", "Esconderse en una grieta húmeda y con sombra"), clus: L("Huddle close to neighbours", "Agruparse con las vecinas"), grip: L("Grip hard to the rock", "Agarrarse con fuerza a la roca") };
    const TK = Object.keys(TRAITS);
    const ITEMS = [
      { t: L("Hot, dry wind sweeps across the rock at low tide", "Un viento cálido y seco barre la roca con la marea baja"), a: "seal", h: L("A tight covering traps water inside and slows drying.", "Una cubierta ajustada atrapa agua dentro y frena la desecación.") },
      { t: L("Midday sun heats a bare rock face, with a crack nearby", "El sol de mediodía calienta una roca desnuda, con una grieta cerca"), a: "crev", h: L("A shaded, damp crevice keeps air cooler and wetter around the body.", "Una grieta húmeda y con sombra mantiene el aire más fresco y húmedo alrededor del cuerpo.") },
      { t: L("Many small animals share a flat rock in drying air", "Muchos animales pequeños comparten una roca plana con aire seco"), a: "clus", h: L("Huddling exposes less skin and keeps a little moisture between bodies.", "Agruparse deja menos piel expuesta y mantiene algo de humedad entre cuerpos.") },
      { t: L("A big wave could pull a loose animal off the shelf", "Una ola grande podría arrancar de la repisa a un animal suelto"), a: "grip", h: L("Gripping resists the pull of moving water; it does not stop drying.", "Agarrarse resiste el tirón del agua; no evita la desecación.") },
      { t: L("The air is dry and the animal has a hinged covering", "El aire es seco y el animal tiene una cubierta con bisagra"), a: "seal", h: L("Closing the hinge is a behaviour of one animal during one tide.", "Cerrar la bisagra es una conducta de un animal durante una marea.") },
      { t: L("A flat sunny rock has no cracks, but neighbours are touching", "Una roca plana y soleada no tiene grietas, pero las vecinas se tocan"), a: "clus", h: L("With no crevice, staying close together is the best option available.", "Sin grieta, mantenerse juntas es la mejor opción disponible.") }
    ];
    const R2 = [
      { q: L("A covering protects well in dry air. In which situation might it help LEAST?", "Una cubierta protege bien en aire seco. ¿En qué situación podría ayudar MENOS?"), o: [L("When the animal is already hidden in a cool, damp crevice", "Cuando el animal ya está escondido en una grieta fresca y húmeda"), L("When the rock is baking in strong sunshine all afternoon", "Cuando la roca se achicharra al sol fuerte toda la tarde"), L("When a hot wind blows steadily across the whole shore", "Cuando un viento cálido sopla sin parar por toda la costa")], a: 0, h: L("Best protection depends on conditions: shelter already lowers the drying a covering must stop.", "La mejor protección depende de las condiciones: el refugio ya reduce la desecación que la cubierta debe frenar.") },
      { q: L("Which statement about protective traits is best supported?", "¿Qué afirmación sobre los rasgos protectores está mejor respaldada?"), o: [L("One trait is always the best protection, whatever the conditions are", "Un rasgo es siempre la mejor protección, sean cuales sean las condiciones"), L("Which trait protects best depends on the conditions the animal meets", "Qué rasgo protege mejor depende de las condiciones que encuentra el animal"), L("Protection never changes how quickly an animal loses water", "La protección nunca cambia la rapidez con que un animal pierde agua")], a: 1, h: L("Real shores vary with waves, shade, humidity and species, so no single answer fits.", "Las costas reales varían con olas, sombra, humedad y especies, así que no hay una sola respuesta.") }
    ];
    function renderTide() {
      tide.innerHTML = `<p class="eyebrow" style="color:#bfe6ff">${L("Bonus · optional · 3-5 minutes", "Extra · opcional · 3-5 minutos")}</p><h3>${L("Tide-Time Tactics", "Tácticas de marea")}</h3>`;
      if (!D.started) { tide.insertAdjacentHTML("beforeend", `<p>${L("Match a protective trait to each shore challenge, then decide when protection depends on conditions. No timer, no lives, and no animal is ever harmed.", "Empareja un rasgo protector con cada reto de la costa y decide cuándo la protección depende de las condiciones. Sin reloj, sin vidas y ningún animal sufre daño.")}</p>`); const b = document.createElement("button"); b.type = "button"; b.className = "btn btn--signal"; b.textContent = L("Play", "Jugar"); b.addEventListener("click", () => { D.started = true; sim.saveState(); renderTide(); }); tide.append(b); return; }
      if (D.round > 1) { tide.insertAdjacentHTML("beforeend", `<p><strong>${L("Well matched!", "¡Bien emparejado!")}</strong> ${L("Score", "Puntos")} ${D.score}/10. ${L("Remember: the best protection depends on the conditions.", "Recuerda: la mejor protección depende de las condiciones.")}</p>`); const b = document.createElement("button"); b.type = "button"; b.className = "btn"; b.textContent = L("Play again", "Jugar otra vez"); b.addEventListener("click", () => { D.round = 0; D.score = 0; sim.saveState(); renderTide(); }); tide.append(b); return; }
      const box = document.createElement("div"); box.className = "sl-rq"; tide.append(box);
      const fb = document.createElement("div"); fb.className = "sl-fb";
      if (D.round === 0) {
        box.innerHTML = `<strong>${L("Round 1: which trait helps most with each challenge?", "Ronda 1: ¿qué rasgo ayuda más con cada reto?")}</strong>`; let remaining = ITEMS.length;
        ITEMS.forEach(it => { const row = document.createElement("div"); row.style.cssText = "display:grid;gap:.4rem;background:rgba(255,255,255,.08);border-radius:10px;padding:.5rem"; row.innerHTML = `<span>${it.t}</span>`; const o = document.createElement("div"); o.className = "sl-row";
          TK.forEach(k => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.style.minWidth = "8rem"; b.textContent = TRAITS[k]; b.addEventListener("click", () => { if (row.dataset.done) return; if (k === it.a) { row.dataset.done = 1; b.style.background = "#c6f3d6"; D.score++; remaining--; fb.className = "sl-fb ok"; fb.textContent = "✓ " + it.h; if (!remaining) { D.round = 1; sim.saveState(); setTimeout(renderTide, 900); } } else { b.disabled = true; b.style.opacity = .5; fb.className = "sl-fb no"; fb.textContent = L("Not quite. Think about this challenge and try another trait.", "Casi. Piensa en este reto y prueba otro rasgo."); } }); o.append(b); });
          row.append(o); box.append(row); });
      } else {
        box.innerHTML = `<strong>${L("Round 2: when does protection depend on conditions?", "Ronda 2: ¿cuándo depende la protección de las condiciones?")}</strong>`; let right = 0;
        R2.forEach(r => { const wrap2 = document.createElement("div"); wrap2.style.cssText = "display:grid;gap:.4rem;margin-top:.6rem"; wrap2.innerHTML = `<span>${r.q}</span>`; r.o.forEach((t, i) => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.style.cssText = "width:100%;text-align:left"; b.textContent = t; b.addEventListener("click", () => { if (wrap2.dataset.done) return; if (i === r.a) { wrap2.dataset.done = 1; b.style.background = "#c6f3d6"; D.score += 2; right++; fb.className = "sl-fb ok"; fb.textContent = "✓ " + r.h; if (right === R2.length) { D.round = 2; sim.saveState(); setTimeout(renderTide, 1100); } } else { b.disabled = true; b.style.opacity = .5; fb.className = "sl-fb no"; fb.textContent = L("Not this one. Look for the option that depends on conditions.", "Esta no. Busca la opción que depende de las condiciones."); } }); wrap2.append(b); }); box.append(wrap2); });
      }
      box.append(fb);
    }
    renderTide();

    /* Second bonus option: Mystery Game (shared game kit) with its own bonus questions */
    tide.after(mysteryCard({ lang: getLang(), questions: [
      { q: L("What is the intertidal zone?", "¿Qué es la zona intermareal?"), options: [L("The shore between high and low tide", "La orilla entre la marea alta y la baja"), L("The deepest part of the ocean floor", "La parte más profunda del fondo oceánico"), L("The air high above a beach", "El aire muy por encima de una playa")], answer: 0, hook: L("Animals here are covered by water, then exposed to air, every tide.", "Los animales aquí quedan cubiertos por agua y luego expuestos al aire en cada marea.") },
      { q: L("In the model, what does the mass meter show?", "En el modelo, ¿qué muestra el medidor de masa?"), options: [L("Water lost as a percentage of initial mass", "El agua perdida como porcentaje de la masa inicial"), L("The chance an animal will survive", "La probabilidad de que un animal sobreviva"), L("How fast the tide is rising", "Qué tan rápido sube la marea")], answer: 0, hook: L("Water loss is not a direct survival score.", "La pérdida de agua no es una puntuación directa de supervivencia.") },
      { q: L("At 0 hours of exposure, what is every type's water loss?", "Con 0 horas de exposición, ¿cuál es la pérdida de agua de cada tipo?"), options: [L("0%, because there is no time to lose water", "0 %, porque no hay tiempo para perder agua"), L("Different for each type", "Distinta para cada tipo"), L("100%, because the tide is out", "100 %, porque la marea está baja")], answer: 0, hook: L("Time zero is the baseline: no difference exists yet.", "El tiempo cero es la línea base: aún no hay diferencia.") },
      { q: L("Why run three individuals of each type?", "¿Por qué ejecutar tres individuos de cada tipo?"), options: [L("To see how much individuals vary and to take a mean", "Para ver cuánto varían los individuos y calcular una media"), L("Because the model needs three to start", "Porque el modelo necesita tres para empezar"), L("To make the graph look busier", "Para que el gráfico se vea más lleno")], answer: 0, hook: L("More than one individual makes a mean more trustworthy.", "Más de un individuo hace la media más fiable.") },
      { q: L("An animal closes its covering at low tide. This is...", "Un animal cierra su cubierta con la marea baja. Esto es..."), options: [L("A behaviour of one individual", "Una conducta de un individuo"), L("A trait evolving in one tide", "Un rasgo que evoluciona en una marea"), L("A change in the whole population", "Un cambio en toda la población")], answer: 0, hook: L("Populations change over generations, not during one low tide.", "Las poblaciones cambian a lo largo de generaciones, no en una marea baja.") },
      { q: L("Which omitted factor could change the order of the types in nature?", "¿Qué factor omitido podría cambiar el orden de los tipos en la naturaleza?"), options: [L("Shade, waves, humidity or shelter", "Sombra, olas, humedad o refugio"), L("The colour of the graph lines", "El color de las líneas del gráfico"), L("The name of the animal", "El nombre del animal")], answer: 0, hook: L("Real shores vary far more than a simple model does.", "Las costas reales varían mucho más que un modelo simple.") },
      { type: "order", topic: L("Mean loss at 4 h, smallest to largest", "Pérdida media a las 4 h, de menor a mayor"), q: L("Which comes {pos}?", "¿Cuál es el {pos}?"), pos: "first", items: [L("Type A (8%)", "Tipo A (8 %)"), L("Type B (20%)", "Tipo B (20 %)"), L("Type C (32%)", "Tipo C (32 %)")], hook: L("Higher rate means larger loss at the same time.", "Una tasa mayor significa mayor pérdida en el mismo tiempo.") },
      { type: "match", topic: L("Shore words", "Palabras de la costa"), q: L("Which meaning matches {a}?", "¿Qué significado corresponde a {a}?"), pairs: [[L("Adaptation", "Adaptación"), L("A feature that helps survival in a habitat", "Un rasgo que ayuda a sobrevivir en un hábitat")], [L("Exposure", "Exposición"), L("Time spent in air at low tide", "Tiempo en el aire con la marea baja")], [L("Baseline", "Línea base"), L("The starting measurement at time zero", "La medición inicial en el tiempo cero")], [L("Rate", "Tasa"), L("Change per unit of time", "Cambio por unidad de tiempo")]], hook: L("Exact words make clear science.", "Las palabras exactas hacen una ciencia clara.") }
    ], onFinish(r) { sim.toast(L(`Mystery game complete - score ${r.score}, ${r.accuracy}% accuracy.`, `Juego sorpresa completo - puntaje ${r.score}, ${r.accuracy}% de acierto.`), "info"); } }));
  }
};

mountActivity({ simulation }).catch(e => {
  console.error("Activity failed to start:", e);
  const r = document.getElementById("lab-root");
  if (r) r.innerHTML = '<p class="nav-empty">Something went wrong. Please refresh.</p>';
});

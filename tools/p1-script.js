import { mountActivity } from "../../../../../engine/engine.js?v=31";
import { getLang } from "../../../../../engine/i18n.js?v=10";
import "../../../../../engine/weather.js?v=1";
import { mysteryCard } from "../../../../../engine/game/mystery.js?v=26";

const L = (en, es) => getLang() === "es" ? es : en;
const USES = [10, 25, 50], WASH = [0.1, 0.2, 0.4];
const CD = "#C9453B", CR = "#2f6f8f";
const fx = v => Math.round(v * 100) / 100;
const DISP = u => u, REUSE = (u, w) => fx(20 + w * u), CROSS = w => fx(20 / (1 - w));
const fmt = v => (Math.round(v * 10) / 10).toString();
const UNIT = () => L("illustrative impact units", "unidades de impacto ilustrativas");
const WCOL = { 0.1: "#2a8f6f", 0.2: "#2f6f8f", 0.4: "#6a4aa5" };
const WDASH = { 0.1: "6 4", 0.2: "0", 0.4: "2 4" };

/* ---------- SVG helpers ---------- */
function cupSVG(w = 110) { return `<svg viewBox="0 0 100 100" width="${w}" role="img" aria-label="${L("A disposable cup: used once, then thrown away", "Un vaso desechable: se usa una vez y se tira")}"><path d="M26 22h48l-6 66H32z" fill="#f4f1ea" stroke="#9b9486" stroke-width="3"/><path d="M28 40h44" stroke="#C9453B" stroke-width="8"/><rect x="22" y="16" width="56" height="8" rx="3" fill="#e4dfd2" stroke="#9b9486" stroke-width="2"/></svg>`; }
function bottleSVG(w = 110) { return `<svg viewBox="0 0 100 100" width="${w}" role="img" aria-label="${L("A reusable bottle: made once, washed and used many times", "Una botella reutilizable: se fabrica una vez y se lava y usa muchas veces")}"><rect x="38" y="8" width="24" height="14" rx="4" fill="#44505c"/><path d="M34 22h32v10q8 6 8 18v38q0 6-6 6H32q-6 0-6-6V50q0-12 8-18z" fill="#4aa3c9" stroke="#2f6f8f" stroke-width="3"/><path d="M34 54h32" stroke="#fff" stroke-width="4" opacity=".6"/></svg>`; }
function washSVG(w = 110) { return `<svg viewBox="0 0 100 100" width="${w}" role="img" aria-label="${L("Washing the reusable bottle between uses", "Lavar la botella reutilizable entre usos")}"><path d="M14 54h72l-8 32H22z" fill="#b8dff0" stroke="#2f6f8f" stroke-width="3"/><path d="M28 44q8-14 0-24M50 44q8-14 0-30M70 44q8-14 0-24" stroke="#2f6f8f" stroke-width="4" fill="none" stroke-linecap="round"/></svg>`; }

/* ---------- graph: cumulative impact vs uses ---------- */
function graphSVG(runs, cursor, W0) {
  const W = 440, Hh = 280, m = { l: 48, r: 14, t: 18, b: 44 };
  const x = u => m.l + u / 60 * (W - m.l - m.r), y = v => Hh - m.b - v / 60 * (Hh - m.t - m.b);
  let s = `<svg class="sl-graph" viewBox="0 0 ${W} ${Hh}" role="img" aria-label="${L("Cumulative impact against number of uses, disposable and reusable", "Impacto acumulado según el número de usos, desechable y reutilizable")}">`;
  for (let v = 0; v <= 60; v += 20) s += `<line x1="${m.l}" x2="${W - m.r}" y1="${y(v)}" y2="${y(v)}" stroke="#23282d22"/><text x="${m.l - 6}" y="${y(v) + 4}" text-anchor="end" font-size="11" fill="#48515a">${v}</text>`;
  [0, 10, 20, 30, 40, 50, 60].forEach(u => s += `<text x="${x(u)}" y="${Hh - m.b + 16}" text-anchor="middle" font-size="11" fill="#48515a">${u}</text>`);
  s += `<text x="${(m.l + W - m.r) / 2}" y="${Hh - 6}" text-anchor="middle" font-size="12" font-weight="700" fill="#23282d">${L("Number of uses (servings)", "Número de usos (raciones)")}</text>`;
  s += `<text transform="translate(12 ${(m.t + Hh - m.b) / 2}) rotate(-90)" text-anchor="middle" font-size="12" font-weight="700" fill="#23282d">${L("Cumulative impact (units)", "Impacto acumulado (unidades)")}</text>`;
  s += `<line x1="${x(0)}" y1="${y(0)}" x2="${x(60)}" y2="${y(60)}" stroke="${CD}" stroke-width="3"/>`;
  const list = Object.values(runs), ws = WASH.filter(w => list.some(r => r.wash === w)); if (!ws.includes(W0)) ws.push(W0);
  ws.forEach(w => { const c = WCOL[w]; s += `<line x1="${x(0)}" y1="${y(20)}" x2="${x(60)}" y2="${y(REUSE(60, w))}" stroke="${c}" stroke-width="2.5" stroke-dasharray="${WDASH[w]}"/>`;
    if (list.some(r => r.wash === w)) { const cu = CROSS(w); s += `<circle cx="${x(cu)}" cy="${y(cu)}" r="6" fill="#fff" stroke="${c}" stroke-width="3"/><text x="${x(cu) + 8}" y="${y(cu) + 16}" font-size="11" font-weight="800" fill="${c}">${fmt(cu)}</text>`; } });
  list.forEach(r => { s += `<circle cx="${x(r.uses)}" cy="${y(r.disp)}" r="4.5" fill="${CD}" stroke="#fff" stroke-width="1.5"/><rect x="${x(r.uses) - 4}" y="${y(r.reuse) - 4}" width="8" height="8" fill="${WCOL[r.wash]}" stroke="#fff" stroke-width="1.5"/>`; });
  if (cursor != null) s += `<line x1="${x(cursor)}" x2="${x(cursor)}" y1="${m.t}" y2="${Hh - m.b}" stroke="#23282d" stroke-width="1.5" stroke-dasharray="3 3"/>`;
  if (!list.length) s += `<text x="${W / 2}" y="${Hh / 3}" text-anchor="middle" font-size="12" fill="#727b84">${L("Saved runs appear as points", "Las ejecuciones guardadas aparecen como puntos")}</text>`;
  return s + `</svg>`;
}

/* ---------- 3D scene ---------- */
function makeScene(wrap) {
  if (!window.THREE) return null;
  const T = window.THREE; const C = h => new T.Color(h).convertSRGBToLinear();
  let renderer;
  try { renderer = new T.WebGLRenderer({ antialias: true }); } catch (e) { return null; }
  renderer.outputEncoding = T.sRGBEncoding; renderer.toneMapping = T.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = T.PCFSoftShadowMap; renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  const cv = renderer.domElement; cv.tabIndex = 0; cv.setAttribute("aria-label", L("3D comparison of a disposable and a reusable container. Drag or use arrow keys to look around.", "Comparación 3D de un envase desechable y uno reutilizable. Arrastra o usa las flechas para mirar."));
  wrap.prepend(cv);
  const scene = new T.Scene(); scene.fog = new T.Fog(C(0xe6eef2), 36, 90);
  const rnd = (() => { let a = 5; return () => { a = (a * 16807) % 2147483647; return a / 2147483647; }; })();
  const canv = (w, h, fn) => { const c = document.createElement("canvas"); c.width = w; c.height = h; fn(c.getContext("2d"), w, h); const t = new T.CanvasTexture(c); t.encoding = T.sRGBEncoding; return t; };
  scene.background = canv(4, 256, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#7aaed6"); gr.addColorStop(.7, "#dbe9f1"); gr.addColorStop(1, "#f1f1e6"); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const cam = new T.PerspectiveCamera(42, 4 / 3, .1, 160);
  scene.add(new T.HemisphereLight(0xdcecff, 0x8a8a7a, .9));
  const sun = new T.DirectionalLight(0xfff1d6, 1.0); sun.position.set(-6, 16, 10); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -16, right: 16, top: 14, bottom: -14, near: 1, far: 60 }); scene.add(sun);
  const floorTex = canv(256, 256, (g, w, h) => { g.fillStyle = "#e9e6dc"; g.fillRect(0, 0, w, h); g.strokeStyle = "#cfcabb"; g.lineWidth = 2; for (let i = 0; i <= 8; i++) { g.beginPath(); g.moveTo(i * 32, 0); g.lineTo(i * 32, h); g.moveTo(0, i * 32); g.lineTo(w, i * 32); g.stroke(); } });
  floorTex.wrapS = floorTex.wrapT = T.RepeatWrapping; floorTex.repeat.set(5, 4);
  const floor = new T.Mesh(new T.PlaneGeometry(50, 40), new T.MeshStandardMaterial({ map: floorTex, roughness: .9 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  const std = (hex, r = .6) => new T.MeshStandardMaterial({ color: C(hex), roughness: r });
  /* two lanes: disposable (left, z -3) and reusable (right, z +3) */
  const lane = (z, hex) => { const m = new T.Mesh(new T.BoxGeometry(24, .12, 4), std(hex, .8)); m.position.set(0, .06, z); m.receiveShadow = true; scene.add(m); };
  lane(-3.6, 0xf3d9d4); lane(3.6, 0xd5e6ee);
  /* life-cycle stage markers: make, use, wash */
  function sprite(text, color) {
    const c = canv(256, 96, (g, w, h) => { g.fillStyle = "rgba(255,255,255,.95)"; g.beginPath(); g.roundRect ? g.roundRect(4, 8, w - 8, h - 16, 18) : g.rect(4, 8, w - 8, h - 16); g.fill(); g.lineWidth = 5; g.strokeStyle = color; g.stroke(); g.fillStyle = "#1d2b25"; g.font = "800 34px sans-serif"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, w / 2, h / 2 + 2, w - 24); });
    const sp = new T.Sprite(new T.SpriteMaterial({ map: c, transparent: true, depthTest: false })); sp.scale.set(3, 1.1, 1); sp.renderOrder = 5; return sp;
  }
  [[-9, L("MAKE", "FABRICAR")], [-1.5, L("USE", "USAR")], [6, L("WASH / BIN", "LAVAR / TIRAR")]].forEach(([x, t]) => { [[-3.6, CD], [3.6, CR]].forEach(([z, col]) => { const s = sprite(t, col); s.position.set(x, 3.4, z); scene.add(s); }); });
  const tl1 = sprite(L("DISPOSABLE", "DESECHABLE"), CD); tl1.position.set(-12, 5.2, -3.6); scene.add(tl1);
  const tl2 = sprite(L("REUSABLE", "REUTILIZABLE"), CR); tl2.position.set(-12, 5.2, 3.6); scene.add(tl2);
  /* disposable cups pile (grid by use) */
  const cupGeo = new T.CylinderGeometry(.34, .24, .6, 14), cupMat = std(0xf4f1ea, .5), stripe = std(0xC9453B, .6);
  const cups = []; for (let i = 0; i < 60; i++) { const g = new T.Group(); const c1 = new T.Mesh(cupGeo, cupMat); c1.castShadow = true; g.add(c1); const s1 = new T.Mesh(new T.CylinderGeometry(.325, .3, .16, 14), stripe); s1.position.y = .06; g.add(s1); const col = i % 12, row = (i / 12) | 0; g.position.set(-1 + col * .8, .42, -4.9 + row * .0 - (row * .1)); g.position.z = -4.8 + row * .55 + (col % 2) * .0; g.visible = false; scene.add(g); cups.push(g); }
  /* reusable bottle + production block */
  const bottle = new T.Group();
  const bb = new T.Mesh(new T.CylinderGeometry(.5, .5, 1.5, 20), new T.MeshPhysicalMaterial({ color: C(0x4aa3c9), roughness: .2, clearcoat: .6 })); bb.position.y = .85; bb.castShadow = true; bottle.add(bb);
  const cap = new T.Mesh(new T.CylinderGeometry(.3, .3, .3, 16), std(0x44505c)); cap.position.y = 1.75; bottle.add(cap);
  bottle.position.set(-1, .1, 3.2); scene.add(bottle);
  /* production block: 20 unit cubes in a 5x4 slab */
  const prod = new T.Group(); const uc = new T.BoxGeometry(.34, .34, .34), um = std(0x7b8794, .7);
  for (let i = 0; i < 20; i++) { const m = new T.Mesh(uc, um); m.position.set((i % 5) * .38, .2, ((i / 5) | 0) * .38); m.castShadow = true; prod.add(m); } prod.position.set(-9.8, 0, 2.7); scene.add(prod);
  /* wash cubes for the reusable lane (spawn as uses pass) */
  const wm = std(0x4aa3c9, .5), washCubes = []; for (let i = 0; i < 60; i++) { const m = new T.Mesh(new T.BoxGeometry(.2, .2, .2), wm); m.visible = false; m.castShadow = true; m.position.set(5 + (i % 12) * .34, .22, 3 + ((i / 12) | 0) * .34); scene.add(m); washCubes.push(m); }
  /* cumulative towers (glass tubes with fill) */
  const tube = (x, z, hex) => { const g = new T.Group(); g.position.set(x, 0, z);
    const glass = new T.Mesh(new T.CylinderGeometry(.9, .9, 6.4, 20, 1, true), new T.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: .16, side: T.DoubleSide, roughness: .05 })); glass.position.y = 3.3; g.add(glass);
    const fill = new T.Mesh(new T.CylinderGeometry(.8, .8, 1, 20), new T.MeshStandardMaterial({ color: C(hex), roughness: .3, transparent: true, opacity: .9 })); fill.scale.y = .001; fill.position.y = .12; g.add(fill); scene.add(g); return { g, fill }; };
  const tD = tube(10, -3.6, CD), tR = tube(10, 3.6, CR);
  const setTower = (t, v) => { const h = Math.max(.001, v / 60 * 6.2); t.fill.scale.y = h; t.fill.position.y = .12 + h / 2; };
  /* dust motes for idle motion */
  const NM = 90, mg = new T.BufferGeometry(), mp = new Float32Array(NM * 3); for (let i = 0; i < NM; i++) { mp[i * 3] = (rnd() - .5) * 26; mp[i * 3 + 1] = rnd() * 7; mp[i * 3 + 2] = (rnd() - .5) * 12; }
  mg.setAttribute("position", new T.BufferAttribute(mp, 3)); const motes = new T.Points(mg, new T.PointsMaterial({ color: 0xffffff, size: .09, transparent: true, opacity: .6, depthWrite: false })); scene.add(motes);

  const rig = { th: .15, ph: 1.05, r: 22 }, want = { th: .15, ph: 1.05, r: 22 };
  const VIEWS = { wide: { th: .15, ph: 1.05, r: 22 }, close: { th: -.4, ph: .95, r: 13 }, top: { th: 0, ph: .4, r: 24 } };
  function view(n) { Object.assign(want, VIEWS[n] || VIEWS.wide); }
  let drag = null; cv.style.touchAction = "none";
  cv.addEventListener("pointerdown", e => { drag = { x: e.clientX, y: e.clientY }; try { cv.setPointerCapture(e.pointerId); } catch (_) {} });
  cv.addEventListener("pointermove", e => { if (!drag) return; want.th = Math.max(-1.4, Math.min(1.4, want.th - (e.clientX - drag.x) * .006)); want.ph = Math.max(.35, Math.min(1.4, want.ph - (e.clientY - drag.y) * .005)); drag = { x: e.clientX, y: e.clientY }; });
  cv.addEventListener("pointerup", () => { drag = null; }); cv.addEventListener("pointercancel", () => { drag = null; });
  cv.addEventListener("wheel", e => { e.preventDefault(); want.r = Math.max(9, Math.min(34, want.r + e.deltaY * .01)); }, { passive: false });
  cv.addEventListener("keydown", e => { const s = .12; if (e.key === "ArrowLeft") want.th -= s; else if (e.key === "ArrowRight") want.th += s; else if (e.key === "ArrowUp") want.ph = Math.max(.35, want.ph - s); else if (e.key === "ArrowDown") want.ph = Math.min(1.4, want.ph + s); else if (e.key === "+" || e.key === "=") want.r = Math.max(9, want.r - 1.5); else if (e.key === "-") want.r = Math.min(34, want.r + 1.5); else return; e.preventDefault(); });

  let punch = 0, tClock = 0, lastT = performance.now();
  /* show state at "n uses" with wash cost w */
  function setUses(n, w) { const k = Math.floor(n); cups.forEach((c, i) => { c.visible = i < k; }); washCubes.forEach((c, i) => { c.visible = i < k; c.scale.setScalar(Math.max(.3, w / .2)); });
    setTower(tD, DISP(n)); setTower(tR, 20 + w * n); prod.visible = true; }
  function reset() { setUses(0, .2); }
  const calm = () => document.documentElement.getAttribute("data-reduced-motion") === "on";
  let alive = true, ro = null;
  function resize() { const w = wrap.clientWidth || 640, h = wrap.clientHeight || 480; renderer.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
  if (window.ResizeObserver) { ro = new ResizeObserver(resize); ro.observe(wrap); } resize(); reset();
  function frame(now) {
    if (!alive) return; requestAnimationFrame(frame); const dt = Math.min(.05, (now - lastT) / 1000); lastT = now; tClock += dt;
    if (!calm()) { bottle.rotation.y += dt * .5; motes.rotation.y += dt * .02; }
    ["th", "ph", "r"].forEach(k => { rig[k] += (want[k] - rig[k]) * Math.min(1, dt * 4); });
    const rr = rig.r - punch * 2; punch = Math.max(0, punch - dt * 2.2);
    cam.position.set(Math.sin(rig.th) * Math.sin(rig.ph) * rr + 1, Math.cos(rig.ph) * rr + 1, Math.cos(rig.th) * Math.sin(rig.ph) * rr + 1); cam.lookAt(0, 1.8, 0);
    renderer.render(scene, cam);
  }
  requestAnimationFrame(frame);
  function dispose() { alive = false; ro && ro.disconnect(); try { renderer.dispose(); } catch (_) {} }
  return { setUses, reset, view, punch() { punch = 1; }, dispose, canvas: cv };
}

/* ---------- the simulation ---------- */
const simulation = {
  orient(host, sim) {
    const bits = [
      { t: L("What changes", "Qué cambia"), d: L("Number of identical serving uses: compare 10, 25 and 50 (the graph shows 1 to 60).", "Número de usos idénticos: compara 10, 25 y 50 (el gráfico muestra de 1 a 60).") },
      { t: L("What is measured", "Qué se mide"), d: L("Cumulative illustrative impact units for the same number of servings.", "Unidades de impacto ilustrativas acumuladas para el mismo número de raciones.") },
      { t: L("What stays the same", "Qué se mantiene"), d: L("Same serving size, no lost container, no replacement. Disposable: 1 unit per serving. Reusable: 20 units to make, plus washing (0.2 units per use in the core test).", "Mismo tamaño de ración, sin envase perdido ni reemplazo. Desechable: 1 unidad por ración. Reutilizable: 20 unidades para fabricarlo, más el lavado (0,2 unidades por uso en la prueba principal).") }
    ];
    host.innerHTML = `<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(9rem,1fr));gap:.6rem;background:linear-gradient(#dbe9f1,#f1f1e6);border:1px solid var(--line);border-radius:12px;padding:.6rem">${cupSVG(120)}${bottleSVG(120)}${washSVG(120)}</div>
    <p class="q__hint" style="margin-top:.8rem">${L("Tap each card to reveal how the investigation is designed. The units are invented for teaching: they are not kg of CO2, litres or money.", "Toca cada tarjeta para ver cómo está diseñada la investigación. Las unidades están inventadas para enseñar: no son kg de CO2, litros ni dinero.")}</p><div class="sl-obs" id="sl-bits"></div>`;
    const grid = host.querySelector("#sl-bits");
    bits.forEach(b => { const c = document.createElement("div"); c.className = "sl-obs__card"; c.innerHTML = `<strong>${b.t}</strong>`; const btn = document.createElement("button"); btn.type = "button"; btn.className = "sl-obs__btn"; btn.textContent = L("Reveal", "Mostrar"); btn.addEventListener("click", () => { btn.textContent = b.d; btn.classList.add("is-done"); }); c.append(btn); grid.append(c); });
  },

  observation(host, sim) {
    host.innerHTML = `<p class="q__hint">${L("Look at the disposable cup, the reusable bottle and the washing step. Tap to notice details. Keep what you SEE separate from why you think it happens: you will explain later.", "Mira el vaso desechable, la botella reutilizable y el paso de lavado. Toca para fijarte en los detalles. Separa lo que VES de por qué crees que ocurre: lo explicarás después.")}</p><div class="sl-obs" id="sl-obsg"></div>`;
    const cards = [
      { svg: cupSVG(), name: L("Disposable cup", "Vaso desechable"), notes: [L("The cup is thin and light.", "El vaso es fino y ligero."), L("After one use it goes in the bin.", "Después de un uso va a la basura.")] },
      { svg: bottleSVG(), name: L("Reusable bottle", "Botella reutilizable"), notes: [L("The bottle is thick and heavy.", "La botella es gruesa y pesada."), L("It has a lid and is built to last.", "Tiene tapa y está hecha para durar.")] },
      { svg: washSVG(), name: L("Washing step", "Paso de lavado"), notes: [L("The bottle must be washed between uses.", "La botella hay que lavarla entre usos."), L("Washing adds a small extra step each time.", "Lavar añade un pequeño paso extra cada vez.")] }
    ];
    const g = host.querySelector("#sl-obsg");
    cards.forEach(cd => { const c = document.createElement("div"); c.className = "sl-obs__card"; c.innerHTML = `${cd.svg}<strong>${cd.name}</strong>`;
      cd.notes.forEach((n, i) => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-obs__btn"; b.textContent = L("Notice something #", "Fíjate en algo n.º ") + (i + 1); b.addEventListener("click", () => { if (b.classList.contains("is-done")) return; b.textContent = n; b.classList.add("is-done"); sim.mark && sim.mark("observed_containers"); }); c.append(b); });
      g.append(c); });
  },

  investigate(host, sim) {
    host.innerHTML = "";
    const st = sim.state; st.runs = st.runs || {}; if (st.U == null) st.U = 25; if (st.W == null) st.W = .2; st.xp = st.xp || 0; st.fin = st.fin || false; if (st.cur == null) st.cur = 25;
    sim.setScienceMethod({ variables: {
      independent: L("Number of uses (10, 25 or 50 servings).", "Número de usos (10, 25 o 50 raciones)."),
      dependent: L("Cumulative impact in illustrative impact units, for the disposable and the reusable container.", "Impacto acumulado en unidades de impacto ilustrativas, para el envase desechable y el reutilizable."),
      controlled: L("Same serving size, no lost container, no replacement, disposable 1 unit per serving, reusable 20 units to make. Washing cost 0.2 per use in the core comparison; 0.1 and 0.4 are a separate sensitivity comparison. The model is deterministic, so repeat runs are checks, not replicates.", "Mismo tamaño de ración, sin envase perdido ni reemplazo, desechable 1 unidad por ración, reutilizable 20 unidades para fabricarlo. Coste de lavado 0,2 por uso en la comparación principal; 0,1 y 0,4 son una comparación de sensibilidad aparte. El modelo es determinista, así que repetir son comprobaciones, no réplicas.") } });
    const root = document.createElement("div"); root.className = "sl-lab"; host.append(root);
    const left = document.createElement("div"); left.className = "sl-stagecol";
    const stage = document.createElement("div"); stage.className = "sl-stage"; stage.style.background = "linear-gradient(#cfe0ea,#f1f1e6)";
    stage.innerHTML = `<div class="sl-hud"><span class="sl-chip" id="sl-month">${L("Ready", "Listo")}</span><span class="sl-chip sl-chip--warn">${L("MODEL DATA · illustrative units", "DATOS DEL MODELO · unidades ilustrativas")}</span></div>`;
    left.append(stage);
    const viewRow = document.createElement("div"); viewRow.className = "sl-row"; left.append(viewRow);
    const meter = document.createElement("div"); meter.className = "panel stack"; meter.innerHTML = `<p class="eyebrow">${L("Cumulative impact (illustrative impact units)", "Impacto acumulado (unidades de impacto ilustrativas)")}</p><div id="pr-bars" style="display:grid;gap:.4rem"></div><div id="pr-msg" class="sl-fb" aria-live="polite"></div>`;
    left.append(meter);
    const gcard = document.createElement("div"); gcard.className = "panel stack"; gcard.innerHTML = `<p class="eyebrow">${L("Your graph (crossover circled, dashed line = your scrub position)", "Tu gráfico (cruce marcado con círculo, línea discontinua = tu posición)")}</p><div id="sl-graph"></div><div class="sl-legend" id="pr-leg"></div><p class="sl-model">${L("Model data in illustrative impact units, not kg CO2, litres or money", "Datos del modelo en unidades de impacto ilustrativas, no kg de CO2, litros ni dinero")}</p>`;
    left.append(gcard);
    const right = document.createElement("div"); right.className = "stack";
    root.append(left, right);
    const $ = id => host.querySelector("#" + id);

    const scene = makeScene(stage);
    if (scene) { [["wide", L("Wide view", "Vista amplia")], ["close", L("Close-up", "Primer plano")], ["top", L("From above", "Desde arriba")]].forEach(([k, t]) => { const b = document.createElement("button"); b.type = "button"; b.className = "btn"; b.textContent = t; b.addEventListener("click", () => scene.view(k)); viewRow.append(b); }); }
    else { stage.insertAdjacentHTML("beforeend", `<div style="position:absolute;inset:0;display:grid;place-items:center;padding:1rem;text-align:center;color:#17324a;font-weight:700">${L("3D view is not available on this device. Use the controls and the bars: everything still works.", "La vista 3D no está disponible en este dispositivo. Usa los controles y las barras: todo sigue funcionando.")}</div>`); }

    const ctl = document.createElement("div"); ctl.className = "panel stack";
    ctl.innerHTML = `<p class="eyebrow">${L("1 · Number of uses", "1 · Número de usos")}</p><div class="sl-seg" id="pr-uses"></div>
      <p class="eyebrow">${L("2 · Washing cost per use", "2 · Coste de lavado por uso")}</p><div class="sl-seg" id="pr-wash"></div><p class="q__hint" id="pr-wnote"></p>
      <p class="eyebrow">${L("3 · Guess first: which total is lower?", "3 · Adivina primero: ¿qué total es menor?")}</p><div class="sl-seg" id="pr-guess"></div>
      <button type="button" class="btn btn--signal" id="pr-run">${L("4 · Start the use counter ▶", "4 · Iniciar el contador de usos ▶")}</button>
      <div class="sl-fb" id="pr-note" aria-live="polite"></div>
      <p class="eyebrow">${L("Scrub the uses (1 to 60)", "Recorre los usos (1 a 60)")}</p>
      <label class="field__label" for="pr-scrub">${L("Uses", "Usos")}: <b id="pr-sv">25</b></label><input id="pr-scrub" type="range" min="1" max="60" step="1" value="25" style="width:100%;accent-color:var(--accent)">
      <button type="button" class="btn" id="pr-mark">${L("Mark my crossover here", "Marcar mi cruce aquí")}</button><div class="sl-fb" id="pr-cross" aria-live="polite"></div>`;
    right.append(ctl);
    const pg = document.createElement("div"); pg.className = "panel stack"; pg.innerHTML = `<p class="eyebrow">${L("Your runs (tap a box to set it up)", "Tus ejecuciones (toca una casilla para prepararla)")}</p><div class="sl-grid" id="pr-grid"></div><p class="q__hint" id="pr-prog"></p><div class="sl-row"><span class="sl-chip" id="pr-xp" style="background:#23805F">XP 0</span></div>`;
    right.append(pg);

    const mk = (id, vals, key, label, sub) => { const w = $(id); w.innerHTML = ""; vals.forEach(v => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.dataset.v = v; b.innerHTML = `${label(v)}<small>${sub(v)}</small>`; b.addEventListener("click", () => { if (running) return; st[key] = v; sim.saveState(); sync(); }); w.append(b); }); };
    mk("pr-uses", USES, "U", v => `${v}`, v => L("uses", "usos"));
    mk("pr-wash", WASH, "W", v => `${v}`.replace(".", L(".", ",")), v => v === .2 ? L("core test", "prueba principal") : L("sensitivity", "sensibilidad"));
    const gw = $("pr-guess"); [["d", L("Disposable", "Desechable")], ["r", L("Reusable", "Reutilizable")], ["e", L("Equal", "Iguales")]].forEach(([k, t]) => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.dataset.v = k; b.textContent = t; b.addEventListener("click", () => { st.G = k; sync(); }); gw.append(b); });
    let running = false;
    const key = (u, w) => u + "-" + w;
    const total = USES.length * WASH.length;
    function sync() {
      host.querySelectorAll("#pr-uses .sl-opt").forEach(b => { b.setAttribute("aria-pressed", +b.dataset.v === st.U); b.classList.toggle("is-done", !!st.runs[key(+b.dataset.v, st.W)]); });
      host.querySelectorAll("#pr-wash .sl-opt").forEach(b => { b.setAttribute("aria-pressed", +b.dataset.v === st.W); b.classList.toggle("is-done", USES.every(u => !!st.runs[key(u, +b.dataset.v)])); });
      host.querySelectorAll("#pr-guess .sl-opt").forEach(b => b.setAttribute("aria-pressed", b.dataset.v === st.G));
      $("pr-wnote").textContent = st.W === .2 ? L("0.2 is the core comparison: change the number of uses only.", "0,2 es la comparación principal: cambia solo el número de usos.") : L("Sensitivity study: a separate comparison. Do not mix it into the core comparison.", "Estudio de sensibilidad: una comparación aparte. No la mezcles con la principal.");
      const g = $("pr-grid"); g.style.gridTemplateColumns = "auto repeat(3,1fr)"; g.innerHTML = `<span></span>${USES.map(u => `<strong style="text-align:center">${u}</strong>`).join("")}`;
      [.2, .1, .4].forEach(w => { g.insertAdjacentHTML("beforeend", `<strong style="color:${WCOL[w]}">w ${w}</strong>`); USES.forEach(u => { const r = st.runs[key(u, w)]; const b = document.createElement("button"); b.type = "button"; b.className = "sl-cell" + (r ? " is-on" : ""); b.style.border = "0"; b.style.cursor = "pointer"; b.textContent = r ? fmt(r.diff) : "·"; b.setAttribute("aria-label", `${u} ${L("uses", "usos")}, ${w}`); b.addEventListener("click", () => { if (running) return; st.U = u; st.W = w; sim.saveState(); sync(); }); g.append(b); }); });
      const core = USES.filter(u => st.runs[key(u, .2)]).length, ext = Object.keys(st.runs).length - core;
      $("pr-prog").textContent = L(`Core comparison: ${core}/3 runs (w 0.2). Sensitivity: ${ext}/6 runs. Cell value = reusable minus disposable.`, `Comparación principal: ${core}/3 ejecuciones (w 0,2). Sensibilidad: ${ext}/6 ejecuciones. Valor = reutilizable menos desechable.`);
      $("pr-xp").textContent = "XP " + st.xp;
      $("sl-graph").innerHTML = graphSVG(st.runs, st.cur, st.W);
      $("pr-leg").innerHTML = `<span><i style="width:16px;height:4px;background:${CD};display:inline-block"></i> ${L("Disposable", "Desechable")}</span>` + WASH.map(w => `<span><i style="width:16px;height:4px;background:${WCOL[w]};display:inline-block"></i> ${L("Reusable", "Reutilizable")} w ${w}</span>`).join("");
      if (!running) bars(st.last || null, 1);
    }
    function bars(res, t) {
      const d = res ? res.disp * t : 0, r = res ? (20 + (res.reuse - 20) * t) : 0;
      $("pr-bars").innerHTML = `<div style="display:grid;grid-template-columns:6.5rem 1fr 3.8rem;gap:.5rem;align-items:center"><span style="font-weight:800;color:${CD}">${L("Disposable", "Desechable")}</span><div class="olp-bar" aria-hidden="true" style="height:16px;display:block"><i style="display:block;height:100%;width:${Math.min(100, d / 60 * 100)}%;background:${CD}"></i></div><b>${fmt(d)}</b></div><div style="display:grid;grid-template-columns:6.5rem 1fr 3.8rem;gap:.5rem;align-items:center"><span style="font-weight:800;color:${CR}">${L("Reusable", "Reutilizable")}</span><div class="olp-bar" aria-hidden="true" style="height:16px;display:block"><i style="display:block;height:100%;width:${Math.min(100, r / 60 * 100)}%;background:${CR}"></i></div><b>${fmt(r)}</b></div>`;
    }
    const scrub = $("pr-scrub"); scrub.value = st.cur; $("pr-sv").textContent = st.cur;
    scrub.addEventListener("input", e => { st.cur = +e.target.value; $("pr-sv").textContent = st.cur; if (!running) { scene && scene.setUses(st.cur, st.W); const res = { disp: DISP(st.cur), reuse: REUSE(st.cur, st.W) }; bars(res, 1); $("pr-msg").textContent = `${L("At", "En")} ${st.cur} ${L("uses: disposable", "usos: desechable")} ${fmt(res.disp)}, ${L("reusable", "reutilizable")} ${fmt(res.reuse)} ${UNIT()}.`; } $("sl-graph").innerHTML = graphSVG(st.runs, st.cur, st.W); sim.saveState(); });
    $("pr-mark").addEventListener("click", () => { const c = CROSS(st.W), ok = Math.abs(st.cur - c) <= 1.5; const o = $("pr-cross"); o.className = "sl-fb " + (ok ? "ok" : "no"); o.style.color = ok ? "#0f5b43" : ""; o.textContent = ok ? `✓ ${L("Yes: the lines meet at about", "Sí: las líneas se cruzan en unos")} ${fmt(c)} ${L("uses (20 ÷ (1 − washing cost))", "usos (20 ÷ (1 − coste de lavado))")}.` : `${L("Not yet: at", "Aún no: en")} ${st.cur} ${L("uses the difference is", "usos la diferencia es")} ${fmt(REUSE(st.cur, st.W) - st.cur)}. ${L("Slide to where it is zero.", "Desliza hasta donde sea cero.")}`; if (ok) { st.xp += 15; sim.saveState(); scene && scene.punch(); $("pr-xp").textContent = "XP " + st.xp; sim.mark && sim.mark("found_crossover"); } });
    function finishCheck() {
      const core = USES.filter(u => st.runs[key(u, .2)]).length;
      if (core === 3 && !st.fin) { st.fin = true; sim.saveState();
        sim.unlock && sim.unlock({ key: "core-runs", lang: getLang(), title: L("Core comparison complete!", "¡Comparación principal completa!"), sub: L("Three runs at washing cost 0.2. Now explain the pattern, try the 0.1 and 0.4 sensitivity runs, or play Claim Check.", "Tres ejecuciones con coste de lavado 0,2. Ahora explica el patrón, prueba la sensibilidad con 0,1 y 0,4, o juega a Comprobar afirmaciones."), go: L("Show me the bonus game", "Ver el juego extra"), later: L("Keep investigating", "Seguir investigando"), onGo: () => { const r = host.querySelector(".sl-claim"); r && r.scrollIntoView({ behavior: "smooth" }); } }); }
    }
    function run() {
      if (running) return; const u = st.U, w = st.W, res = { uses: u, wash: w, disp: DISP(u), reuse: REUSE(u, w) }; running = true;
      const btn = $("pr-run"); btn.disabled = true; btn.textContent = L("Counting uses...", "Contando usos..."); $("pr-note").textContent = ""; $("pr-note").className = "sl-fb"; st.last = res;
      scene && scene.view("wide");
      const calm = document.documentElement.getAttribute("data-reduced-motion") === "on", DUR = calm ? 2000 : 6500, t0 = Date.now();
      const iv = setInterval(() => {
        const t = Math.min(1, (Date.now() - t0) / DUR), n = t * u; scene && scene.setUses(n, w); bars(res, t);
        $("sl-month").textContent = L("Use", "Uso") + " " + Math.floor(n) + " / " + u;
        if (t >= 1) { clearInterval(iv); done(); }
      }, 60);
      function done() {
        running = false; btn.disabled = false; btn.textContent = L("4 · Start the use counter ▶", "4 · Iniciar el contador de usos ▶"); scene && scene.punch(); $("sl-month").textContent = L("All uses counted", "Todos los usos contados");
        const lower = res.reuse < res.disp ? "r" : res.reuse > res.disp ? "d" : "e", ok = st.G === lower;
        const word = { d: L("the disposable", "el desechable"), r: L("the reusable", "el reutilizable"), e: L("neither: they are equal", "ninguno: son iguales") }[lower];
        $("pr-note").className = "sl-fb " + (st.G ? (ok ? "ok" : "no") : ""); $("pr-note").style.color = ok ? "#0f5b43" : "";
        $("pr-note").textContent = `${st.G ? (ok ? L("Good call! ", "¡Buena apuesta! ") : L("Surprising? ", "¿Sorprendente? ")) : ""}${L("At", "En")} ${u} ${L("uses the lower total is", "usos el total menor es")} ${word}: ${fmt(res.disp)} ${L("vs", "frente a")} ${fmt(res.reuse)} ${UNIT()}.`;
        if (st.runs[key(u, w)]) { sim.toast(L("Already saved: identical settings give identical results (a check, not a new replicate). Try a different setting.", "Ya guardada: los mismos ajustes dan los mismos resultados (una comprobación, no una réplica nueva). Prueba otro ajuste."), "info"); finishCheck(); return; }
        st.runs[key(u, w)] = { uses: u, wash: w, disp: res.disp, reuse: res.reuse, diff: fx(res.reuse - res.disp) }; st.xp += 25 + (ok ? 10 : 0); sim.saveState();
        sim.recordTrial({ uses: u, wash: w, disp: res.disp, reuse: res.reuse, diff: fx(res.reuse - res.disp) });
        sim.toast(L(`Saved: ${u} uses, washing ${w}. Disposable ${fmt(res.disp)}, reusable ${fmt(res.reuse)}.`, `Guardado: ${u} usos, lavado ${w}. Desechable ${fmt(res.disp)}, reutilizable ${fmt(res.reuse)}.`), "correct");
        sync(); finishCheck();
      }
    }
    $("pr-run").addEventListener("click", run);
    sync(); scene && scene.setUses(st.cur, st.W);

    /* ----- bonus: Claim Check ----- */
    const cl = document.createElement("section"); cl.className = "sl-rescue sl-claim"; host.append(cl);
    const D = st.claim = st.claim || { round: 0, score: 0, started: false };
    const CLS = { ok: L("Supported by this model", "Respaldada por este modelo"), more: L("Needs more evidence", "Necesita más evidencia"), bad: L("False: units misrepresented", "Falsa: unidades mal presentadas") };
    const ITEMS = [
      { t: L("At 50 uses with washing 0.2, the reusable total (30) is lower than the disposable total (50).", "A 50 usos con lavado 0,2, el total reutilizable (30) es menor que el desechable (50)."), a: "ok", h: L("These are exactly the model's totals: 20 + 0.2 x 50 = 30 and 1 x 50 = 50.", "Son exactamente los totales del modelo: 20 + 0,2 x 50 = 30 y 1 x 50 = 50.") },
      { t: L("The reusable container saves 20 kg of CO2.", "El envase reutilizable ahorra 20 kg de CO2."), a: "bad", h: L("The units are invented teaching units, not kg of CO2.", "Las unidades son unidades didácticas inventadas, no kg de CO2.") },
      { t: L("Reusable containers are better for every environmental impact.", "Los envases reutilizables son mejores para todos los impactos ambientales."), a: "more", h: L("The model has one score. A real life-cycle assessment needs separate impacts.", "El modelo tiene una sola puntuación. Un análisis real de ciclo de vida necesita impactos separados.") },
      { t: L("The crossover is always exactly 25 uses.", "El cruce es siempre exactamente 25 usos."), a: "more", h: L("It is 25 only at washing cost 0.2. Changing washing cost moves it.", "Es 25 solo con coste de lavado 0,2. Cambiar el lavado lo mueve.") },
      { t: L("Reusing a container saves 20 pounds of money.", "Reutilizar un envase ahorra 20 libras de dinero."), a: "bad", h: L("The units are not money. No prices are in this model.", "Las unidades no son dinero. Este modelo no tiene precios.") },
      { t: L("At 10 uses the disposable total (10) is lower than the reusable total (22).", "A 10 usos el total desechable (10) es menor que el reutilizable (22)."), a: "ok", h: L("Early on, the reusable's production cost has not been paid back yet.", "Al principio, el coste de producción del reutilizable aún no se ha compensado.") }
    ];
    const R2 = [
      { q: L("Washing cost rises from 0.2 to 0.4. What happens to the crossover?", "El coste de lavado sube de 0,2 a 0,4. ¿Qué pasa con el cruce?"), o: [L("It moves later, to about 33 uses, because each use costs more", "Se mueve más tarde, a unos 33 usos, porque cada uso cuesta más"), L("It moves earlier, to about 10 uses, because washing is cheap", "Se mueve antes, a unos 10 usos, porque lavar es barato"), L("It stays at 25 uses, because washing does not matter", "Se queda en 25 usos, porque el lavado no importa")], a: 0, h: L("Crossover = 20 ÷ (1 − w): 25 at 0.2 and 33.3 at 0.4.", "Cruce = 20 ÷ (1 − w): 25 con 0,2 y 33,3 con 0,4.") },
      { q: L("Why compare the same number of servings, not one purchase and one use?", "¿Por qué comparar el mismo número de raciones y no una compra con un uso?"), o: [L("A fair comparison gives the same service, so totals must cover equal servings", "Una comparación justa da el mismo servicio, así que los totales deben cubrir raciones iguales"), L("Because disposable containers cannot be counted in servings at all", "Porque los envases desechables no se pueden contar en raciones"), L("Because one purchase is always cheaper than any number of uses", "Porque una compra siempre es más barata que cualquier número de usos")], a: 0, h: L("A fair functional comparison keeps the service the same.", "Una comparación funcional justa mantiene el servicio igual.") }
    ];
    function renderClaim() {
      cl.innerHTML = `<p class="eyebrow" style="color:#bfe6ff">${L("Bonus · optional · 3-5 minutes", "Extra · opcional · 3-5 minutos")}</p><h3>${L("Claim Check", "Comprobar afirmaciones")}</h3>`;
      if (!D.started) { cl.insertAdjacentHTML("beforeend", `<p>${L("Sort each claim about reusable products: supported by this model, needing more evidence, or false because units were misrepresented. No timer, no lives.", "Clasifica cada afirmación sobre productos reutilizables: respaldada por este modelo, necesita más evidencia o falsa porque se presentaron mal las unidades. Sin reloj, sin vidas.")}</p>`); const b = document.createElement("button"); b.type = "button"; b.className = "btn btn--signal"; b.textContent = L("Play", "Jugar"); b.addEventListener("click", () => { D.started = true; sim.saveState(); renderClaim(); }); cl.append(b); return; }
      if (D.round > 1) { cl.insertAdjacentHTML("beforeend", `<p><strong>${L("Sharp checking!", "¡Buena comprobación!")}</strong> ${L("Score", "Puntos")} ${D.score}/10. ${L("Remember: units are illustrative, and one score is not a full life-cycle assessment.", "Recuerda: las unidades son ilustrativas y una puntuación no es un análisis completo de ciclo de vida.")}</p>`); const b = document.createElement("button"); b.type = "button"; b.className = "btn"; b.textContent = L("Play again", "Jugar otra vez"); b.addEventListener("click", () => { D.round = 0; D.score = 0; sim.saveState(); renderClaim(); }); cl.append(b); return; }
      const box = document.createElement("div"); box.className = "sl-rq"; cl.append(box);
      const fb = document.createElement("div"); fb.className = "sl-fb";
      if (D.round === 0) {
        box.innerHTML = `<strong>${L("Round 1: classify each claim", "Ronda 1: clasifica cada afirmación")}</strong>`; let remaining = ITEMS.length;
        ITEMS.forEach(it => { const row = document.createElement("div"); row.style.cssText = "display:grid;gap:.4rem;background:rgba(255,255,255,.08);border-radius:10px;padding:.5rem"; row.innerHTML = `<span>${it.t}</span>`; const o = document.createElement("div"); o.className = "sl-row";
          Object.keys(CLS).forEach(k => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.style.minWidth = "8rem"; b.textContent = CLS[k]; b.addEventListener("click", () => { if (row.dataset.done) return; if (k === it.a) { row.dataset.done = 1; b.style.background = "#c6f3d6"; D.score++; remaining--; fb.className = "sl-fb ok"; fb.textContent = "✓ " + it.h; if (!remaining) { D.round = 1; sim.saveState(); setTimeout(renderClaim, 900); } } else { b.disabled = true; b.style.opacity = .5; fb.className = "sl-fb no"; fb.textContent = L("Not quite. Check what the model really contains and try again.", "Casi. Mira qué contiene realmente el modelo e inténtalo otra vez."); } }); o.append(b); });
          row.append(o); box.append(row); });
      } else {
        box.innerHTML = `<strong>${L("Round 2: two quick questions", "Ronda 2: dos preguntas rápidas")}</strong>`; let right = 0;
        R2.forEach(r => { const w2 = document.createElement("div"); w2.style.cssText = "display:grid;gap:.4rem;margin-top:.6rem"; w2.innerHTML = `<span>${r.q}</span>`; r.o.forEach((t, i) => { const b = document.createElement("button"); b.type = "button"; b.className = "sl-opt"; b.style.cssText = "width:100%;text-align:left"; b.textContent = t; b.addEventListener("click", () => { if (w2.dataset.done) return; if (i === r.a) { w2.dataset.done = 1; b.style.background = "#c6f3d6"; D.score += 2; right++; fb.className = "sl-fb ok"; fb.textContent = "✓ " + r.h; if (right === R2.length) { D.round = 2; sim.saveState(); setTimeout(renderClaim, 1100); } } else { b.disabled = true; b.style.opacity = .5; fb.className = "sl-fb no"; fb.textContent = L("Not this one. Try another option.", "Esta no. Prueba otra opción."); } }); w2.append(b); }); box.append(w2); });
      }
      box.append(fb);
    }
    renderClaim();

    cl.after(mysteryCard({ lang: getLang(), questions: [
      { q: L("What does a fair functional comparison keep the same?", "¿Qué mantiene igual una comparación funcional justa?"), options: [L("The service provided, such as the number of servings", "El servicio prestado, como el número de raciones"), L("The colour of the containers", "El color de los envases"), L("The price on the label", "El precio de la etiqueta")], answer: 0, hook: L("Compare like with like: equal servings.", "Compara lo comparable: raciones iguales.") },
      { q: L("What is the crossover point?", "¿Qué es el punto de cruce?"), options: [L("The number of uses where the two cumulative totals are equal", "El número de usos donde los dos totales acumulados son iguales"), L("The first day a container is bought", "El primer día que se compra un envase"), L("The point where the graph ends", "El punto donde termina el gráfico")], answer: 0, hook: L("Before it, disposable is lower; after it, reusable is lower.", "Antes, el desechable es menor; después, el reutilizable.") },
      { q: L("At 25 uses with washing 0.2, the two totals are...", "A 25 usos con lavado 0,2, los dos totales son..."), options: [L("Equal, at 25 units each", "Iguales, 25 unidades cada uno"), L("10 and 22", "10 y 22"), L("50 and 30", "50 y 30")], answer: 0, hook: L("20 + 0.2 x 25 = 25.", "20 + 0,2 x 25 = 25.") },
      { q: L("The units in this model are...", "Las unidades de este modelo son..."), options: [L("Invented teaching units, not kg of CO2, litres or money", "Unidades didácticas inventadas, no kg de CO2, litros ni dinero"), L("Kilograms of carbon dioxide", "Kilogramos de dióxido de carbono"), L("Litres of water", "Litros de agua")], answer: 0, hook: L("Always keep the unit label visible.", "Mantén siempre visible la etiqueta de la unidad.") },
      { q: L("What does a real life-cycle assessment need that this model leaves out?", "¿Qué necesita un análisis real de ciclo de vida que este modelo omite?"), options: [L("Separate impacts such as manufacturing, transport, water and end-of-life", "Impactos separados como fabricación, transporte, agua y fin de vida"), L("A single made-up score", "Una sola puntuación inventada"), L("A bigger graph", "Un gráfico más grande")], answer: 0, hook: L("One score cannot describe every impact.", "Una puntuación no puede describir todos los impactos.") },
      { q: L("If washing cost goes up, the crossover...", "Si sube el coste de lavado, el cruce..."), options: [L("Moves to a larger number of uses", "Se mueve a un número mayor de usos"), L("Moves to fewer uses", "Se mueve a menos usos"), L("Does not change", "No cambia")], answer: 0, hook: L("Each use pays back less of the production cost.", "Cada uso compensa menos del coste de producción.") },
      { type: "order", topic: L("Totals at 25, 10 and 50 uses: reusable minus disposable, most positive first", "Totales a 25, 10 y 50 usos: reutilizable menos desechable, de mayor a menor"), q: L("Which comes {pos}?", "¿Cuál es el {pos}?"), pos: "first", items: [L("10 uses: +12", "10 usos: +12"), L("25 uses: 0", "25 usos: 0"), L("50 uses: -20", "50 usos: -20")], hook: L("The reusable starts behind and ends ahead.", "El reutilizable empieza detrás y termina delante.") },
      { type: "match", topic: L("Reuse words", "Palabras de reutilización"), q: L("Which meaning matches {a}?", "¿Qué significado corresponde a {a}?"), pairs: [[L("Disposable", "Desechable"), L("Used once, then thrown away", "Se usa una vez y se tira")], [L("Reusable", "Reutilizable"), L("Made once, used many times", "Se fabrica una vez y se usa muchas veces")], [L("Life cycle", "Ciclo de vida"), L("Making, using and disposing", "Fabricar, usar y desechar")], [L("Assumption", "Supuesto"), L("A stated condition the model relies on", "Una condición declarada de la que depende el modelo")]], hook: L("Exact words make clear science.", "Las palabras exactas hacen una ciencia clara.") }
    ], onFinish(r) { sim.toast(L(`Mystery game complete - score ${r.score}, ${r.accuracy}% accuracy.`, `Juego sorpresa completo - puntaje ${r.score}, ${r.accuracy}% de acierto.`), "info"); } }));
  }
};

mountActivity({ simulation }).catch(e => {
  console.error("Activity failed to start:", e);
  const r = document.getElementById("lab-root");
  if (r) r.innerHTML = '<p class="nav-empty">Something went wrong. Please refresh.</p>';
});

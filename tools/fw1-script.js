// FW1 Five Living Neighbours - form, local save, photo handling, PDF. (Inserted into the page's module script.)
const KEY = "olp-fw1-v1";
const L = (en, es) => (ES ? es : en);
const saved = (() => { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } })();
const photos = {}; // in memory only (too big for localStorage)

const TYPES = [["", L("Choose...", "Elige...")], ["plant", L("Plant", "Planta")], ["animal", L("Animal", "Animal")], ["fungus", L("Fungus", "Hongo")], ["other", L("Other / not sure", "Otro / no estoy seguro")]];
const FIELDS = [
  ["name", L("Name (common and, if you can, scientific)", "Nombre (común y, si puedes, científico)"), "input"],
  ["type", L("Type of organism", "Tipo de organismo"), "select"],
  ["where", L("Exactly where you found it", "Dónde lo encontraste exactamente"), "input"],
  ["looks", L("What it looks like (size, colour, shape)", "Cómo es (tamaño, color, forma)"), "textarea"],
  ["needs", L("What it needs to survive there (food, water, light, shelter)", "Qué necesita para sobrevivir allí (alimento, agua, luz, refugio)"), "textarea"],
  ["fact", L("One fact you found out at home, and your source", "Un dato que averiguaste en casa, y tu fuente"), "textarea"],
];
const QS = [
  ["q1", L("Which two of your organisms are most different from each other? Describe two differences you could see.", "¿Cuáles dos de tus organismos son más diferentes entre sí? Describe dos diferencias que pudiste ver.")],
  ["q2", L("Choose one organism. Explain how one feature helps it survive where you found it.", "Elige un organismo. Explica cómo una característica le ayuda a sobrevivir donde lo encontraste.")],
  ["q3", L("Do any of your organisms depend on each other (food, shelter, pollination)? Explain with evidence.", "¿Alguno de tus organismos depende de otro (alimento, refugio, polinización)? Explícalo con evidencia.")],
  ["q4", L("How sure are you of each identification? What would make you more certain?", "¿Qué seguridad tienes de cada identificación? ¿Qué te daría más certeza?")],
];

const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const orgs = document.getElementById("orgs");
for (let i = 1; i <= 5; i++) {
  let f = "";
  for (const [k, lab, tag] of FIELDS) {
    const id = `o${i}-${k}`;
    if (tag === "select") f += `<label>${lab}<select id="${id}" data-save>${TYPES.map(([v, t]) => `<option value="${v}">${t}</option>`).join("")}</select></label>`;
    else if (tag === "textarea") f += `<label>${lab}<textarea id="${id}" data-save></textarea></label>`;
    else f += `<label>${lab}<input id="${id}" data-save></label>`;
  }
  orgs.insertAdjacentHTML("beforeend", `<div class="fw-card fw-org"><h3>${L("Organism", "Organismo")} ${i}</h3>
  <label class="fw-photo" id="ph${i}"><input type="file" accept="image/*" data-i="${i}" aria-label="${L("Add a photo of organism", "Añade una foto del organismo")} ${i}"><span>${L("Tap to add your photo", "Toca para añadir tu foto")}<br><small>${L("(optional, goes into your PDF)", "(opcional, va en tu PDF)")}</small></span></label>
  <div>${f}</div></div>`);
}
document.getElementById("qs").innerHTML = QS.map(([k, q]) => `<label>${q}<textarea id="${k}" data-save></textarea></label>`).join("");

document.querySelectorAll("[data-save]").forEach(el => {
  if (saved[el.id] != null) el.value = saved[el.id];
  el.addEventListener("input", () => { saved[el.id] = el.value; try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {} check(); });
});

// Photos: shrink to ~1000px JPEG so the PDF stays small.
document.querySelectorAll(".fw-photo input").forEach(inp => inp.addEventListener("change", () => {
  const file = inp.files && inp.files[0]; if (!file) return;
  const i = inp.dataset.i, box = document.getElementById("ph" + i);
  const img = new Image();
  img.onload = () => {
    const s = Math.min(1, 1000 / Math.max(img.width, img.height));
    const c = document.createElement("canvas"); c.width = Math.round(img.width * s); c.height = Math.round(img.height * s);
    c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
    photos[i] = { data: c.toDataURL("image/jpeg", 0.82), w: c.width, h: c.height };
    box.querySelector("img")?.remove();
    box.insertAdjacentHTML("afterbegin", `<img src="${photos[i].data}" alt="${L("Your photo of organism", "Tu foto del organismo")} ${i}">`);
    box.classList.add("is-set"); box.classList.remove("pop"); void box.offsetWidth; box.classList.add("pop");
    URL.revokeObjectURL(img.src); check();
  };
  img.onerror = () => { box.classList.add("shake"); setTimeout(() => box.classList.remove("shake"), 400); };
  img.src = URL.createObjectURL(file);
}));

const v = id => (document.getElementById(id)?.value || "").trim();
function missing() {
  const m = [];
  if (!v("f-name")) m.push(L("your name", "tu nombre"));
  let named = 0; for (let i = 1; i <= 5; i++) if (v(`o${i}-name`)) named++;
  if (named < 5) m.push(L(`names for all 5 organisms (${named}/5)`, `nombres de los 5 organismos (${named}/5)`));
  const qd = QS.filter(([k]) => v(k)).length; if (qd < QS.length) m.push(L(`the questions (${qd}/${QS.length})`, `las preguntas (${qd}/${QS.length})`));
  return m;
}
const msg = document.getElementById("fw-missing");
function check() {
  const m = missing();
  msg.classList.toggle("ok", !m.length);
  msg.textContent = m.length ? L("Still to do: ", "Te falta: ") + m.join(", ") : L("Everything is filled in. Ready to generate your PDF.", "Todo está completo. Listo para generar tu PDF.");
}
check();

document.getElementById("fw-clear").addEventListener("click", () => {
  if (!confirm(L("Clear all your saved answers on this device?", "¿Borrar todas tus respuestas guardadas en este dispositivo?"))) return;
  localStorage.removeItem(KEY); location.reload();
});

// ---------------- PDF
const btn = document.getElementById("fw-pdf");
btn.addEventListener("click", () => {
  const m = missing();
  if (m.length && !confirm(L("Some parts are empty (", "Faltan algunas partes (") + m.join(", ") + L("). Generate the PDF anyway?", "). ¿Generar el PDF de todos modos?"))) {
    btn.classList.add("shake"); setTimeout(() => btn.classList.remove("shake"), 400); return;
  }
  const { jsPDF } = window.jspdf; const doc = new jsPDF({ unit: "mm", format: "a4" });
  const W = 210, M = 16, CW = W - 2 * M; let y = 0;
  const safe = s => String(s || "").replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[–—]/g, "-").replace(/[^\x00-\xFF]/g, "?");
  const RED = [221, 4, 38];
  const need = h => { if (y + h > 282) { doc.addPage(); y = 18; } };
  const text = (s, size = 10, bold = false, col = [0, 0, 0], indent = 0) => {
    doc.setFont("helvetica", bold ? "bold" : "normal"); doc.setFontSize(size); doc.setTextColor(...col);
    const lines = doc.splitTextToSize(safe(s), CW - indent);
    for (const ln of lines) { need(size * 0.45); doc.text(ln, M + indent, y); y += size * 0.45; }
  };
  const head = s => { y += 3; need(12); doc.setFillColor(...RED); doc.rect(M, y - 5, 3, 7, "F"); text(s, 13, true); y += 2; };
  const name = v("f-name") || L("Student", "Estudiante");

  doc.setFillColor(...RED); doc.rect(0, 0, W, 30, "F");
  doc.setTextColor(255, 255, 255); doc.setFont("helvetica", "bold"); doc.setFontSize(9);
  doc.text(L("OUR LIVING PLANET - FIELDWORK EVIDENCE", "NUESTRO PLANETA VIVO - EVIDENCIA DE TRABAJO DE CAMPO"), M, 11);
  doc.setFontSize(18); doc.text(safe(L("FW1 Five Living Neighbours", "FW1 Cinco vecinos vivos")), M, 21);
  y = 40;
  text(L("Student: ", "Estudiante: ") + name, 11, true);
  text(L("Date: ", "Fecha: ") + (v("f-date") || "-") + "    " + L("Site: ", "Lugar: ") + (v("f-site") || "-"), 10);
  text(L("Weather/time: ", "Tiempo/hora: ") + (v("f-weather") || "-"), 10);
  y += 2;
  text(L("Question: Which living things share your garden or local park, and how does each one survive there? ",
    "Pregunta: ¿Qué seres vivos comparten tu jardín o tu parque, y cómo sobrevive cada uno allí? ") +
    L("This practical was carried out outdoors and researched at home; the photos below were taken by the student.",
      "Esta práctica se realizó al aire libre y se investigó en casa; las fotos de abajo las tomó el estudiante."), 9.5, false, [60, 60, 60]);

  for (let i = 1; i <= 5; i++) {
    head(L("Organism ", "Organismo ") + i + (v(`o${i}-name`) ? ": " + v(`o${i}-name`) : ""));
    const p = photos[i];
    if (p) {
      const pw = 70, ph = Math.min(60, pw * p.h / p.w), w2 = ph * p.w / p.h; need(ph + 3);
      doc.addImage(p.data, "JPEG", M, y, w2, ph); y += ph + 4;
    } else text(L("(no photo added)", "(sin foto)"), 9, false, [130, 130, 130]);
    for (const [k, lab, tag] of FIELDS.slice(1)) {
      let val = v(`o${i}-${k}`); if (tag === "select") val = (TYPES.find(t => t[0] === val) || ["", ""])[1];
      text(lab, 9, true, [90, 90, 90]); text(val || "-", 10, false, [0, 0, 0], 2); y += 1;
    }
  }
  head(L("Scientific questions", "Preguntas científicas"));
  for (const [k, q] of QS) { text(q, 9.5, true, [90, 90, 90]); text(v(k) || "-", 10, false, [0, 0, 0], 2); y += 2; }
  head(L("Video", "Vídeo"));
  text(L("1-minute site video submitted separately: ", "Vídeo de 1 minuto del lugar entregado aparte: ") + (v("f-video") || L("(not stated)", "(no indicado)")), 10);
  text(L("Upload this PDF and your video to Learning Lab. Original photos are optional.", "Sube este PDF y tu vídeo a Learning Lab. Las fotos originales son opcionales."), 9, false, [90, 90, 90]);

  const n = doc.internal.getNumberOfPages();
  for (let p = 1; p <= n; p++) {
    doc.setPage(p); doc.setFontSize(8); doc.setTextColor(120, 120, 120); doc.setFont("helvetica", "normal");
    doc.text(safe(name + "  |  FW1 Five Living Neighbours"), M, 291);
    doc.text(L(`Page ${p} of ${n}`, `Página ${p} de ${n}`), W - M, 291, { align: "right" });
    doc.textWithLink(L("Open the activity", "Abrir la actividad"), W / 2, 291, { url: location.href.split("#")[0], align: "center" });
  }
  const d = (v("f-date") || new Date().toISOString().slice(0, 10));
  doc.save(`${safe(name).replace(/[^A-Za-z0-9]+/g, "_")}_OurLivingPlanet_FW1_FiveLivingNeighbours_${d}.pdf`);
  btn.classList.add("pop"); setTimeout(() => btn.classList.remove("pop"), 400);
});

# -*- coding: utf-8 -*-
"""One-off: extends build_pages.py with Term 2."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_pages.py")
s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, n)

rep('''        "h3-the-quiet-visitor-watch.pdf": "H3 - Hands-on Practical - The Quiet Visitor Watch - Branded.pdf",
    }''', '''        "h3-the-quiet-visitor-watch.pdf": "H3 - Hands-on Practical - The Quiet Visitor Watch - Branded.pdf",
        "f1-catchment-in-a-cloudburst.pdf": "F1 - Discovery Lab - Catchment in a Cloudburst - Branded.pdf",
        "f2-the-pond-after-dark.pdf": "F2 - Discovery Lab - The Pond After Dark - Branded.pdf",
        "f3-stream-scene-investigators.pdf": "F3 - Discovery Lab - Stream Scene Investigators - Branded.pdf",
        "h4-follow-the-rain.pdf": "H4 - Hands-on Practical - Follow the Rain - Branded.pdf",
        "h5-a-pond-in-daylight.pdf": "H5 - Hands-on Practical - A Pond in Daylight - Branded.pdf",
        "h6-stream-habitat-reporter.pdf": "H6 - Hands-on Practical - Stream Habitat Reporter - Branded.pdf",
    }''')

rep("def lab_art(k):", '''LAB_ART.update({
 "catch": '<rect width="200" height="120" fill="#cfe3ef"/><rect x="20" y="40" width="160" height="70" fill="#7fb06a"/><rect x="30" y="50" width="40" height="30" fill="#e9d8b8"/><path d="M26 52l24-18 24 18z" fill="#b5483a"/><rect x="80" y="62" width="50" height="18" fill="#4a4f57"/><path d="M60 8v30M100 4v34M140 10v28" stroke="#2f6f8f" stroke-width="4" stroke-dasharray="3 7"/><path d="M20 104q80-14 160 0v10H20z" fill="#3a9bc8"/>',
 "pond": '<rect width="200" height="120" fill="#16284a"/><circle cx="160" cy="26" r="14" fill="#f4efe1"/><ellipse cx="100" cy="86" rx="82" ry="24" fill="#2a7f9a"/><path d="M60 82q10-8 20 0t20 0t20 0" stroke="#bfe6ff" stroke-width="3" fill="none"/><path d="M30 104q70-10 140 0" fill="#1c3a2c"/><circle cx="46" cy="30" r="2" fill="#fff"/><circle cx="90" cy="18" r="2" fill="#fff"/><circle cx="126" cy="40" r="2" fill="#fff"/>',
 "stream": '<rect width="200" height="120" fill="#dcecd3"/><path d="M0 70q50-30 100 0t100-10v60H0z" fill="#3a9bc8"/><ellipse cx="60" cy="86" rx="12" ry="5" fill="#7a6a45"/><ellipse cx="124" cy="94" rx="14" ry="5" fill="#7a6a45"/><circle cx="150" cy="30" r="14" fill="#fff" stroke="#23805F" stroke-width="4"/><rect x="160" y="40" width="22" height="6" rx="3" fill="#23805F" transform="rotate(40 160 40)"/>',
 "rainwalk": '<rect width="200" height="120" fill="#e8f0f4"/><path d="M40 20v22M80 12v28M120 22v20M160 14v26" stroke="#2f6f8f" stroke-width="4" stroke-dasharray="3 7"/><rect x="24" y="60" width="152" height="40" rx="6" fill="#9fb1bd"/><path d="M40 82q40-18 80 0t40 0" stroke="#2a8fb5" stroke-width="5" fill="none"/>',
 "pondday": '<rect width="200" height="120" fill="#cfe9f5"/><circle cx="160" cy="26" r="16" fill="#ffe08a"/><ellipse cx="100" cy="86" rx="80" ry="22" fill="#3aa0c8"/><g fill="#3f8f4e"><ellipse cx="70" cy="84" rx="12" ry="5"/><ellipse cx="116" cy="90" rx="14" ry="5"/></g><rect y="100" width="200" height="20" fill="#6aa85a"/>',
 "habitat": '<rect width="200" height="120" fill="#dfeedd"/><path d="M0 76q50-24 100 0t100-8v52H0z" fill="#3a9bc8"/><rect x="20" y="30" width="60" height="30" rx="4" fill="#fff" stroke="#23805F" stroke-width="3"/><path d="M30 40h40M30 50h28" stroke="#23805F" stroke-width="4"/><circle cx="150" cy="40" r="14" fill="#f0c53a"/>',
})
def lab_art(k):''')

rep("PROJECTS = [", '''LABS_T2 = [
 {"n": 1, "slug": "f1-catchment-in-a-cloudburst", "kind": "lab", "code": "F1", "art": "catch", "live": True, "pdf": "f1-catchment-in-a-cloudburst.pdf",
  "t": {"en": "Catchment in a Cloudburst", "es": "Cuenca bajo un chaparrón"}, "q": {"en": "How does impervious surface cover affect immediate runoff from a model catchment?", "es": "¿Cómo afecta la cobertura de superficie impermeable a la escorrentía inmediata de una cuenca a escala?"}},
 {"n": 2, "slug": "h4-follow-the-rain", "kind": "hands", "code": "H4", "art": "rainwalk", "pdf": "h4-follow-the-rain.pdf",
  "t": {"en": "Follow the Rain", "es": "Sigue la lluvia"}, "q": {"en": "Where does rain go on safe local surfaces or an indoor tray?", "es": "¿Adónde va la lluvia en superficies locales seguras o en una bandeja de interior?"}},
 {"n": 3, "slug": "f2-the-pond-after-dark", "kind": "lab", "code": "F2", "art": "pond", "pdf": "f2-the-pond-after-dark.pdf",
  "t": {"en": "The Pond After Dark", "es": "El estanque después del anochecer"}, "q": {"en": "How does nutrient enrichment affect the daily dissolved-oxygen pattern in a model pond?", "es": "¿Cómo afecta el enriquecimiento de nutrientes al patrón diario de oxígeno disuelto en un estanque a escala?"}},
 {"n": 4, "slug": "h5-a-pond-in-daylight", "kind": "hands", "code": "H5", "art": "pondday", "pdf": "h5-a-pond-in-daylight.pdf",
  "t": {"en": "A Pond in Daylight", "es": "Un estanque a plena luz"}, "q": {"en": "What can daylight observations of a pond show, and what can they miss?", "es": "¿Qué pueden mostrar las observaciones de un estanque a la luz del día y qué pueden pasar por alto?"}},
 {"n": 5, "slug": "f3-stream-scene-investigators", "kind": "lab", "code": "F3", "art": "stream", "pdf": "f3-stream-scene-investigators.pdf",
  "t": {"en": "Stream Scene Investigators", "es": "Investigadores de la escena del arroyo"}, "q": {"en": "How does a standardised macroinvertebrate sample differ among three fictional stream sites?", "es": "¿En qué se diferencia una muestra estandarizada de macroinvertebrados entre tres arroyos ficticios?"}},
 {"n": 6, "slug": "h6-stream-habitat-reporter", "kind": "hands", "code": "H6", "art": "habitat", "pdf": "h6-stream-habitat-reporter.pdf",
  "t": {"en": "Stream Habitat Reporter", "es": "Reportero del hábitat del arroyo"}, "q": {"en": "What does a stream habitat look like when described with careful, fair observations?", "es": "¿Cómo se ve un hábitat de arroyo descrito con observaciones cuidadosas y justas?"}},
]

PROJECTS = [''')

rep('live = t["id"] == 1', 'live = t["id"] in (1, 2)')
rep('href="term-1/">{inner}<span class="olp-tile__go">{T("Open Term 1", "Abrir Trimestre 1")} &rarr;</span>',
    'href="term-{t["id"]}/">{inner}<span class="olp-tile__go">{T("Open Term", "Abrir Trimestre")} {t["id"]} &rarr;</span>')
rep('def term1():\n    tiles = ""\n    for l in LABS_T1:', 'def term_page(tn, LABS):\n    tiles = ""\n    for l in LABS:')
rep('''  <span class="olp-badge">{T("Term 1 · Land", "Trimestre 1 · Tierra")}</span>
  <h1>{T("Term 1", "Trimestre 1")} <em>{T("practicals", "prácticas")}</em></h1>
  <p>{T("Why does life differ from place to place? Six weekly homework tasks, alternating a digital Discovery Lab and a matching hands-on practical.", "¿Por qué la vida es distinta de un lugar a otro? Seis tareas semanales que alternan un Laboratorio de descubrimiento digital y una práctica manual a juego.")}</p>''',
    '''  <span class="olp-badge">{T(TN[tn][0], TN[tn][1])}</span>
  <h1>{T("Term", "Trimestre")} {tn} <em>{T("practicals", "prácticas")}</em></h1>
  <p>{T(TN[tn][2], TN[tn][3])}</p>''')
rep('Only Snowline Secrets is built as a full preview.', 'Only the first Discovery Lab is built as a full preview.')
rep('Solo Secretos de la línea de nieve está construido como vista previa completa.', 'Solo el primer Laboratorio de descubrimiento está construido como vista previa completa.')
rep('write("laboratory/term-1/index.html", shell(4, "Term 1 practicals", "Prácticas del Trimestre 1", body,', 'write(f"laboratory/term-{tn}/index.html", shell(4, f"Term {tn} practicals", f"Prácticas del Trimestre {tn}", body,')
rep('def placeholders():\n    for l in LABS_T1:', 'def placeholders(tn, LABS):\n    for l in LABS:')
rep('<span class="olp-pill">{T("Term 1 · Land", "Trimestre 1 · Tierra")}</span>', '<span class="olp-pill">{T(TN[tn][0], TN[tn][1])}</span>')
rep('''write(f"laboratory/term-1/{l['slug']}/index.html", shell(5, f"{l['code']} {l['t']['en']}", f"{l['code']} {l['t']['es']}", body, [("../", "&larr; Term 1 practicals", "&larr; Prácticas del Trimestre 1")]))''',
    '''write(f"laboratory/term-{tn}/{l['slug']}/index.html", shell(5, f"{l['code']} {l['t']['en']}", f"{l['code']} {l['t']['es']}", body, [("../", f"&larr; Term {tn} practicals", f"&larr; Prácticas del Trimestre {tn}")]))''')
rep('<a class="btn" href="../">{T("Back to Term 1", "Volver al Trimestre 1")}</a>', '<a class="btn" href="../">{T("Back to Term", "Volver al Trimestre")} {tn}</a>')
rep("def hub():", '''TN = {1: ("Term 1 · Land", "Trimestre 1 · Tierra", "Why does life differ from place to place? Six weekly homework tasks, alternating a digital Discovery Lab and a matching hands-on practical.", "¿Por qué la vida es distinta de un lugar a otro? Seis tareas semanales que alternan un Laboratorio de descubrimiento digital y una práctica manual a juego."),
      2: ("Term 2 · Freshwater", "Trimestre 2 · Agua dulce", "What keeps freshwater ecosystems functioning? Six weekly homework tasks, alternating a digital Discovery Lab and a matching hands-on practical.", "¿Qué mantiene en funcionamiento los ecosistemas de agua dulce? Seis tareas semanales que alternan un Laboratorio de descubrimiento digital y una práctica manual a juego.")}
def hub():''')
rep("term1(); placeholders()", "term_page(1, LABS_T1); term_page(2, LABS_T2); placeholders(1, LABS_T1); placeholders(2, LABS_T2)")
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")

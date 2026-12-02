# -*- coding: utf-8 -*-
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_pages.py")
s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)

rep('''        "h9-an-ocean-connection-at-home.pdf": "H9 - Hands-on Practical - An Ocean Connection at Home - Branded.pdf",
    }''', '''        "h9-an-ocean-connection-at-home.pdf": "H9 - Hands-on Practical - An Ocean Connection at Home - Branded.pdf",
        "p1-the-reuse-reveal.pdf": "P1 - Discovery Lab - The Reuse Reveal - Branded.pdf",
        "p2-the-two-kilometre-switch.pdf": "P2 - Discovery Lab - The Two-Kilometre Switch - Branded.pdf",
        "p3-design-a-living-neighbourhood.pdf": "P3 - Discovery Lab - Design a Living Neighbourhood - Branded.pdf",
        "h10-the-second-life-documentary.pdf": "H10 - Hands-on Practical - The Second-Life Documentary - Branded.pdf",
        "h11-the-stationary-journey-audit.pdf": "H11 - Hands-on Practical - The Stationary Journey Audit - Branded.pdf",
        "h12-a-neighbourhood-worth-sharing.pdf": "H12 - Hands-on Practical - A Neighbourhood Worth Sharing - Branded.pdf",
    }''')

rep("def lab_art(k):", '''LAB_ART.update({
 "reuse": '<rect width="200" height="120" fill="#dbe9f1"/><path d="M30 30h34l-5 60H35z" fill="#f4f1ea" stroke="#9b9486" stroke-width="3"/><path d="M33 48h28" stroke="#C9453B" stroke-width="7"/><path d="M118 14h24v10q8 6 8 16v50q0 6-6 6h-28q-6 0-6-6V40q0-10 8-16z" fill="#4aa3c9" stroke="#2f6f8f" stroke-width="3"/><path d="M80 100l30-50" stroke="#23282d" stroke-width="3" stroke-dasharray="4 4"/>',
 "secondhand": '<rect width="200" height="120" fill="#f1e6c8"/><rect x="40" y="46" width="52" height="46" rx="4" fill="#c9a87e" stroke="#6b4a2a" stroke-width="3"/><path d="M110 70a24 24 0 1 1 8 18" stroke="#23805F" stroke-width="7" fill="none"/><path d="M118 96l-2-14 14 4z" fill="#23805F"/>',
 "switch": '<rect width="200" height="120" fill="#e5eef2"/><path d="M0 82h200" stroke="#4a4f57" stroke-width="22"/><path d="M0 82h200" stroke="#f2e6a0" stroke-width="3" stroke-dasharray="14 10"/><rect x="30" y="52" width="40" height="18" rx="6" fill="#c9453b"/><circle cx="130" cy="60" r="9" fill="none" stroke="#23805F" stroke-width="4"/><circle cx="156" cy="60" r="9" fill="none" stroke="#23805F" stroke-width="4"/><path d="M130 60l12-16h14" stroke="#23805F" stroke-width="4" fill="none"/>',
 "audit": '<rect width="200" height="120" fill="#f4efe1"/><rect x="40" y="20" width="76" height="84" rx="6" fill="#fff" stroke="#2f6f8f" stroke-width="4"/><path d="M52 44h52M52 62h40M52 80h46" stroke="#2f6f8f" stroke-width="5"/><circle cx="148" cy="70" r="22" fill="none" stroke="#C9453B" stroke-width="6"/><path d="M164 86l20 20" stroke="#C9453B" stroke-width="7"/>',
 "grid": '<rect width="200" height="120" fill="#dfeedd"/><g stroke="#fff" stroke-width="3"><rect x="30" y="20" width="30" height="30" fill="#3f8f4e"/><rect x="62" y="20" width="30" height="30" fill="#3f8f4e"/><rect x="94" y="20" width="30" height="30" fill="#b9c4a8"/><rect x="30" y="52" width="30" height="30" fill="#b9c4a8"/><rect x="62" y="52" width="30" height="30" fill="#3f8f4e"/><rect x="94" y="52" width="30" height="30" fill="#b9c4a8"/><rect x="126" y="52" width="30" height="30" fill="#3f8f4e"/><rect x="30" y="84" width="30" height="30" fill="#b9c4a8"/><rect x="62" y="84" width="30" height="30" fill="#b9c4a8"/><rect x="94" y="84" width="30" height="30" fill="#3f8f4e"/></g>',
 "share": '<rect width="200" height="120" fill="#e8f2e3"/><rect x="20" y="64" width="160" height="40" rx="6" fill="#a9b4a0"/><circle cx="60" cy="50" r="16" fill="#3f8f4e"/><circle cx="104" cy="44" r="19" fill="#58a860"/><circle cx="146" cy="52" r="15" fill="#3f8f4e"/><rect x="86" y="68" width="36" height="8" rx="3" fill="#8a6a3e"/>',
})
def lab_art(k):''')

rep("PROJECTS = [", '''LABS_T4 = [
 {"n": 1, "slug": "p1-the-reuse-reveal", "kind": "lab", "code": "P1", "art": "reuse", "live": True, "pdf": "p1-the-reuse-reveal.pdf",
  "t": {"en": "The Reuse Reveal", "es": "La revelación de la reutilización"}, "q": {"en": "How does number of uses affect the cumulative model impact of a disposable and reusable container?", "es": "¿Cómo afecta el número de usos al impacto acumulado del modelo de un envase desechable y uno reutilizable?"}},
 {"n": 2, "slug": "h10-the-second-life-documentary", "kind": "hands", "code": "H10", "art": "secondhand", "pdf": "h10-the-second-life-documentary.pdf",
  "t": {"en": "The Second-Life Documentary", "es": "El documental de la segunda vida"}, "q": {"en": "What changes when an existing item is repaired, reused or used for longer?", "es": "¿Qué cambia cuando un objeto existente se repara, se reutiliza o se usa durante más tiempo?"}},
 {"n": 3, "slug": "p2-the-two-kilometre-switch", "kind": "lab", "code": "P2", "art": "switch", "pdf": "p2-the-two-kilometre-switch.pdf",
  "t": {"en": "The Two-Kilometre Switch", "es": "El cambio de los dos kilómetros"}, "q": {"en": "How does replacing some short car journeys change total car distance over a fixed set of journeys?", "es": "¿Cómo cambia la distancia total en coche al sustituir algunos trayectos cortos en un conjunto fijo de trayectos?"}},
 {"n": 4, "slug": "h11-the-stationary-journey-audit", "kind": "hands", "code": "H11", "art": "audit", "pdf": "h11-the-stationary-journey-audit.pdf",
  "t": {"en": "The Stationary Journey Audit", "es": "La auditoría de trayectos desde un punto fijo"}, "q": {"en": "Which small journey change is feasible, and what exactly would it reduce?", "es": "¿Qué pequeño cambio de trayecto es viable y qué reduciría exactamente?"}},
 {"n": 5, "slug": "p3-design-a-living-neighbourhood", "kind": "lab", "code": "P3", "art": "grid", "pdf": "p3-design-a-living-neighbourhood.pdf",
  "t": {"en": "Design a Living Neighbourhood", "es": "Diseña un barrio vivo"}, "q": {"en": "How does the arrangement of a fixed number of habitat cells affect habitat connectivity on a model grid?", "es": "¿Cómo afecta la disposición de un número fijo de celdas de hábitat a la conectividad del hábitat en una cuadrícula a escala?"}},
 {"n": 6, "slug": "h12-a-neighbourhood-worth-sharing", "kind": "hands", "code": "H12", "art": "share", "pdf": "h12-a-neighbourhood-worth-sharing.pdf",
  "t": {"en": "A Neighbourhood Worth Sharing", "es": "Un barrio que vale la pena compartir"}, "q": {"en": "How would you arrange a small habitat improvement while respecting a human need?", "es": "¿Cómo organizarías una pequeña mejora del hábitat respetando una necesidad humana?"}},
]

PROJECTS = [''')
rep('live = t["id"] in (1, 2, 3)', 'live = t["id"] in (1, 2, 3, 4)')
rep('''3: ("Term 3 · Ocean"''', '''4: ("Term 4 · Planet and People", "Trimestre 4 · Planeta y personas", "How do our choices change the world around us? Six weekly homework tasks, alternating a digital Discovery Lab and a matching hands-on practical.", "¿Cómo cambian nuestras decisiones el mundo que nos rodea? Seis tareas semanales que alternan un Laboratorio de descubrimiento digital y una práctica manual a juego."),
      3: ("Term 3 · Ocean"''')
rep("term_page(3, LABS_T3); placeholders(1, LABS_T1)", "term_page(3, LABS_T3); term_page(4, LABS_T4); placeholders(1, LABS_T1)")
rep("placeholders(3, LABS_T3)", "placeholders(3, LABS_T3); placeholders(4, LABS_T4)")
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")

# -*- coding: utf-8 -*-
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_pages.py")
s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)

rep('''        "h6-stream-habitat-reporter.pdf": "H6 - Hands-on Practical - Stream Habitat Reporter - Branded.pdf",
    }''', '''        "h6-stream-habitat-reporter.pdf": "H6 - Hands-on Practical - Stream Habitat Reporter - Branded.pdf",
        "o1-rockpool-survival.pdf": "O1 - Discovery Lab - Rockpool Survival - Branded.pdf",
        "o2-reef-heatwatch.pdf": "O2 - Discovery Lab - Reef Heatwatch - Branded.pdf",
        "o3-fishery-futures.pdf": "O3 - Discovery Lab - Fishery Futures - Branded.pdf",
        "h7-shelter-from-the-drying-air.pdf": "H7 - Hands-on Practical - Shelter from the Drying Air - Branded.pdf",
        "h8-build-a-reef-relationship.pdf": "H8 - Hands-on Practical - Build a Reef Relationship - Branded.pdf",
        "h9-an-ocean-connection-at-home.pdf": "H9 - Hands-on Practical - An Ocean Connection at Home - Branded.pdf",
    }''')

rep("def lab_art(k):", '''LAB_ART.update({
 "rockpool": '<rect width="200" height="120" fill="#cfe6f2"/><path d="M0 70q40-30 90-10t110 6v64H0z" fill="#cdb98a"/><path d="M0 92q60-22 120-6t80-4v34H0z" fill="#3a9bc8" opacity=".75"/><path d="M40 66q4-22 22-22t22 22z" fill="#d9c9a8" stroke="#6b5a3a" stroke-width="3"/><ellipse cx="120" cy="64" rx="22" ry="9" fill="#e9a0a0" stroke="#a04848" stroke-width="3"/>',
 "reef": '<rect width="200" height="120" fill="#1d6f95"/><path d="M0 100q50-20 100-6t100-8v34H0z" fill="#e8d7a8"/><path d="M40 100q-6-34 6-50M60 100q4-40 18-46M110 100q-4-30 8-42M140 100q8-34 20-40" stroke="#ff8a6b" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="90" cy="40" r="6" fill="#ffe08a"/><circle cx="150" cy="30" r="4" fill="#bfe6ff"/>',
 "fishery": '<rect width="200" height="120" fill="#2b86b4"/><path d="M0 40q50-10 100 0t100-6" stroke="#bfe6ff" stroke-width="3" fill="none"/><g fill="#ffd36e"><path d="M40 70q16-14 32 0q-16 14-32 0zM44 70l-10-8v16z"/><path d="M110 84q16-14 32 0q-16 14-32 0zM114 84l-10-8v16z"/></g><rect x="150" y="20" width="30" height="16" rx="4" fill="#c9453b"/>',
 "shelter": '<rect width="200" height="120" fill="#f1e6c8"/><circle cx="160" cy="28" r="16" fill="#ffe08a"/><path d="M30 100v-34h60v34z" fill="#bfc6cc"/><path d="M20 66l40-24 40 24z" fill="#8a8f98"/><path d="M110 100q20-30 50-20" stroke="#4a8f5a" stroke-width="6" fill="none"/>',
 "reefrel": '<rect width="200" height="120" fill="#c9e6f2"/><g stroke="#fff" stroke-width="3" fill="#ff8a6b"><circle cx="60" cy="70" r="16"/><circle cx="120" cy="70" r="16" fill="#23805F"/></g><path d="M76 70h28" stroke="#23282d" stroke-width="4" stroke-dasharray="4 5"/>',
 "oceanhome": '<rect width="200" height="120" fill="#e3f0f5"/><rect x="30" y="50" width="70" height="52" rx="6" fill="#fff" stroke="#2f6f8f" stroke-width="4"/><path d="M36 76q16-12 32 0t30 0v20H36z" fill="#3a9bc8"/><circle cx="148" cy="60" r="22" fill="#2b86b4"/><path d="M130 56q18 8 36-4" stroke="#bfe6ff" stroke-width="3" fill="none"/>',
})
def lab_art(k):''')

rep("PROJECTS = [", '''LABS_T3 = [
 {"n": 1, "slug": "o1-rockpool-survival", "kind": "lab", "code": "O1", "art": "rockpool", "live": True, "pdf": "o1-rockpool-survival.pdf",
  "t": {"en": "Rockpool Survival", "es": "Supervivencia en la poza"}, "q": {"en": "How does exposure time affect water loss in three fictional intertidal animal types?", "es": "¿Cómo afecta el tiempo de exposición a la pérdida de agua en tres tipos de animal intermareal ficticios?"}},
 {"n": 2, "slug": "h7-shelter-from-the-drying-air", "kind": "hands", "code": "H7", "art": "shelter", "pdf": "h7-shelter-from-the-drying-air.pdf",
  "t": {"en": "Shelter from the Drying Air", "es": "Refugio del aire seco"}, "q": {"en": "How does shelter change drying in a safe, non-living model of a shore animal?", "es": "¿Cómo cambia el refugio la desecación en un modelo seguro y no vivo de un animal de la orilla?"}},
 {"n": 3, "slug": "o2-reef-heatwatch", "kind": "lab", "code": "O2", "art": "reef", "pdf": "o2-reef-heatwatch.pdf",
  "t": {"en": "Reef Heatwatch", "es": "Vigilancia del calor del arrecife"}, "q": {"en": "How does sustained temperature affect symbiotic-algae retention in a fictional coral colony?", "es": "¿Cómo afecta la temperatura sostenida a la retención de algas simbióticas en una colonia de coral ficticia?"}},
 {"n": 4, "slug": "h8-build-a-reef-relationship", "kind": "hands", "code": "H8", "art": "reefrel", "pdf": "h8-build-a-reef-relationship.pdf",
  "t": {"en": "Build a Reef Relationship", "es": "Construye una relación del arrecife"}, "q": {"en": "How can a model show a partnership between a coral and its algae?", "es": "¿Cómo puede un modelo mostrar una asociación entre un coral y sus algas?"}},
 {"n": 5, "slug": "o3-fishery-futures", "kind": "lab", "code": "O3", "art": "fishery", "pdf": "o3-fishery-futures.pdf",
  "t": {"en": "Fishery Futures", "es": "El futuro de la pesca"}, "q": {"en": "How does harvest fraction affect a model fish population and cumulative catch over ten years?", "es": "¿Cómo afecta la fracción de captura a una población de peces a escala y a la captura acumulada durante diez años?"}},
 {"n": 6, "slug": "h9-an-ocean-connection-at-home", "kind": "hands", "code": "H9", "art": "oceanhome", "pdf": "h9-an-ocean-connection-at-home.pdf",
  "t": {"en": "An Ocean Connection at Home", "es": "Una conexión con el océano en casa"}, "q": {"en": "How is everyday life at home connected to the ocean?", "es": "¿Cómo se conecta la vida cotidiana en casa con el océano?"}},
]

PROJECTS = [''')
rep('live = t["id"] in (1, 2)', 'live = t["id"] in (1, 2, 3)')
rep('''2: ("Term 2 · Freshwater"''', '''3: ("Term 3 · Ocean", "Trimestre 3 · Océano", "How do ocean ecosystems respond to heat, harvest and change? Six weekly homework tasks, alternating a digital Discovery Lab and a matching hands-on practical.", "¿Cómo responden los ecosistemas oceánicos al calor, a la pesca y al cambio? Seis tareas semanales que alternan un Laboratorio de descubrimiento digital y una práctica manual a juego."),
      2: ("Term 2 · Freshwater"''')
rep("term_page(2, LABS_T2); placeholders(1, LABS_T1); placeholders(2, LABS_T2)", "term_page(2, LABS_T2); term_page(3, LABS_T3); placeholders(1, LABS_T1); placeholders(2, LABS_T2); placeholders(3, LABS_T3)")
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")

# -*- coding: utf-8 -*-
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_pages.py")
s = open(p, encoding="utf-8").read()


def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)


# 1 hub tiles -> photos
rep("def tile_icon(kind):\n    return f'<svg", '''TILE_PHOTO = {"concept": ("earth", "Planet Earth from space"), "syllabus": ("valley", "A mountain valley and still lake"), "project": ("students", "Students sampling a stream"), "lab": ("lab", "A scientist at a microscope")}
def tile_icon(kind):
    n, alt = TILE_PHOTO[kind]
    return f'<img class="olp-tile__ic olp-tile__ph" src="../../assets/photos/{n}.jpg" alt="{alt}" loading="lazy">'
def tile_icon_svg(kind):
    return f'<svg''')

# 2 laboratory term tiles
rep('''inner = f'<div class="olp-tile__ic" style="height:90px;background:linear-gradient(135deg,{t["color"]},#0f3d2e);display:grid;place-items:center;color:#fff;font:800 2.4rem var(--font-display)">T{t["id"]}</div>''',
    '''inner = f'<img class="olp-tile__ic olp-tile__ph" src="../../../assets/photos/{["land-mountain","fresh-lake","ocean-reef","people-solar"][t["id"]-1]}.jpg" alt="" loading="lazy">''')

# 3 concept scene -> photo panels
i = s.index('    hot_html = "".join(f\'<button type="button" class="olp-hot"')
j = s.index("\n", i)
new = '''    PH = ["land-mountain", "fresh-lake", "ocean-reef", "people-solar"]
    hot_html = "".join(f'<div class="olp-pp"><img src="../../../assets/photos/{PH[i-1]}.jpg" alt="" loading="lazy"><button type="button" class="olp-hot" data-t="{i}" style="left:50%;top:82%" aria-pressed="{"true" if i == 1 else "false"}" aria-controls="olp-detail"><span data-lang="en">T{i} {TERMS[i-1]["name"]["en"]}</span><span data-lang="es" hidden>T{i} {TERMS[i-1]["name"]["es"]}</span></button></div>' for i, x, y in hot)'''
s = s[:i] + new + s[j:]
rep('<div class="olp-scene">{scene}{hot_html}</div>', '<div class="olp-scene olp-scene--ph"><div class="olp-pgrid">{hot_html}</div></div>')

# 4 project: how it works
steps = [
 ("Student curiosity and ownership", "Curiosidad y autonomía del estudiante",
  "The starting point is always something the student is genuinely interested in. Students explore their own interests, discuss ideas in lessons, and the teacher helps turn them into focused, realistic scientific questions. Students have considerable freedom, provided the project connects with the course and involves meaningful scientific thinking.",
  "El punto de partida es siempre algo que interesa de verdad al estudiante. Exploran sus propios intereses, comentan ideas en clase y el profesor les ayuda a convertirlos en preguntas científicas concretas y realistas. Tienen mucha libertad, siempre que el proyecto se conecte con el curso e implique pensamiento científico real."),
 ("Learning through the scientific method", "Aprender con el método científico",
  "Every project follows the scientific method, adapted to age, level and chosen investigation: ask questions, research, predict, plan, gather evidence, find patterns, analyse, conclude and reflect. It does not have to be a lab experiment. It can be fieldwork, observation, interviews, data analysis, comparisons, model building or practical experiments.",
  "Todo proyecto sigue el método científico, adaptado a la edad, el nivel y la investigación elegida: preguntar, investigar, predecir, planificar, reunir evidencia, hallar patrones, analizar, concluir y reflexionar. No tiene que ser un experimento de laboratorio: puede ser trabajo de campo, observación, entrevistas, análisis de datos, comparaciones, maquetas o experimentos prácticos."),
 ("Flexibility in the final product", "Flexibilidad en el producto final",
  "Students choose how to communicate their findings: documentary, video, presentation, scientific report, poster, physical model, photo journal or field notebook. The format should suit the investigation and the student. The quality of scientific thinking and understanding is assessed, not the ability to produce a professionally edited video.",
  "Los estudiantes eligen cómo comunicar sus hallazgos: documental, vídeo, presentación, informe científico, póster, maqueta, diario fotográfico o cuaderno de campo. El formato debe ajustarse a la investigación y al estudiante. Se evalúa la calidad del pensamiento y la comprensión científica, no la habilidad para editar un vídeo profesional."),
 ("Authentic student work and AI", "Trabajo auténtico y uso de IA",
  "The project must represent the student's own thinking, investigation, understanding and conclusions. Where school policy permits, students may use AI to understand concepts or explore ideas, but AI must not generate the work they submit. Photos, measurements, observations, drafts, discussions and reflections show genuine involvement as the investigation develops.",
  "El proyecto debe reflejar el pensamiento, la investigación, la comprensión y las conclusiones del propio estudiante. Si la política del colegio lo permite, pueden usar IA para entender conceptos o explorar ideas, pero la IA no debe generar el trabajo entregado. Fotos, mediciones, observaciones, borradores, conversaciones y reflexiones muestran la participación real a lo largo de la investigación."),
 ("Organisation in the LMS", "Organización en el LMS",
  "Each course has a dedicated project module with the overall instructions, the detailed assessment rubric and five separate milestone assignments. Everything is available from the beginning, and students submit the completed project through the main project assignment.",
  "Cada curso tiene un módulo de proyecto con las instrucciones generales, la rúbrica detallada y cinco tareas de hito independientes. Todo está disponible desde el principio y los estudiantes entregan el proyecto final en la tarea principal del proyecto."),
]
cards = "".join(
    '<div class="olp-card"><span class="olp-num">%d</span><h3>{T("%s", "%s")}</h3><p>{T("%s", "%s")}</p></div>' % (n, a, b, c, d)
    for n, (a, b, c, d) in zip([1, 2, 4, 6, 8], steps))
ms = [
 ("Question and curiosity", "Pregunta y curiosidad", "Choose a topic, develop an investigation question and explain the motivation behind it.", "Elegir un tema, formular una pregunta de investigación y explicar qué la motiva."),
 ("Research, prediction and planning", "Investigación, predicción y planificación", "Build background knowledge, make a hypothesis or prediction where appropriate, and design the investigation.", "Desarrollar conocimientos previos, plantear una hipótesis o predicción cuando proceda y diseñar la investigación."),
 ("Investigation and evidence", "Investigación y evidencia", "Carry out the investigation and collect authentic evidence: observations, measurements, photographs or data.", "Realizar la investigación y reunir evidencia auténtica: observaciones, mediciones, fotografías o datos."),
 ("Analysis and interpretation", "Análisis e interpretación", "Organise the evidence, identify patterns, explain findings and begin the final product.", "Organizar la evidencia, identificar patrones, explicar los hallazgos y empezar el producto final."),
 ("Conclusion and reflection", "Conclusión y reflexión", "Answer the original question, evaluate limitations, suggest improvements and prepare the final product.", "Responder a la pregunta original, evaluar las limitaciones, proponer mejoras y preparar el producto final."),
]
mh = "".join('<li><b>{T("Milestone %d: %s", "Hito %d: %s")}</b><span>{T("%s", "%s")}</span></li>' % (i + 1, a, i + 1, b, c, d) for i, (a, b, c, d) in enumerate(ms))
rb = [("Scientific thinking and scientific method", "Pensamiento científico y método científico", 25), ("Evidence and research", "Evidencia e investigación", 20), ("Course-specific scientific understanding", "Comprensión científica propia del curso", 20), ("Analysis and conclusion", "Análisis y conclusión", 15), ("Reflection and improvement", "Reflexión y mejora", 10), ("Communication and authentic student voice", "Comunicación y voz auténtica del estudiante", 5), ("Project process and milestones", "Proceso del proyecto e hitos", 5)]
rbh = "".join('<tr><td>{T("%s", "%s")}</td><td><div class="olp-wt"><i style="width:%d%%"></i></div></td><td><b>%d%%</b></td></tr>' % (a, b, w * 4, w) for a, b, w in rb)

sec = '''
<section>
  <h2 class="olp-h2">{T("How the science course projects work", "Cómo funcionan los proyectos del curso de ciencias")}</h2>
  <p class="olp-sub">{T("One independent science project per term, connected to the content students study. The aim: experience what it is like to work as a scientist, building curiosity, independence, critical thinking and scientific understanding. The PDF has the full detail.", "Un proyecto científico independiente por trimestre, conectado con los contenidos que estudian. El objetivo: vivir cómo trabaja un científico, desarrollando curiosidad, autonomía, pensamiento crítico y comprensión científica. El PDF tiene todo el detalle.")}</p>
  <div class="olp-grid olp-grid--3">''' + cards + '''</div>
  <div class="olp-card olp-how"><span class="olp-num">3</span><h3>{T("Progressive development through five milestones", "Desarrollo progresivo en cinco hitos")}</h3><p>{T("Instead of one large independent task, the process is divided into five manageable milestones, normally about two weeks apart. They are not five separate assignments: they are progressive stages of the same investigation. Each one lets the teacher review progress, give individual feedback and help the student overcome difficulties before moving on.", "En lugar de una tarea grande e independiente, el proceso se divide en cinco hitos manejables, normalmente separados unas dos semanas. No son cinco tareas distintas: son etapas progresivas de la misma investigación. Cada hito permite al profesor revisar el avance, dar retroalimentación individual y ayudar a superar dificultades antes de seguir.")}</p>
  <ol class="olp-mslist">''' + mh + '''<li class="olp-mslist__final"><b>{T("Final project submission", "Entrega final del proyecto")}</b><span>{T("Bring the five stages together and communicate the completed investigation.", "Reunir las cinco etapas y comunicar la investigación completa.")}</span></li></ol></div>
  <div class="olp-card olp-how"><span class="olp-num">5</span><h3>{T("Assessment", "Evaluación")}</h3><p>{T("Students receive a detailed rubric at the start so they know exactly what is expected. Each criterion has five clearly defined performance levels with specific descriptors.", "Los estudiantes reciben una rúbrica detallada al empezar, para saber exactamente qué se espera. Cada criterio tiene cinco niveles de desempeño claramente definidos con descriptores específicos.")}</p>
  <table class="olp-wtab"><tbody>''' + rbh + '''<tr class="olp-wtab__tot"><td>{T("Total", "Total")}</td><td></td><td><b>100%</b></td></tr></tbody></table></div>
  <div class="olp-grid olp-grid--3" style="margin-top:1rem"><div class="olp-card olp-hrs"><span class="olp-badge" style="justify-self:start">{T("Junior High", "Secundaria inicial")}</span><b class="olp-big">5-10 {T("hours", "horas")}</b><p>{T("Total workload across the term, including milestones and final submission.", "Carga total durante el trimestre, incluidos los hitos y la entrega final.")}</p></div><div class="olp-card olp-hrs"><span class="olp-badge" style="justify-self:start">{T("US Diploma High School", "Bachillerato del Diploma de EE. UU.")}</span><b class="olp-big">15-20 {T("hours", "horas")}</b><p>{T("Greater independence, scientific depth, research and analysis.", "Mayor autonomía, profundidad científica, investigación y análisis.")}</p></div><div class="olp-card olp-hrs"><span class="olp-badge" style="justify-self:start">{T("Deadline", "Fecha límite")}</span><b class="olp-big">{T("1 week before the end", "1 semana antes del final")}</b><p>{T("The final project is normally submitted one week before the end of the course.", "El proyecto final se entrega normalmente una semana antes del final del curso.")}</p></div></div>
  <div class="olp-card olp-how"><h3>{T("Why it matters", "Por qué importa")}</h3><p>{T("Beyond scientific knowledge, projects teach students to manage their time, take responsibility for their learning, investigate independently, respond to feedback, solve problems and communicate findings. The goal is for students to finish feeling they investigated something meaningful to them, not just completed another school assignment.", "Más allá del conocimiento científico, los proyectos enseñan a gestionar el tiempo, asumir la responsabilidad del aprendizaje, investigar con autonomía, responder a la retroalimentación, resolver problemas y comunicar hallazgos. La meta es que terminen sintiendo que investigaron algo significativo para ellos, no que cumplieron otra tarea escolar más.")}</p></div>
</section>
'''
marker = '</section>\n\n<section>\n  <h2 class="olp-h2">{T("Four weeks, five milestones, one showcase"'
rep(marker, "</section>\n" + sec + '\n<section>\n  <h2 class="olp-h2">{T("Four weeks, five milestones, one showcase"')
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")

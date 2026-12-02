# -*- coding: utf-8 -*-
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_pages.py")
s = open(p, encoding="utf-8").read()


def sub(start, en, es):
    global s
    key = '{T("' + start
    i = s.index(key)
    j = s.index('")}', i) + 3
    s = s[:i] + '{T("%s", "%s")}' % (en, es) + s[j:]


sub("Understand life. Investigate change. Make informed choices. A journey",
    "Understand life. Investigate change. Make informed choices.",
    "Comprende la vida. Investiga el cambio. Toma decisiones informadas.")
sub("Our Living Planet is a pre-IGCSE ecology",
    "A pre-IGCSE ecology and environmental science elective over Zoom: practical investigations and evidence-based decisions.",
    "Optativa Pre-IGCSE de ecología y ciencias ambientales por Zoom: investigaciones prácticas y decisiones basadas en evidencia.")
sub("From 7 June 2027, ordinary live group delivery",
    "From 7 June 2027: recorded guidance, milestones and 15-minute one-to-one Zoom tutorials replace live group lessons.",
    "Desde el 7 de junio de 2027: guía grabada, hitos y tutorías individuales de 15 minutos por Zoom sustituyen a las clases grupales en directo.")
sub("A four-week guided project block from 7 June 2027. Students choose",
    "A four-week guided project from 7 June 2027: one question, five milestones, a documentary and a short oral defence.",
    "Un proyecto guiado de cuatro semanas desde el 7 de junio de 2027: una pregunta, cinco hitos, un documental y una breve defensa oral.")
sub("One independent science project per term",
    "One independent project per term: think and work like a scientist.",
    "Un proyecto independiente por trimestre: piensa y trabaja como un científico.")
sub("Every term has three Discovery Labs",
    "Three Discovery Labs and three Hands-on Practicals each term, alternating weekly.",
    "Tres Laboratorios de descubrimiento y tres Prácticas manuales por trimestre, alternándose cada semana.")
sub("Milestones mean students never submit everything at once.",
    "Tap a milestone to see what it asks for.",
    "Toca un hito para ver qué se pide.")
sub("Each milestone is worth 10 points",
    "Milestones: one third of the grade. Final: two thirds. Try it.",
    "Hitos: un tercio de la nota. Final: dos tercios. Pruébalo.")
sub("Twelve prepared options across",
    "Twelve ready options, or propose your own. Safe, testable and approved.",
    "Doce opciones listas, o propón la tuya. Segura, comprobable y aprobada.")
sub("Students can choose a different project",
    "Same milestones and rubric. Safe question approved in week 1.",
    "Mismos hitos y rúbrica. Pregunta segura aprobada en la semana 1.")
sub("Instead of one large independent task",
    "Five manageable stages, about two weeks apart. They are stages of one investigation, each with teacher feedback.",
    "Cinco etapas manejables, separadas unas dos semanas. Son etapas de una sola investigación, cada una con retroalimentación del profesor.")
sub("Students receive a detailed rubric at the start",
    "A detailed rubric from day one, with five performance levels per criterion.",
    "Una rúbrica detallada desde el primer día, con cinco niveles de desempeño por criterio.")
sub("Beyond scientific knowledge, projects teach",
    "Students manage time, own their learning, respond to feedback and communicate findings.",
    "Los estudiantes gestionan su tiempo, asumen su aprendizaje, responden a la retroalimentación y comunican sus hallazgos.")
sub("The starting point is always something",
    "Starts from something the student cares about, turned into a focused, realistic question.",
    "Parte de algo que importa al estudiante, convertido en una pregunta concreta y realista.")
sub("Every project follows the scientific method",
    "Question, predict, plan, gather evidence, analyse, conclude, reflect. Fieldwork, models or experiments.",
    "Preguntar, predecir, planificar, reunir evidencia, analizar, concluir, reflexionar. Trabajo de campo, maquetas o experimentos.")
sub("Students choose how to communicate their findings",
    "Documentary, video, report, poster, model or field notebook. Thinking is assessed, not editing.",
    "Documental, vídeo, informe, póster, maqueta o cuaderno de campo. Se evalúa el pensamiento, no la edición.")
sub("The project must represent the student",
    "The work is the student's own. AI may help explain ideas but never produces the submission.",
    "El trabajo es del estudiante. La IA puede ayudar a entender ideas, pero nunca genera lo entregado.")
sub("Each course has a dedicated project module",
    "One project module: instructions, rubric and five milestone assignments from the start.",
    "Un módulo de proyecto: instrucciones, rúbrica y cinco tareas de hito desde el principio.")
sub("Total workload across the term",
    "Total across the term.",
    "Total durante el trimestre.")
sub("Greater independence, scientific depth",
    "More independence and depth.",
    "Más autonomía y profundidad.")
sub("The final project is normally submitted",
    "Final project submission.",
    "Entrega del proyecto final.")
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")

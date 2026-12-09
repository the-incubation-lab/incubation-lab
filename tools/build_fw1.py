# -*- coding: utf-8 -*-
"""Builds FW1 "Five Living Neighbours", a hands-on fieldwork practical (no simulation) for Term 1 (Land).
Students find five organisms in a garden or park, photograph them, research them at home, answer questions,
generate a PDF (with their photos) and record a 1-minute video. Run: python tools/build_fw1.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_pages import shell, T, write, BASE

CRED = json.load(open(os.path.join(BASE, "assets", "photos", "credits.json"), encoding="utf-8"))
def credit(k):
    c = CRED.get(k, {})
    return f'{c.get("author","")} &middot; <a href="{c.get("page","#")}" target="_blank" rel="noopener">{c.get("licence","")}</a>'

STEPS = [
 ("students", "Go outside", "Sal afuera",
  "Go to your garden, a school ground or a local park with an adult's permission. Stay on paths and away from water and roads.",
  "Ve a tu jardín, al patio del colegio o a un parque cercano con permiso de un adulto. Quédate en los caminos y lejos del agua y las carreteras."),
 ("lawn", "Find five living things", "Encuentra cinco seres vivos",
  "Choose five organisms: plants, animals, fungi or a mix. Look closely: under leaves, on bark, in the grass.",
  "Elige cinco organismos: plantas, animales, hongos o una mezcla. Mira de cerca: bajo las hojas, en la corteza, en la hierba."),
 ("willow", "Photograph and note", "Fotografía y anota",
  "Take one clear photo of each and note where you found it. Never pick, catch or disturb anything: photos only.",
  "Haz una foto clara de cada uno y anota dónde lo encontraste. Nunca arranques, atrapes ni molestes nada: solo fotos."),
 ("tussock", "Research at home", "Investiga en casa",
  "At home, find out each organism's name and one interesting fact. Use a field guide, a trusted website or an app such as iNaturalist.",
  "En casa, averigua el nombre de cada organismo y un dato interesante. Usa una guía de campo, una web fiable o una app como iNaturalist."),
]

def page():
    steps = ""
    for i, (ph, te, ts, de, ds) in enumerate(STEPS, 1):
        steps += f'''<figure class="fw-step"><div class="fw-step__img"><img src="../../../../../assets/photos/{ph}.jpg" alt="" loading="lazy"><span class="fw-step__n">{i}</span></div>
<figcaption><h3>{T(te, ts)}</h3><p>{T(de, ds)}</p><small class="fw-cred">{T("Photo", "Foto")}: {credit(ph)}</small></figcaption></figure>'''
    body = f"""
<section class="olp-hero">
  <span class="olp-badge">{T("Hands-on Practical · Fieldwork", "Práctica manual · Trabajo de campo")}</span>
  <h1>FW1 &middot; <em>{T("Five Living Neighbours", "Cinco vecinos vivos")}</em></h1>
  <p>{T("Which living things share your garden or local park, and how does each one survive there?", "¿Qué seres vivos comparten tu jardín o tu parque, y cómo sobrevive cada uno allí?")}</p>
  <div class="olp-pills"><span class="olp-pill">{T("Term 1 · Land", "Trimestre 1 · Tierra")}</span><span class="olp-pill">{T("Outdoors + at home", "Al aire libre + en casa")}</span><span class="olp-pill">{T("About 60 minutes", "Unos 60 minutos")}</span></div>
</section>

<section class="fw-sec">
  <h2 class="olp-h2">{T("What you will do", "Qué vas a hacer")}</h2>
  <div class="fw-steps">{steps}</div>
  <p class="olp-note">{T("No simulation this time: you are the scientist in the field. Fill in the boxes below as you go; your work is saved on this device.", "Esta vez no hay simulación: tú eres el científico en el campo. Rellena las casillas mientras avanzas; tu trabajo se guarda en este dispositivo.")}</p>
</section>

<section class="fw-sec">
  <h2 class="olp-h2">{T("1. About your site", "1. Sobre tu lugar")}</h2>
  <div class="fw-card fw-grid2">
    <label>{T("Your name", "Tu nombre")}<input id="f-name" data-save autocomplete="given-name"></label>
    <label>{T("Date", "Fecha")}<input id="f-date" type="date" data-save></label>
    <label>{T("Where did you go? (garden, park...)", "¿Adónde fuiste? (jardín, parque...)")}<input id="f-site" data-save></label>
    <label>{T("Weather and time of day", "Tiempo y hora del día")}<input id="f-weather" data-save></label>
  </div>
</section>

<section class="fw-sec">
  <h2 class="olp-h2">{T("2. Your five organisms", "2. Tus cinco organismos")}</h2>
  <div id="orgs" class="fw-orgs"></div>
</section>

<section class="fw-sec">
  <h2 class="olp-h2">{T("3. Think like a scientist", "3. Piensa como un científico")}</h2>
  <div class="fw-card" id="qs"></div>
</section>

<section class="fw-sec">
  <h2 class="olp-h2">{T("4. Generate your evidence", "4. Genera tu evidencia")}</h2>
  <div class="fw-card">
    <p id="fw-missing" class="fw-missing" role="status"></p>
    <div class="olp-btnrow"><button class="btn btn--signal" id="fw-pdf" type="button">{T("Generate PDF with my photos", "Generar PDF con mis fotos")}</button>
    <button class="btn" id="fw-clear" type="button">{T("Clear saved work", "Borrar el trabajo guardado")}</button></div>
  </div>
</section>

<section class="fw-sec">
  <h2 class="olp-h2">{T("5. Record a 1-minute video", "5. Graba un vídeo de 1 minuto")}</h2>
  <div class="fw-card fw-video">
    <ul class="fw-list">
      <li>{T("Film the place where you found your organisms (a slow pan is perfect).", "Graba el lugar donde encontraste tus organismos (un barrido lento es perfecto).")}</li>
      <li>{T("Appear in the video or narrate it: name at least three organisms and one thing you found out.", "Aparece en el vídeo o nárralo: nombra al menos tres organismos y una cosa que descubriste.")}</li>
      <li>{T("Keep it to about 1 minute. A phone or tablet is fine.", "Que dure alrededor de 1 minuto. Un móvil o una tableta sirven.")}</li>
      <li>{T("Do not film other people or their homes without permission.", "No grabes a otras personas ni sus casas sin permiso.")}</li>
    </ul>
    <label>{T("Video file name or link (so your teacher can match it)", "Nombre del archivo o enlace del vídeo (para que tu profesor lo relacione)")}<input id="f-video" data-save></label>
  </div>
</section>

<section class="fw-sec">
  <h2 class="olp-h2">{T("6. Upload to Learning Lab", "6. Súbelo a Learning Lab")}</h2>
  <div class="fw-card fw-upload">
    <div><b>1</b>{T("Your PDF (required)", "Tu PDF (obligatorio)")}</div>
    <div><b>2</b>{T("Your 1-minute video (required)", "Tu vídeo de 1 minuto (obligatorio)")}</div>
    <div><b>3</b>{T("Your original photos (optional)", "Tus fotos originales (opcional)")}</div>
  </div>
</section>
"""
    css = """
<style>
.fw-sec{margin:2.2rem 0}
.fw-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:1rem}
.fw-step{margin:0;background:#fff;border:1px solid #e4e1d8;border-radius:16px;overflow:hidden}
.fw-step__img{position:relative;aspect-ratio:4/3}.fw-step__img img{width:100%;height:100%;object-fit:cover;display:block}
.fw-step__n{position:absolute;left:.7rem;top:.7rem;width:2.2rem;height:2.2rem;border-radius:50%;background:#DD0426;color:#fff;display:grid;place-items:center;font-weight:800}
.fw-step figcaption{padding:.8rem 1rem 1rem}.fw-step h3{margin:0 0 .3rem}.fw-step p{margin:0 0 .4rem}
.fw-cred{color:#777;font-size:.72rem}.fw-cred a{color:inherit}
.fw-card{background:#fff;border:1px solid #e4e1d8;border-radius:16px;padding:1.1rem 1.2rem}
.fw-card label{display:grid;gap:.3rem;font-weight:700;margin:.5rem 0}
.fw-card input,.fw-card textarea,.fw-card select{font:inherit;font-weight:400;padding:.6rem .7rem;border:1px solid #cfcabd;border-radius:10px;width:100%;box-sizing:border-box;background:#fff}
.fw-card textarea{min-height:4.5rem;resize:vertical}
.fw-grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:0 1rem}
.fw-orgs{display:grid;gap:1rem}
.fw-org{display:grid;grid-template-columns:minmax(200px,260px) 1fr;gap:1.1rem}
@media(max-width:640px){.fw-org{grid-template-columns:1fr}}
.fw-org h3{margin:0 0 .2rem;grid-column:1/-1}
.fw-photo{border:2px dashed #cfcabd;border-radius:14px;aspect-ratio:4/3;display:grid;place-items:center;text-align:center;cursor:pointer;overflow:hidden;background:#F6F4ED;position:relative;color:#555;font-weight:700;padding:.5rem}
.fw-photo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fw-photo:focus-within{outline:3px solid #DD0426;outline-offset:2px}
.fw-photo input{position:absolute;opacity:0;width:1px;height:1px}
.fw-photo.is-set span{display:none}
.fw-photo.pop{animation:fwpop .35s}
@keyframes fwpop{50%{transform:scale(1.03)}}
.fw-missing{margin:0 0 .8rem;font-weight:700;color:#DD0426;min-height:1.2em}
.fw-missing.ok{color:#1b7a3a}
.fw-list{margin:0 0 .6rem;padding-left:1.2rem}.fw-list li{margin:.3rem 0}
.fw-upload{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.8rem}
.fw-upload div{display:flex;gap:.6rem;align-items:center;font-weight:700}
.fw-upload b{width:2rem;height:2rem;border-radius:50%;background:#000;color:#fff;display:grid;place-items:center;flex:none}
.shake{animation:fwshake .35s}@keyframes fwshake{25%{transform:translateX(-4px)}75%{transform:translateX(4px)}}
[data-reduced-motion=on] .shake,[data-reduced-motion=on] .fw-photo.pop{animation:none}
</style>
<script src="../../../../../engine/vendor/jspdf.umd.min.js"></script>
"""
    script = open(os.path.join(os.path.dirname(__file__), "fw1-script.js"), encoding="utf-8").read()
    html = shell(5, "FW1 Five Living Neighbours", "FW1 Cinco vecinos vivos", body,
                 [("../", "&larr; Term 1 practicals", "&larr; Prácticas del Trimestre 1")], script=script)
    html = html.replace("</head>", css + "</head>", 1)
    write("laboratory/term-1/fw1-five-living-neighbours/activity.html", html)

if __name__ == "__main__":
    page(); print("FW1 built")

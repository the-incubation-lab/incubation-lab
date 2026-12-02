# -*- coding: utf-8 -*-
"""Generates the Our Living Planet course pages (everything except the Snowline Secrets lab itself).
Run:  python tools/build_pages.py     (from the incubation-lab folder)
All pages share the Discovery Lab engine (engine/) and assets/olp.css, so a course folder can be moved as-is."""
import json, os, shutil

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COURSE = os.path.join(BASE, "courses", "our-living-planet")
DL = r"C:\Users\dugue\Downloads"

def T(en, es, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-lang="en">{en}</{tag}><{tag}{c} data-lang="es" hidden>{es}</{tag}>'

def shell(depth, title_en, title_es, body, crumbs, script="", engine_extra=""):
    root = "../" * depth
    crumb_html = ""
    for href, en, es in crumbs:
        crumb_html += f'<a class="eyebrow" href="{href}" style="text-decoration:none" data-lang="en">{en}</a><a class="eyebrow" href="{href}" style="text-decoration:none" data-lang="es" hidden>{es}</a>'
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="biology" data-age-band="secondary" data-tint="paper" data-text-size="m">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title_en} - Incubation Lab</title>
<link rel="stylesheet" href="{root}engine/style.css?v=38">
<link rel="stylesheet" href="{root}assets/olp.css?v=1">
<link rel="stylesheet" href="{root}assets/premium.css?v=5">
<script src="{root}assets/premium.js?v=7" defer></script>
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><circle cx='32' cy='32' r='27' fill='none' stroke='%2323805F' stroke-width='4'/><ellipse cx='32' cy='36' rx='11' ry='14' fill='%23E3B230'/></svg>">
<script>
(function(){{try{{var p=JSON.parse(localStorage.getItem('dl-a11y-v1')||'{{}}');var r=document.documentElement;
if(p.textSize)r.setAttribute('data-text-size',p.textSize);if(p.tint)r.setAttribute('data-tint',p.tint);if(p.dyslexia)r.setAttribute('data-dyslexia','on');
if(p.motion==='on')r.setAttribute('data-reduced-motion','on');else if(p.motion==='off')r.setAttribute('data-reduced-motion','off');}}catch(e){{}}}})();
</script>
</head>
<body>
<a class="skip-link" href="#main" data-lang="en">Skip to content</a>
<a class="skip-link" href="#main" data-lang="es" hidden>Ir al contenido</a>
<header class="site-head">
  <div class="shell site-head__inner">
    <a class="wordmark" href="{root}">
      <svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="27" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".28"/><ellipse cx="32" cy="36" rx="11" ry="14" fill="var(--signal)"/><circle cx="32" cy="32" r="2.5" fill="currentColor"/></svg>
      <span class="wordmark__text">Incubation&nbsp;Lab</span><span class="by" style="font:700 .72rem var(--font-ui,sans-serif);opacity:.75;margin-left:.5rem;white-space:nowrap">by Diego Urrutia Guevara</span>
    </a>
    {crumb_html}
  </div>
</header>
<main id="main" class="shell olp-main">
{body}
</main>
<footer class="site-foot">
  <div class="shell site-foot__inner">
    <span data-lang="en">Our Living Planet &middot; Incubation Lab preview &middot; Crimson Global Academy course proposal (discussion draft) &middot; by Diego Urrutia Guevara</span>
    <span data-lang="es" hidden>Nuestro planeta vivo &middot; Vista previa de Incubation Lab &middot; Propuesta de curso de Crimson Global Academy (borrador de debate) &middot; by Diego Urrutia Guevara</span>
  </div>
</footer>
<script type="module">
import {{ getLang }} from "{root}engine/i18n.js?v=10";
import "{root}engine/accessibility.js?v=21";
import "{root}engine/weather.js?v=1";
const ES = getLang() === "es";
const X = o => (typeof o === "string" ? o : (ES ? o.es : o.en));
window.__X = X; window.__ES = ES;
{script}
</script>
</body>
</html>
"""

def write(rel, html):
    p = os.path.join(COURSE, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(html)

# ---------------------------------------------------------------- icons / scenes
def grad(id_, a, b):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'

TILE_SCENE = {
 "concept": '<rect width="200" height="120" fill="#2aa6d4"/><circle cx="100" cy="60" r="46" fill="#1d6fb0"/><path d="M70 40q16-14 34-6 8 12-6 20-14 4-18 16-12-8-10-30zM104 78q18-8 26 4 2 12-14 14-10-4-12-18z" fill="#4aa85a"/><path d="M60 52q40-30 80 0" stroke="#fff" stroke-width="3" fill="none" opacity=".6"/><circle cx="160" cy="26" r="12" fill="#ffd24d"/><g fill="#fff"><circle cx="30" cy="24" r="1.6"/><circle cx="52" cy="100" r="1.6"/><circle cx="168" cy="96" r="1.6"/><circle cx="18" cy="70" r="1.6"/></g>',
 "syllabus": '<rect width="200" height="120" fill="#e3f0f5"/><g><rect x="14" y="20" width="40" height="80" rx="6" fill="#4aa85a"/><rect x="58" y="20" width="40" height="80" rx="6" fill="#2aa6d4"/><rect x="102" y="20" width="40" height="80" rx="6" fill="#1d6fb0"/><rect x="146" y="20" width="40" height="80" rx="6" fill="#C9453B"/></g><g fill="#fff" font-family="sans-serif" font-weight="800" font-size="12" text-anchor="middle"><text x="34" y="44">T1</text><text x="78" y="44">T2</text><text x="122" y="44">T3</text><text x="166" y="44">T4</text></g><g stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".85"><path d="M24 60h20M24 72h14M68 60h20M68 72h14M112 60h20M112 72h14M156 60h20M156 72h14"/></g>',
 "project": '<rect width="200" height="120" fill="#fbe9d6"/><path d="M20 98h160" stroke="#8a6a3e" stroke-width="4"/><g><circle cx="40" cy="98" r="9" fill="#C9453B"/><circle cx="82" cy="98" r="9" fill="#E3B230"/><circle cx="124" cy="98" r="9" fill="#4aa85a"/><circle cx="166" cy="98" r="9" fill="#1d6fb0"/></g><path d="M166 90V28l26 8-26 8" fill="#C9453B"/><path d="M166 90V28" stroke="#6b4a2a" stroke-width="3"/><rect x="48" y="34" width="62" height="40" rx="5" fill="#fff" stroke="#8a6a3e" stroke-width="3"/><path d="M58 48h40M58 60h28" stroke="#C9453B" stroke-width="5" stroke-linecap="round"/>',
 "lab": '<rect width="200" height="120" fill="#10384a"/><path d="M82 14h36v34l30 52a10 10 0 0 1-9 15H61a10 10 0 0 1-9-15l30-52z" fill="#bfeaff" opacity=".35" stroke="#bfeaff" stroke-width="3"/><path d="M66 84h68l14 24a6 6 0 0 1-5 8H57a6 6 0 0 1-5-8z" fill="#2aa6d4"/><circle cx="86" cy="96" r="5" fill="#fff"/><circle cx="108" cy="90" r="4" fill="#fff"/><circle cx="120" cy="100" r="3" fill="#fff"/><circle cx="96" cy="70" r="3" fill="#fff" opacity=".7"/><g fill="#ffd24d"><circle cx="32" cy="30" r="3"/><circle cx="170" cy="40" r="3"/><circle cx="160" cy="84" r="2"/></g>',
}
TILE_PHOTO = {"concept": ("earth", "Planet Earth from space"), "syllabus": ("valley", "A mountain valley and still lake"), "project": ("students", "Students sampling a stream"), "lab": ("lab", "A scientist at a microscope")}
def tile_icon(kind):
    n, alt = TILE_PHOTO[kind]
    return f'<img class="olp-tile__ic olp-tile__ph" src="../../assets/photos/{n}.jpg" alt="{alt}" loading="lazy">'
def tile_icon_svg(kind):
    return f'<svg class="olp-tile__ic" style="height:150px" viewBox="0 0 200 120" preserveAspectRatio="xMidYMid slice" role="img" aria-hidden="true">{TILE_SCENE[kind]}</svg>'

def tile_icon_old(kind):
    glyphs = {
        "concept": '<circle cx="100" cy="60" r="34" fill="#fff" opacity=".9"/><path d="M70 60h60M100 28c-18 20-18 44 0 64M100 28c18 20 18 44 0 64" stroke="#23805F" stroke-width="3" fill="none"/><circle cx="130" cy="38" r="8" fill="#E3B230"/>',
        "syllabus": '<rect x="62" y="22" width="76" height="82" rx="8" fill="#fff"/><path d="M74 44h52M74 60h52M74 76h34" stroke="#2f6f8f" stroke-width="5" stroke-linecap="round"/><circle cx="132" cy="94" r="14" fill="#E3B230"/><path d="M126 94l5 5 9-10" stroke="#fff" stroke-width="4" fill="none"/>',
        "project": '<rect x="58" y="26" width="84" height="74" rx="8" fill="#fff"/><rect x="82" y="18" width="36" height="16" rx="6" fill="#C9453B"/><path d="M72 56h30M72 72h56M72 86h42" stroke="#C9453B" stroke-width="5" stroke-linecap="round"/><circle cx="128" cy="52" r="7" fill="#E3B230"/>',
        "lab": '<path d="M86 22h28v30l24 44a10 10 0 0 1-9 14H71a10 10 0 0 1-9-14l24-44z" fill="#fff"/><path d="M72 84h56l10 16a6 6 0 0 1-5 9H67a6 6 0 0 1-5-9z" fill="#3a8c8a"/><circle cx="96" cy="94" r="4" fill="#fff"/><circle cx="112" cy="88" r="3" fill="#fff"/>',
    }
    cols = {"concept": ("#23805F", "#3a8c8a"), "syllabus": ("#2f6f8f", "#3a8c8a"), "project": ("#C9453B", "#E3B230"), "lab": ("#0f3d2e", "#23805F")}
    a, b = cols[kind]
    return f'<svg class="olp-tile__ic" viewBox="0 0 200 120" aria-hidden="true"><defs>{grad("g"+kind, a, b)}</defs><rect width="200" height="120" fill="url(#g{kind})"/>{glyphs[kind]}</svg>'

LAB_ART = {
    "snow": '<rect width="200" height="120" fill="#bfe0f2"/><path d="M0 120V70l40-34 36 28 44-46 50 52 30-24v74z" fill="#8c96a3"/><path d="M120 18l-16 22q16 8 34 0z" fill="#fff"/><path d="M0 120V92q60-18 100-4t100-6v38z" fill="#fff"/><path d="M0 120v-14q60-14 100 0t100-4v18z" fill="#4c9a56"/><circle cx="60" cy="102" r="7" fill="#3f8f4e"/><rect x="98" y="88" width="3" height="16" fill="#c79a1f"/><path d="M140 106l6-10 6 10z" fill="#2a8f9a"/>',
    "tiny": '<rect width="200" height="120" fill="#e3efe0"/><circle cx="60" cy="60" r="40" fill="#fff" stroke="#23805F" stroke-width="5"/><path d="M40 80q20-30 40 0" fill="none" stroke="#3f8f4e" stroke-width="5"/><circle cx="52" cy="58" r="5" fill="#c79a1f"/><circle cx="148" cy="60" r="40" fill="#fff" stroke="#2f6f8f" stroke-width="5"/><path d="M128 84q20-20 40 0M138 70v14M150 66v18M162 72v12" stroke="#2a8f9a" stroke-width="5" fill="none"/>',
    "soil": '<rect width="200" height="120" fill="#cfe6f2"/><rect y="40" width="200" height="80" fill="#8a6f4d"/><rect y="40" width="200" height="14" fill="#4c9a56"/><rect y="74" width="200" height="22" fill="#6b5237"/><rect y="96" width="200" height="24" fill="#4e3b27"/><path d="M60 20v50M100 14v56M140 22v48" stroke="#2f6f8f" stroke-width="4" stroke-dasharray="3 7"/><circle cx="70" cy="64" r="5" fill="#2f6f8f"/><circle cx="110" cy="86" r="5" fill="#2f6f8f"/>',
    "tray": '<rect width="200" height="120" fill="#e8f0f4"/><rect x="30" y="52" width="140" height="52" rx="8" fill="#9fb1bd"/><rect x="40" y="62" width="34" height="32" rx="4" fill="#fff"/><rect x="83" y="62" width="34" height="32" rx="4" fill="#7fa86e"/><rect x="126" y="62" width="34" height="32" rx="4" fill="#d8c79c"/><path d="M60 14v26M100 8v32M140 16v24" stroke="#2f6f8f" stroke-width="4" stroke-dasharray="3 7"/>',
    "bee": '<rect width="200" height="120" fill="#fdf0c8"/><circle cx="100" cy="74" r="26" fill="#f0c53a"/><circle cx="100" cy="74" r="10" fill="#a0521d"/><g fill="#e8645a"><circle cx="100" cy="40" r="14"/><circle cx="62" cy="74" r="14"/><circle cx="138" cy="74" r="14"/><circle cx="100" cy="108" r="14"/></g><ellipse cx="152" cy="34" rx="14" ry="9" fill="#2B3036"/><ellipse cx="152" cy="34" rx="14" ry="9" fill="#f0c53a" opacity=".8" transform="translate(0 0)"/><ellipse cx="146" cy="24" rx="10" ry="6" fill="#fff" opacity=".8"/>',
    "watch": '<rect width="200" height="120" fill="#dcecd3"/><rect y="84" width="200" height="36" fill="#6aa85a"/><circle cx="60" cy="56" r="8" fill="#e8645a"/><circle cx="130" cy="62" r="9" fill="#f0c53a"/><circle cx="160" cy="54" r="7" fill="#c77dd9"/><g transform="translate(86 20)"><circle cx="14" cy="20" r="14" fill="#fff" stroke="#23805F" stroke-width="4"/><circle cx="50" cy="20" r="14" fill="#fff" stroke="#23805F" stroke-width="4"/><rect x="14" y="14" width="36" height="10" fill="#23805F"/></g>',
}
LAB_ART.update({
 "catch": '<rect width="200" height="120" fill="#cfe3ef"/><rect x="20" y="40" width="160" height="70" fill="#7fb06a"/><rect x="30" y="50" width="40" height="30" fill="#e9d8b8"/><path d="M26 52l24-18 24 18z" fill="#b5483a"/><rect x="80" y="62" width="50" height="18" fill="#4a4f57"/><path d="M60 8v30M100 4v34M140 10v28" stroke="#2f6f8f" stroke-width="4" stroke-dasharray="3 7"/><path d="M20 104q80-14 160 0v10H20z" fill="#3a9bc8"/>',
 "pond": '<rect width="200" height="120" fill="#16284a"/><circle cx="160" cy="26" r="14" fill="#f4efe1"/><ellipse cx="100" cy="86" rx="82" ry="24" fill="#2a7f9a"/><path d="M60 82q10-8 20 0t20 0t20 0" stroke="#bfe6ff" stroke-width="3" fill="none"/><path d="M30 104q70-10 140 0" fill="#1c3a2c"/><circle cx="46" cy="30" r="2" fill="#fff"/><circle cx="90" cy="18" r="2" fill="#fff"/><circle cx="126" cy="40" r="2" fill="#fff"/>',
 "stream": '<rect width="200" height="120" fill="#dcecd3"/><path d="M0 70q50-30 100 0t100-10v60H0z" fill="#3a9bc8"/><ellipse cx="60" cy="86" rx="12" ry="5" fill="#7a6a45"/><ellipse cx="124" cy="94" rx="14" ry="5" fill="#7a6a45"/><circle cx="150" cy="30" r="14" fill="#fff" stroke="#23805F" stroke-width="4"/><rect x="160" y="40" width="22" height="6" rx="3" fill="#23805F" transform="rotate(40 160 40)"/>',
 "rainwalk": '<rect width="200" height="120" fill="#e8f0f4"/><path d="M40 20v22M80 12v28M120 22v20M160 14v26" stroke="#2f6f8f" stroke-width="4" stroke-dasharray="3 7"/><rect x="24" y="60" width="152" height="40" rx="6" fill="#9fb1bd"/><path d="M40 82q40-18 80 0t40 0" stroke="#2a8fb5" stroke-width="5" fill="none"/>',
 "pondday": '<rect width="200" height="120" fill="#cfe9f5"/><circle cx="160" cy="26" r="16" fill="#ffe08a"/><ellipse cx="100" cy="86" rx="80" ry="22" fill="#3aa0c8"/><g fill="#3f8f4e"><ellipse cx="70" cy="84" rx="12" ry="5"/><ellipse cx="116" cy="90" rx="14" ry="5"/></g><rect y="100" width="200" height="20" fill="#6aa85a"/>',
 "habitat": '<rect width="200" height="120" fill="#dfeedd"/><path d="M0 76q50-24 100 0t100-8v52H0z" fill="#3a9bc8"/><rect x="20" y="30" width="60" height="30" rx="4" fill="#fff" stroke="#23805F" stroke-width="3"/><path d="M30 40h40M30 50h28" stroke="#23805F" stroke-width="4"/><circle cx="150" cy="40" r="14" fill="#f0c53a"/>',
})
LAB_ART.update({
 "rockpool": '<rect width="200" height="120" fill="#cfe6f2"/><path d="M0 70q40-30 90-10t110 6v64H0z" fill="#cdb98a"/><path d="M0 92q60-22 120-6t80-4v34H0z" fill="#3a9bc8" opacity=".75"/><path d="M40 66q4-22 22-22t22 22z" fill="#d9c9a8" stroke="#6b5a3a" stroke-width="3"/><ellipse cx="120" cy="64" rx="22" ry="9" fill="#e9a0a0" stroke="#a04848" stroke-width="3"/>',
 "reef": '<rect width="200" height="120" fill="#1d6f95"/><path d="M0 100q50-20 100-6t100-8v34H0z" fill="#e8d7a8"/><path d="M40 100q-6-34 6-50M60 100q4-40 18-46M110 100q-4-30 8-42M140 100q8-34 20-40" stroke="#ff8a6b" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="90" cy="40" r="6" fill="#ffe08a"/><circle cx="150" cy="30" r="4" fill="#bfe6ff"/>',
 "fishery": '<rect width="200" height="120" fill="#2b86b4"/><path d="M0 40q50-10 100 0t100-6" stroke="#bfe6ff" stroke-width="3" fill="none"/><g fill="#ffd36e"><path d="M40 70q16-14 32 0q-16 14-32 0zM44 70l-10-8v16z"/><path d="M110 84q16-14 32 0q-16 14-32 0zM114 84l-10-8v16z"/></g><rect x="150" y="20" width="30" height="16" rx="4" fill="#c9453b"/>',
 "shelter": '<rect width="200" height="120" fill="#f1e6c8"/><circle cx="160" cy="28" r="16" fill="#ffe08a"/><path d="M30 100v-34h60v34z" fill="#bfc6cc"/><path d="M20 66l40-24 40 24z" fill="#8a8f98"/><path d="M110 100q20-30 50-20" stroke="#4a8f5a" stroke-width="6" fill="none"/>',
 "reefrel": '<rect width="200" height="120" fill="#c9e6f2"/><g stroke="#fff" stroke-width="3" fill="#ff8a6b"><circle cx="60" cy="70" r="16"/><circle cx="120" cy="70" r="16" fill="#23805F"/></g><path d="M76 70h28" stroke="#23282d" stroke-width="4" stroke-dasharray="4 5"/>',
 "oceanhome": '<rect width="200" height="120" fill="#e3f0f5"/><rect x="30" y="50" width="70" height="52" rx="6" fill="#fff" stroke="#2f6f8f" stroke-width="4"/><path d="M36 76q16-12 32 0t30 0v20H36z" fill="#3a9bc8"/><circle cx="148" cy="60" r="22" fill="#2b86b4"/><path d="M130 56q18 8 36-4" stroke="#bfe6ff" stroke-width="3" fill="none"/>',
})
LAB_ART.update({
 "reuse": '<rect width="200" height="120" fill="#dbe9f1"/><path d="M30 30h34l-5 60H35z" fill="#f4f1ea" stroke="#9b9486" stroke-width="3"/><path d="M33 48h28" stroke="#C9453B" stroke-width="7"/><path d="M118 14h24v10q8 6 8 16v50q0 6-6 6h-28q-6 0-6-6V40q0-10 8-16z" fill="#4aa3c9" stroke="#2f6f8f" stroke-width="3"/><path d="M80 100l30-50" stroke="#23282d" stroke-width="3" stroke-dasharray="4 4"/>',
 "secondhand": '<rect width="200" height="120" fill="#f1e6c8"/><rect x="40" y="46" width="52" height="46" rx="4" fill="#c9a87e" stroke="#6b4a2a" stroke-width="3"/><path d="M110 70a24 24 0 1 1 8 18" stroke="#23805F" stroke-width="7" fill="none"/><path d="M118 96l-2-14 14 4z" fill="#23805F"/>',
 "switch": '<rect width="200" height="120" fill="#e5eef2"/><path d="M0 82h200" stroke="#4a4f57" stroke-width="22"/><path d="M0 82h200" stroke="#f2e6a0" stroke-width="3" stroke-dasharray="14 10"/><rect x="30" y="52" width="40" height="18" rx="6" fill="#c9453b"/><circle cx="130" cy="60" r="9" fill="none" stroke="#23805F" stroke-width="4"/><circle cx="156" cy="60" r="9" fill="none" stroke="#23805F" stroke-width="4"/><path d="M130 60l12-16h14" stroke="#23805F" stroke-width="4" fill="none"/>',
 "audit": '<rect width="200" height="120" fill="#f4efe1"/><rect x="40" y="20" width="76" height="84" rx="6" fill="#fff" stroke="#2f6f8f" stroke-width="4"/><path d="M52 44h52M52 62h40M52 80h46" stroke="#2f6f8f" stroke-width="5"/><circle cx="148" cy="70" r="22" fill="none" stroke="#C9453B" stroke-width="6"/><path d="M164 86l20 20" stroke="#C9453B" stroke-width="7"/>',
 "grid": '<rect width="200" height="120" fill="#dfeedd"/><g stroke="#fff" stroke-width="3"><rect x="30" y="20" width="30" height="30" fill="#3f8f4e"/><rect x="62" y="20" width="30" height="30" fill="#3f8f4e"/><rect x="94" y="20" width="30" height="30" fill="#b9c4a8"/><rect x="30" y="52" width="30" height="30" fill="#b9c4a8"/><rect x="62" y="52" width="30" height="30" fill="#3f8f4e"/><rect x="94" y="52" width="30" height="30" fill="#b9c4a8"/><rect x="126" y="52" width="30" height="30" fill="#3f8f4e"/><rect x="30" y="84" width="30" height="30" fill="#b9c4a8"/><rect x="62" y="84" width="30" height="30" fill="#b9c4a8"/><rect x="94" y="84" width="30" height="30" fill="#3f8f4e"/></g>',
 "share": '<rect width="200" height="120" fill="#e8f2e3"/><rect x="20" y="64" width="160" height="40" rx="6" fill="#a9b4a0"/><circle cx="60" cy="50" r="16" fill="#3f8f4e"/><circle cx="104" cy="44" r="19" fill="#58a860"/><circle cx="146" cy="52" r="15" fill="#3f8f4e"/><rect x="86" y="68" width="36" height="8" rx="3" fill="#8a6a3e"/>',
})
def lab_art(k):
    return f'<svg class="olp-tile__ic" viewBox="0 0 200 120" aria-hidden="true">{LAB_ART[k]}</svg>'

LANDSCAPE = """<svg viewBox="0 0 1200 560" role="img" aria-label="__ALT__" preserveAspectRatio="xMidYMid slice">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c5fa8"/><stop offset=".45" stop-color="#5fb4e6"/><stop offset=".8" stop-color="#ffe3a8"/><stop offset="1" stop-color="#ffd0a0"/></linearGradient>
<radialGradient id="sunG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fffbe0"/><stop offset=".35" stop-color="#ffe27a"/><stop offset="1" stop-color="#ffe27a" stop-opacity="0"/></radialGradient>
<linearGradient id="m1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8aa3c4"/><stop offset="1" stop-color="#5b7aa3"/></linearGradient>
<linearGradient id="m2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b86ab"/><stop offset="1" stop-color="#3f5f8c"/></linearGradient>
<linearGradient id="hill1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6cc06e"/><stop offset="1" stop-color="#3f9a55"/></linearGradient>
<linearGradient id="hill2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e9a58"/><stop offset="1" stop-color="#256e42"/></linearGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#37b6dc"/><stop offset=".6" stop-color="#1c7fb8"/><stop offset="1" stop-color="#0b3f73"/></linearGradient>
<linearGradient id="riv" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9ee0f5"/><stop offset="1" stop-color="#3fb0dc"/></linearGradient>
<linearGradient id="bld" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9eef6"/><stop offset="1" stop-color="#8fa1bd"/></linearGradient>
<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".55"/></linearGradient>
</defs>
<rect width="1200" height="560" fill="url(#sky)"/>
<circle cx="1010" cy="120" r="170" fill="url(#sunG)"/><circle cx="1010" cy="120" r="46" fill="#fff6c4"/>
<g fill="#fff" opacity=".85"><ellipse cx="180" cy="90" rx="90" ry="20"/><ellipse cx="240" cy="74" rx="60" ry="18"/><ellipse cx="560" cy="64" rx="80" ry="16"/><ellipse cx="740" cy="120" rx="70" ry="14"/></g>
<path d="M0 360L90 250 170 320 290 170 400 300 470 240 560 330 640 300V400H0z" fill="url(#m1)"/>
<path d="M290 170l-48 60 30-12 22 20 26-22 30 14z" fill="#fff"/><path d="M90 250l-30 38 20-8 16 12 18-14z" fill="#fff" opacity=".95"/>
<path d="M0 400L120 290 220 360 330 260 450 380 540 330 660 400V450H0z" fill="url(#m2)"/>
<path d="M330 260l-34 44 22-10 14 14 18-14z" fill="#fff" opacity=".9"/>
<rect y="330" width="680" height="120" fill="url(#haze)"/>
<path d="M0 410Q150 350 300 395T580 380 680 410V560H0z" fill="url(#hill1)"/>
<path d="M0 460Q200 410 380 450T680 440V560H0z" fill="url(#hill2)"/>
<g fill="#1d5a38"><path d="M40 470l16-52 16 52zM74 478l14-44 14 44zM110 466l18-58 18 58zM160 474l14-48 14 48zM210 470l16-50 16 50zM262 480l12-40 12 40z"/></g>
<g fill="#2f8650"><path d="M52 470l4-14 4 14zM120 466l6-18 6 18z" opacity=".5"/></g>
<g stroke="#e6b422" stroke-width="3" stroke-linecap="round"><path d="M330 470v-30M340 472v-38M350 470v-28M360 474v-34"/></g>
<g><circle cx="318" cy="476" r="5" fill="#c06cd8"/><circle cx="372" cy="470" r="5" fill="#ff7b6b"/><circle cx="296" cy="486" r="5" fill="#fff"/></g>
<path d="M290 190C300 260 340 300 330 340S300 400 360 420 420 470 480 500 560 540 640 560H500C460 540 400 500 350 470S250 380 270 340 280 250 290 190z" fill="url(#riv)"/>
<path d="M280 230C292 300 332 330 322 372S306 420 366 440" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="14 12" opacity=".7"/>
<path d="M560 470Q640 440 740 462T900 470V560H560z" fill="#52c0e8"/>
<ellipse cx="640" cy="500" rx="120" ry="26" fill="#7fd3f2" opacity=".6"/>
<path d="M600 500q16-8 32 0t32 0" stroke="#fff" stroke-width="3" fill="none" opacity=".8"/>
<rect x="800" y="420" width="400" height="140" fill="url(#sea)"/>
<path d="M800 420q50-10 100 0t100 0 100 0 100 0" fill="#7fd3f2" opacity=".8"/>
<path d="M820 452q40-10 80 0t80 0 80 0 80 0 80 0M840 484q50-10 100 0t100 0 100 0 100 0" stroke="#bfeaff" stroke-width="3" fill="none" opacity=".55"/>
<g><rect x="1010" y="330" width="40" height="90" fill="url(#bld)"/><rect x="1056" y="290" width="46" height="130" fill="url(#bld)"/><rect x="1108" y="350" width="36" height="70" fill="url(#bld)"/><rect x="1150" y="316" width="50" height="104" fill="url(#bld)"/><rect x="976" y="372" width="30" height="48" fill="url(#bld)"/></g>
<g fill="#ffd85a"><rect x="1018" y="344" width="6" height="8"/><rect x="1032" y="362" width="6" height="8"/><rect x="1064" y="306" width="6" height="8"/><rect x="1080" y="330" width="6" height="8"/><rect x="1064" y="356" width="6" height="8"/><rect x="1160" y="330" width="6" height="8"/><rect x="1176" y="356" width="6" height="8"/></g>
<g stroke="#fff" stroke-width="5" stroke-linecap="round"><path d="M930 420V350M930 350l-22 -16M930 350l22 -16M930 350v-26" /><path d="M880 420V374M880 374l-16 -11M880 374l16 -11M880 374v-20" opacity=".85"/></g>
<path d="M1000 420q60 14 200 0v6q-100 16-200 0z" fill="#e8c98a" opacity=".5"/>
<g stroke-linecap="round" fill="none" stroke-width="9"><path d="M860 560q-8-34 6-52M886 560q6-40 22-46M1070 560q-6-30 8-44M1100 560q10-34 26-36" stroke="#ff7b6b"/><path d="M930 560q-4-26 10-36M1010 560q4-30 18-34" stroke="#d98ae8"/></g>
<g fill="#ffd36e"><path d="M980 500q18-14 36 0q-18 14-36 0zM984 500l-12-9v18z"/><path d="M1130 520q14-11 28 0q-14 11-28 0zM1133 520l-9-7v14z"/></g>
<g fill="#1d2b3a" opacity=".7"><path d="M900 520q16-10 32 0q-16 10-32 0zM904 520l-10-7v14z"/></g>
<path d="M0 520Q300 500 600 530T1200 520V560H0z" fill="#000" opacity=".08"/>
</svg>"""

# ---------------------------------------------------------------- content data
TERMS = [
 {"id":1,"name":{"en":"Land","es":"Tierra"},"color":"#3f8f4e",
  "q":{"en":"Why does life differ from place to place?","es":"¿Por qué la vida es distinta de un lugar a otro?"},
  "intro":{"en":"From Central Otago snowlines to Australian dry landscapes, Japanese woodland edges and urban gardens across Asia: investigate the conditions that shape living communities.","es":"Desde las líneas de nieve de Central Otago hasta los paisajes secos de Australia, los bordes de bosque de Japón y los jardines urbanos de Asia: investiga las condiciones que moldean las comunidades vivas."},
  "short":{"en":"Climate, soils and living communities","es":"Clima, suelos y comunidades vivas"},
  "rows":[
   {"w":"1-2","t":{"en":"Tiny worlds and changing conditions","es":"Mundos diminutos y condiciones cambiantes"},"k":{"en":"Habitats, biotic and abiotic factors, microclimates, adaptation and observational sampling. Use alpine vegetation as a research story; distinguish seasonal response from evolution.","es":"Hábitats, factores bióticos y abióticos, microclimas, adaptación y muestreo por observación. Usa la vegetación alpina como historia de investigación y distingue la respuesta estacional de la evolución."},"L":"L1 Snowline Secrets","H":"H1 Two Tiny Worlds"},
   {"w":"3-4","t":{"en":"Soils, water and hidden connections","es":"Suelos, agua y conexiones ocultas"},"k":{"en":"Soil structure, infiltration, runoff, decomposers and nutrient cycling. Interpret a simple water balance; connect land management with freshwater.","es":"Estructura del suelo, infiltración, escorrentía, descomponedores y ciclo de nutrientes. Interpreta un balance hídrico simple y conecta el manejo de la tierra con el agua dulce."},"L":"L2 The Soil Sponge","H":"H2 Rain on a Miniature Landscape"},
   {"w":"5-6","t":{"en":"Who visits, who benefits?","es":"¿Quién visita, quién se beneficia?"},"k":{"en":"Plant-animal interactions, pollination, food webs, habitat arrangement and sampling effort. Evaluate what a count does and does not establish.","es":"Interacciones planta-animal, polinización, redes tróficas, disposición del hábitat y esfuerzo de muestreo. Evalúa lo que un conteo demuestra y lo que no."},"L":"L3 Pollinator Pit Stop","H":"H3 The Quiet Visitor Watch"}],
  "ok":{"en":"Explain a land-ecosystem relationship using a controlled virtual comparison and an honest local observation or physical model.","es":"Explicar una relación de un ecosistema terrestre usando una comparación virtual controlada y una observación local o un modelo físico honestos."},
  "vocab":["Habitat","Population","Community","Ecosystem","Abiotic","Adaptation","Infiltration","Pollination","Sample"],
  "vocab_es":["Hábitat","Población","Comunidad","Ecosistema","Abiótico","Adaptación","Infiltración","Polinización","Muestra"]},
 {"id":2,"name":{"en":"Freshwater","es":"Agua dulce"},"color":"#2a8fb5",
  "q":{"en":"What keeps freshwater ecosystems functioning?","es":"¿Qué mantiene en funcionamiento los ecosistemas de agua dulce?"},
  "intro":{"en":"Connect neighbourhood surfaces with streams, ponds and catchments. Compare fictional regional settings with student observations, without assuming all streams have the same organisms or monitoring rules.","es":"Conecta las superficies del barrio con arroyos, estanques y cuencas. Compara entornos regionales ficticios con las observaciones de los estudiantes, sin suponer que todos los arroyos tienen los mismos organismos o normas de monitoreo."},
  "short":{"en":"Rivers, lakes and catchments","es":"Ríos, lagos y cuencas"},
  "rows":[
   {"w":"1-2","t":{"en":"Follow the water","es":"Sigue el agua"},"k":{"en":"Catchments, runoff, infiltration, land-water connections, proportional reasoning and the difference between a schematic model and a flood forecast.","es":"Cuencas, escorrentía, infiltración, conexiones tierra-agua, razonamiento proporcional y la diferencia entre un modelo esquemático y un pronóstico de inundación."},"L":"F1 Catchment in a Cloudburst","H":"H4 Follow the Rain"},
   {"w":"3-4","t":{"en":"Life through a day and night","es":"La vida a lo largo de un día y una noche"},"k":{"en":"Photosynthesis, respiration, nutrients, dissolved oxygen and time-series sampling. Contrast visible appearance with measurements.","es":"Fotosíntesis, respiración, nutrientes, oxígeno disuelto y muestreo en series temporales. Contrasta la apariencia visible con las mediciones."},"L":"F2 The Pond After Dark","H":"H5 A Pond in Daylight"},
   {"w":"5-6","t":{"en":"Read the biological clues","es":"Lee las pistas biológicas"},"k":{"en":"Macroinvertebrate identification, community composition, standardised effort and alternative explanations for site differences.","es":"Identificación de macroinvertebrados, composición de la comunidad, esfuerzo estandarizado y explicaciones alternativas de las diferencias entre sitios."},"L":"F3 Stream Scene Investigators","H":"H6 Stream Habitat Reporter"}],
  "ok":{"en":"Use water, habitat and organism evidence together and identify what is still unknown. Integrate the four-week June project into existing homework, avoiding an extra workload.","es":"Usar juntas la evidencia del agua, el hábitat y los organismos e identificar lo que aún se desconoce. Integrar el proyecto de cuatro semanas de junio en las tareas existentes, evitando carga extra."},
  "vocab":["Catchment","Impervious","Runoff","Nutrient","Dissolved oxygen","Respiration","Indicator","Richness","Correlation"],
  "vocab_es":["Cuenca","Impermeable","Escorrentía","Nutriente","Oxígeno disuelto","Respiración","Indicador","Riqueza","Correlación"]},
 {"id":3,"name":{"en":"Ocean","es":"Océano"},"color":"#1f6f9c",
  "q":{"en":"How does marine life cope with changing conditions?","es":"¿Cómo hace frente la vida marina a las condiciones cambiantes?"},
  "intro":{"en":"Contrast temperate New Zealand and Japanese coasts with Australian reefs and tropical Asian marine settings. Include students far from the coast through indoor models and shared evidence.","es":"Contrasta las costas templadas de Nueva Zelanda y Japón con los arrecifes de Australia y los entornos marinos tropicales de Asia. Incluye a los estudiantes lejos de la costa con modelos de interior y evidencia compartida."},
  "short":{"en":"Marine life and food webs","es":"Vida marina y redes tróficas"},
  "rows":[
   {"w":"1-2","t":{"en":"Between the tides","es":"Entre las mareas"},"k":{"en":"Intertidal conditions, shelter, water loss, behavioural responses and inherited adaptations. Compare rates without experimenting on living animals.","es":"Condiciones intermareales, refugio, pérdida de agua, respuestas de comportamiento y adaptaciones heredadas. Compara tasas sin experimentar con animales vivos."},"L":"O1 Rockpool Survival","H":"H7 Shelter from the Drying Air"},
   {"w":"3-4","t":{"en":"A partnership under pressure","es":"Una alianza bajo presión"},"k":{"en":"Coral-algae symbiosis, bleaching, thermal stress, recovery uncertainty and interpretation of time series. Distinguish warming from acidification.","es":"Simbiosis coral-alga, blanqueamiento, estrés térmico, incertidumbre de recuperación e interpretación de series temporales. Distingue el calentamiento de la acidificación."},"L":"O2 Reef Heatwatch","H":"H8 Build a Reef Relationship"},
   {"w":"5-6","t":{"en":"Fish today and tomorrow","es":"Peces hoy y mañana"},"k":{"en":"Marine food webs, population change, harvesting, cumulative catch, stakeholders and the limits of predictive models.","es":"Redes tróficas marinas, cambio poblacional, pesca, captura acumulada, partes interesadas y los límites de los modelos predictivos."},"L":"O3 Fishery Futures","H":"H9 An Ocean Connection at Home"}],
  "ok":{"en":"Explain a marine mechanism, compare scenarios and defend a cautious recommendation using more than one outcome.","es":"Explicar un mecanismo marino, comparar escenarios y defender una recomendación prudente usando más de un resultado."},
  "vocab":["Intertidal","Exposure","Symbiosis","Bleaching","Population","Harvest","Carrying capacity","Cumulative","Uncertainty"],
  "vocab_es":["Intermareal","Exposición","Simbiosis","Blanqueamiento","Población","Captura","Capacidad de carga","Acumulado","Incertidumbre"]},
 {"id":4,"name":{"en":"Planet and People","es":"Planeta y personas"},"color":"#b5651d",
  "q":{"en":"Which changes make a difference, and how do we know?","es":"¿Qué cambios marcan la diferencia y cómo lo sabemos?"},
  "intro":{"en":"Investigate choices in households and communities without judging family income, travel, food preferences or access. Compare feasible options and the systems that enable them.","es":"Investiga las decisiones en hogares y comunidades sin juzgar los ingresos familiares, los viajes, las preferencias alimentarias ni el acceso. Compara opciones viables y los sistemas que las hacen posibles."},
  "short":{"en":"Resources, choices and environmental impact","es":"Recursos, decisiones e impacto ambiental"},
  "rows":[
   {"w":"1-2","t":{"en":"The life of our things","es":"La vida de nuestras cosas"},"k":{"en":"Resource extraction, manufacturing, repeated use, maintenance, waste pathways and fair life-cycle comparisons. Verify local recycling rules rather than assuming collected materials are recycled.","es":"Extracción de recursos, fabricación, uso repetido, mantenimiento, vías de residuos y comparaciones justas del ciclo de vida. Verifica las normas locales de reciclaje en lugar de suponer que lo recogido se recicla."},"L":"P1 The Reuse Reveal","H":"H10 The Second-Life Documentary"},
   {"w":"3-4","t":{"en":"Small changes, clear boundaries","es":"Cambios pequeños, límites claros"},"k":{"en":"Repeated journeys, distance accounting, denominators, percentage change, accessibility and the limits of single-metric comparisons.","es":"Viajes repetidos, contabilidad de distancias, denominadores, cambio porcentual, accesibilidad y los límites de las comparaciones con una sola métrica."},"L":"P2 The Two-Kilometre Switch","H":"H11 The Stationary Journey Audit"},
   {"w":"5-6","t":{"en":"Design a place for life","es":"Diseña un lugar para la vida"},"k":{"en":"Habitat connectivity, equal-area comparisons, movement assumptions, competing needs and a student planning showcase.","es":"Conectividad del hábitat, comparaciones de áreas iguales, supuestos de movimiento, necesidades en conflicto y una exposición de planificación de los estudiantes."},"L":"P3 Design a Living Neighbourhood","H":"H12 A Neighbourhood Worth Sharing"}],
  "ok":{"en":"Present a feasible environmental proposal with original visual evidence, a defined comparison and a stated limitation.","es":"Presentar una propuesta ambiental viable con evidencia visual original, una comparación definida y una limitación declarada."},
  "vocab":["Life cycle","Functional comparison","Boundary","Denominator","Reuse","Sensitivity","Connectivity","Trade-off","Evidence"],
  "vocab_es":["Ciclo de vida","Comparación funcional","Límite","Denominador","Reutilización","Sensibilidad","Conectividad","Compensación","Evidencia"]},
]

LABS_T1 = [
 {"n":1,"slug":"l1-snowline-secrets","kind":"lab","code":"L1","art":"snow","live":True,"pdf":"l1-snowline-secrets.pdf",
  "t":{"en":"Snowline Secrets","es":"Secretos de la línea de nieve"},"q":{"en":"How does the length of snow cover affect the growth of three alpine plant types?","es":"¿Cómo afecta la duración de la nieve al crecimiento de tres tipos de plantas alpinas?"}},
 {"n":2,"slug":"h1-two-tiny-worlds","kind":"hands","code":"H1","art":"tiny","pdf":"h1-two-tiny-worlds.pdf",
  "t":{"en":"Two Tiny Worlds","es":"Dos mundos diminutos"},"q":{"en":"What differences in visible plant forms occur between two contrasting microhabitats?","es":"¿Qué diferencias hay en las formas visibles de las plantas entre dos microhábitats contrastantes?"}},
 {"n":3,"slug":"l2-the-soil-sponge","kind":"lab","code":"L2","art":"soil","pdf":"l2-the-soil-sponge.pdf",
  "t":{"en":"The Soil Sponge","es":"La esponja del suelo"},"q":{"en":"How does soil compaction affect the amount of water infiltrating a soil column?","es":"¿Cómo afecta la compactación del suelo a la cantidad de agua que se infiltra en una columna de suelo?"}},
 {"n":4,"slug":"h2-rain-on-a-miniature-landscape","kind":"hands","code":"H2","art":"tray","pdf":"h2-rain-on-a-miniature-landscape.pdf",
  "t":{"en":"Rain on a Miniature Landscape","es":"Lluvia sobre un paisaje en miniatura"},"q":{"en":"How does surface type change immediate runoff in a small model?","es":"¿Cómo cambia el tipo de superficie la escorrentía inmediata en un modelo pequeño?"}},
 {"n":5,"slug":"l3-pollinator-pit-stop","kind":"lab","code":"L3","art":"bee","pdf":"l3-pollinator-pit-stop.pdf",
  "t":{"en":"Pollinator Pit Stop","es":"Parada de polinizadores"},"q":{"en":"How does flower-patch arrangement affect pollinator visits in a fixed observation period?","es":"¿Cómo afecta la disposición de un parche de flores a las visitas de polinizadores en un periodo fijo de observación?"}},
 {"n":6,"slug":"h3-the-quiet-visitor-watch","kind":"hands","code":"H3","art":"watch","pdf":"h3-the-quiet-visitor-watch.pdf",
  "t":{"en":"The Quiet Visitor Watch","es":"La vigilancia del visitante silencioso"},"q":{"en":"Which visitors use a flowering patch during equal observation periods?","es":"¿Qué visitantes usan un parche de flores durante periodos de observación iguales?"}},
]

LABS_T2 = [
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

LABS_T3 = [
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

LABS_T4 = [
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

PROJECTS = [
 # realm, title, question, investigation, product, quality, accessible, related
 ("land",{"en":"Microhabitat Mosaic","es":"Mosaico de microhábitats"},{"en":"How do two microhabitats differ in plant-form cover?","es":"¿En qué se diferencian dos microhábitats en la cobertura de formas de plantas?"},
  {"en":"Collect six matched-frame images across two safe sites, repeat the comparison once, and compare counted plant-form groups.","es":"Reúne seis imágenes con el mismo encuadre en dos sitios seguros, repite la comparación una vez y compara los grupos de formas de plantas contados."},
  {"en":"A six-panel photo story and a 3-minute narrated comparison.","es":"Una historia fotográfica de seis paneles y una comparación narrada de 3 minutos."},
  {"en":"Same framing, effort and group definitions; discuss confounding conditions.","es":"Mismo encuadre, esfuerzo y definiciones de grupos; analiza las condiciones que confunden."},
  {"en":"A tabletop habitat model with the identical sampling method.","es":"Un modelo de hábitat de mesa con el mismo método de muestreo."},"L1 / H1"),
 ("land",{"en":"The Rain-Friendly Courtyard","es":"El patio amigo de la lluvia"},{"en":"Which small surface change would retain more water in a model?","es":"¿Qué pequeño cambio de superficie retendría más agua en un modelo?"},
  {"en":"Test two household surfaces three times using equal small volumes. Propose one relevant courtyard improvement without altering real land.","es":"Prueba dos superficies domésticas tres veces con volúmenes pequeños iguales. Propón una mejora relevante del patio sin alterar terrenos reales."},
  {"en":"A filmed test, a visual water balance and a 3-minute design pitch.","es":"Una prueba filmada, un balance hídrico visual y una presentación de diseño de 3 minutos."},
  {"en":"Measure input and recovered water; distinguish model materials from real soil.","es":"Mide el agua aplicada y la recuperada; distingue los materiales del modelo del suelo real."},
  {"en":"A dry token model using supplied synthetic data and a clearly labelled limitation.","es":"Un modelo seco con fichas, datos sintéticos suministrados y una limitación claramente indicada."},"L2 / H2"),
 ("land",{"en":"A Visitor-Friendly Corner","es":"Un rincón amable con los visitantes"},{"en":"What do equal observation periods reveal about a flowering patch?","es":"¿Qué revelan los periodos de observación iguales sobre un parche de flores?"},
  {"en":"Complete three timed observations on two days, including zero counts. Recommend a question to investigate next rather than promising more pollination.","es":"Realiza tres observaciones cronometradas en dos días, incluidos los conteos de cero. Recomienda una pregunta para investigar después en lugar de prometer más polinización."},
  {"en":"A short wildlife observation documentary with a spoken evidence comparison.","es":"Un breve documental de observación de fauna con una comparación hablada de la evidencia."},
  {"en":"Standardise landing rules and effort; do not infer seed set from visits.","es":"Estandariza las reglas de aterrizaje y el esfuerzo; no deduzcas la producción de semillas a partir de las visitas."},
  {"en":"A physical flower-patch model with declared movement rules.","es":"Un modelo físico de parche de flores con reglas de movimiento declaradas."},"L3 / H3"),
 ("freshwater",{"en":"From Roof to River","es":"Del tejado al río"},{"en":"What route could rain take through a model neighbourhood?","es":"¿Qué recorrido podría seguir la lluvia por un barrio modelo?"},
  {"en":"Create a physical catchment, compare three surface-cover scenarios and combine them with safe local surface photographs or model views.","es":"Crea una cuenca física, compara tres escenarios de cobertura de superficie y combínalos con fotografías locales seguras o vistas del modelo."},
  {"en":"A 3-minute water-journey film and a model design recommendation.","es":"Una película de 3 minutos del viaje del agua y una recomendación de diseño del modelo."},
  {"en":"Use a complete water balance; label unseen drainage as unknown.","es":"Usa un balance hídrico completo; indica como desconocido el drenaje que no se ve."},
  {"en":"Entirely indoor tray or dry catchment model.","es":"Modelo de bandeja o de cuenca seca totalmente de interior."},"F1 / H4"),
 ("freshwater",{"en":"The Daylight Trap","es":"La trampa de la luz del día"},{"en":"Why might one daytime reading mislead a pond investigation?","es":"¿Por qué una lectura de día podría confundir una investigación sobre un estanque?"},
  {"en":"Analyse all virtual day-night oxygen readings and build a physical day-night model; add original daylight habitat observations if accessible.","es":"Analiza todas las lecturas virtuales de oxígeno día-noche y construye un modelo físico día-noche; añade observaciones originales del hábitat de día si es posible."},
  {"en":"A 3-minute evidence explainer contrasting two sampling times.","es":"Una explicación de evidencias de 3 minutos que contrasta dos momentos de muestreo."},
  {"en":"Show minima and maxima; distinguish appearance, measurement and prediction.","es":"Muestra mínimos y máximos; distingue apariencia, medición y predicción."},
  {"en":"Dry pond cross-section filmed at home.","es":"Corte transversal de un estanque en seco filmado en casa."},"F2 / H5"),
 ("freshwater",{"en":"The Stream Evidence Board","es":"El tablero de evidencias del arroyo"},{"en":"Which explanation best fits several kinds of stream evidence?","es":"¿Qué explicación encaja mejor con varios tipos de evidencia de un arroyo?"},
  {"en":"Compare the nine virtual trays, then create an original physical evidence board separating observations, explanations and missing tests.","es":"Compara las nueve bandejas virtuales y crea un tablero físico original que separe observaciones, explicaciones y pruebas que faltan."},
  {"en":"A filmed evidence hearing with two alternative explanations.","es":"Una audiencia de evidencias filmada con dos explicaciones alternativas."},
  {"en":"Use standard sampling and avoid official ecological grades or unsupported blame.","es":"Usa un muestreo estándar y evita calificaciones ecológicas oficiales o culpas sin respaldo."},
  {"en":"Dry stream models with supplied fictional habitat cards.","es":"Modelos de arroyo en seco con tarjetas de hábitat ficticias suministradas."},"F3 / H6"),
 ("ocean",{"en":"Shelter at Low Tide","es":"Refugio con la marea baja"},{"en":"How does a cover alter water loss in a small non-living model?","es":"¿Cómo altera una cubierta la pérdida de agua en un modelo pequeño sin vida?"},
  {"en":"Make three matched wet-cloth pairs if practical; compare mass changes or report scale limitations honestly.","es":"Prepara tres pares de paños húmedos iguales si es posible; compara los cambios de masa o indica con honestidad las limitaciones de la balanza."},
  {"en":"A 3-minute model documentary linked to virtual water-loss curves.","es":"Un documental del modelo de 3 minutos vinculado a las curvas virtuales de pérdida de agua."},
  {"en":"Equal initial water, time and weighing method; no claim about animal survival.","es":"Mismo agua inicial, tiempo y método de pesada; sin afirmaciones sobre la supervivencia de animales."},
  {"en":"A qualitative paired-cloth demonstration, clearly labelled.","es":"Una demostración cualitativa con paños emparejados, claramente rotulada."},"O1 / H7"),
 ("ocean",{"en":"Reef Relationship Reporter","es":"Reportero de la relación del arrecife"},{"en":"How would you explain bleaching accurately to a younger audience?","es":"¿Cómo explicarías con exactitud el blanqueamiento a un público más joven?"},
  {"en":"Build an original coral model and use three virtual colony readings to explain stress, bleaching and possible outcomes.","es":"Construye un modelo original de coral y usa tres lecturas virtuales de colonias para explicar el estrés, el blanqueamiento y los posibles desenlaces."},
  {"en":"A 3-minute stop-motion or continuous model documentary.","es":"Un documental del modelo de 3 minutos, en stop-motion o continuo."},
  {"en":"Keep coral animal, symbiotic algae, living tissue and skeleton distinct.","es":"Mantén diferenciados el animal coral, las algas simbióticas, el tejido vivo y el esqueleto."},
  {"en":"Tactile model explained live or through photographs and voice.","es":"Modelo táctil explicado en vivo o con fotografías y voz."},"O2 / H8"),
 ("ocean",{"en":"The Ten-Year Harbour Council","es":"El consejo del puerto a diez años"},{"en":"Which harvesting scenario would you recommend under stated assumptions?","es":"¿Qué escenario de pesca recomendarías bajo supuestos declarados?"},
  {"en":"Compare ten-year population and cumulative-catch outputs for all three harvest settings and at least two starting populations. Build stakeholder tokens.","es":"Compara los resultados de población y captura acumulada a diez años para los tres ajustes de pesca y al menos dos poblaciones iniciales. Crea fichas de partes interesadas."},
  {"en":"A 3-minute council pitch with two graphs and one stakeholder trade-off.","es":"Una presentación al consejo de 3 minutos con dos gráficos y una compensación entre partes interesadas."},
  {"en":"Apply growth before catch; distinguish model evidence from a real catch limit.","es":"Aplica el crecimiento antes de la captura; distingue la evidencia del modelo de un límite de captura real."},
  {"en":"Physical population counters with teacher-provided model outputs.","es":"Contadores físicos de población con resultados del modelo proporcionados por el profesor."},"O3 / H9"),
 ("planet",{"en":"One Object, More Uses","es":"Un objeto, más usos"},{"en":"Under which assumptions does an existing reuse option make sense?","es":"¿Bajo qué supuestos tiene sentido una opción de reutilización existente?"},
  {"en":"Document an object already owned, model 10, 25 and 50 uses, and test a second washing assumption.","es":"Documenta un objeto que ya tengas, modela 10, 25 y 50 usos y prueba un segundo supuesto de lavado."},
  {"en":"A 3-minute object-life documentary with an annotated crossover graph.","es":"Un documental de 3 minutos sobre la vida del objeto con un gráfico de cruce anotado."},
  {"en":"Use fictional impact units honestly; do not invent carbon or financial savings.","es":"Usa unidades de impacto ficticias con honestidad; no inventes ahorros de carbono ni económicos."},
  {"en":"A physical object model and fictional service scenario.","es":"Un modelo físico del objeto y un escenario de servicio ficticio."},"P1 / H10"),
 ("planet",{"en":"A Small Switch That Fits","es":"Un pequeño cambio que encaja"},{"en":"What change reduces distance within a clearly defined journey set?","es":"¿Qué cambio reduce la distancia dentro de un conjunto de viajes claramente definido?"},
  {"en":"Build a fictional journey model, compare equal and unequal lengths and propose a feasible option with one accessibility constraint.","es":"Construye un modelo de viajes ficticio, compara longitudes iguales y desiguales y propón una opción viable con una restricción de accesibilidad."},
  {"en":"A 3-minute stationary demonstration with spoken distance calculations.","es":"Una demostración estática de 3 minutos con cálculos de distancia hablados."},
  {"en":"Specify one-way or return distance and whether a car movement is actually removed.","es":"Especifica si la distancia es de ida o de ida y vuelta y si realmente se elimina un desplazamiento en coche."},
  {"en":"Fully seated counter model with no personal travel data.","es":"Modelo de fichas totalmente sentado, sin datos personales de viaje."},"P2 / H11"),
 ("planet",{"en":"The Living Neighbourhood Pitch","es":"La propuesta del barrio vivo"},{"en":"Which equal-area layout makes a useful habitat connection?","es":"¿Qué diseño de áreas iguales crea una conexión útil entre hábitats?"},
  {"en":"Build three physical layouts with fixed habitat area, test connectivity under two movement rules and introduce one human need.","es":"Construye tres diseños físicos con área de hábitat fija, prueba la conectividad con dos reglas de movimiento e incorpora una necesidad humana."},
  {"en":"A 3-minute planning pitch, three overhead images and a count demonstration.","es":"Una presentación de planificación de 3 minutos, tres imágenes cenitales y una demostración del conteo."},
  {"en":"Report connectivity rather than invented biodiversity; identify permission and evidence needs.","es":"Informa de la conectividad en lugar de una biodiversidad inventada; identifica los permisos y la evidencia necesarios."},
  {"en":"Large tactile tokens on a tabletop or an accessible live demonstration.","es":"Fichas táctiles grandes sobre una mesa o una demostración en vivo accesible."},"P3 / H12"),
]
REALMS = {"land":("Land","Tierra","#3f8f4e"),"freshwater":("Freshwater","Agua dulce","#2a8fb5"),"ocean":("Ocean","Océano","#1f6f9c"),"planet":("Planet and People","Planeta y personas","#b5651d")}

MILESTONES = [
 {"id":"m1","wk":1,"t":{"en":"Question, prediction and method","es":"Pregunta, predicción y método"},"d":{"en":"Approve a safe, focused question, record your prediction and plan a feasible method. Record a 30-second project proposal.","es":"Aprueba una pregunta segura y concreta, registra tu predicción y planifica un método viable. Graba una propuesta del proyecto de 30 segundos."}},
 {"id":"m2","wk":2,"t":{"en":"First original evidence","es":"Primera evidencia original"},"d":{"en":"Collect original observations or physical-model evidence and save the virtual results. Review the method and any missing data.","es":"Reúne observaciones originales o evidencia del modelo físico y guarda los resultados virtuales. Revisa el método y los datos que faltan."}},
 {"id":"m3","wk":2,"t":{"en":"Results and comparison","es":"Resultados y comparación"},"d":{"en":"Complete your results table or graph, check the units and compare the conditions fairly.","es":"Completa tu tabla o gráfico de resultados, revisa las unidades y compara las condiciones de forma justa."}},
 {"id":"m4","wk":3,"t":{"en":"Analysis and revised explanation","es":"Análisis y explicación revisada"},"d":{"en":"Compare results, name the limitations and revise your explanation after tutorial feedback.","es":"Compara resultados, nombra las limitaciones y revisa tu explicación tras la retroalimentación de la tutoría."}},
 {"id":"m5","wk":4,"t":{"en":"Documentary draft and process clip","es":"Borrador del documental y clip del proceso"},"d":{"en":"Share your draft documentary or model walkthrough with at least one short uncut process clip, ready for the oral defence.","es":"Comparte tu borrador del documental o recorrido del modelo con al menos un clip corto sin editar del proceso, listo para la defensa oral."}},
]

# ---------------------------------------------------------------- PDFs
def copy_pdfs():
    out = os.path.join(BASE, "assets", "pdf"); os.makedirs(out, exist_ok=True)
    m = {
        "our-living-planet-outline.pdf": "Our Living Planet - Branded.pdf",
        "course-layout-and-syllabus.pdf": "00 - Course Layout and Syllabus - Branded.pdf",
        "student-project-bank.pdf": "01 - Student Project Bank - Branded.pdf",
        "l1-snowline-secrets.pdf": "L1 - Discovery Lab - Snowline Secrets - Branded.pdf",
        "l2-the-soil-sponge.pdf": "L2 - Discovery Lab - The Soil Sponge - Branded.pdf",
        "l3-pollinator-pit-stop.pdf": "L3 - Discovery Lab - Pollinator Pit Stop - Branded.pdf",
        "h1-two-tiny-worlds.pdf": "H1 - Hands-on Practical - Two Tiny Worlds - Branded.pdf",
        "h2-rain-on-a-miniature-landscape.pdf": "H2 - Hands-on Practical - Rain on a Miniature Landscape - Branded.pdf",
        "h3-the-quiet-visitor-watch.pdf": "H3 - Hands-on Practical - The Quiet Visitor Watch - Branded.pdf",
        "f1-catchment-in-a-cloudburst.pdf": "F1 - Discovery Lab - Catchment in a Cloudburst - Branded.pdf",
        "f2-the-pond-after-dark.pdf": "F2 - Discovery Lab - The Pond After Dark - Branded.pdf",
        "f3-stream-scene-investigators.pdf": "F3 - Discovery Lab - Stream Scene Investigators - Branded.pdf",
        "h4-follow-the-rain.pdf": "H4 - Hands-on Practical - Follow the Rain - Branded.pdf",
        "h5-a-pond-in-daylight.pdf": "H5 - Hands-on Practical - A Pond in Daylight - Branded.pdf",
        "h6-stream-habitat-reporter.pdf": "H6 - Hands-on Practical - Stream Habitat Reporter - Branded.pdf",
        "o1-rockpool-survival.pdf": "O1 - Discovery Lab - Rockpool Survival - Branded.pdf",
        "o2-reef-heatwatch.pdf": "O2 - Discovery Lab - Reef Heatwatch - Branded.pdf",
        "o3-fishery-futures.pdf": "O3 - Discovery Lab - Fishery Futures - Branded.pdf",
        "h7-shelter-from-the-drying-air.pdf": "H7 - Hands-on Practical - Shelter from the Drying Air - Branded.pdf",
        "h8-build-a-reef-relationship.pdf": "H8 - Hands-on Practical - Build a Reef Relationship - Branded.pdf",
        "h9-an-ocean-connection-at-home.pdf": "H9 - Hands-on Practical - An Ocean Connection at Home - Branded.pdf",
        "p1-the-reuse-reveal.pdf": "P1 - Discovery Lab - The Reuse Reveal - Branded.pdf",
        "p2-the-two-kilometre-switch.pdf": "P2 - Discovery Lab - The Two-Kilometre Switch - Branded.pdf",
        "p3-design-a-living-neighbourhood.pdf": "P3 - Discovery Lab - Design a Living Neighbourhood - Branded.pdf",
        "h10-the-second-life-documentary.pdf": "H10 - Hands-on Practical - The Second-Life Documentary - Branded.pdf",
        "h11-the-stationary-journey-audit.pdf": "H11 - Hands-on Practical - The Stationary Journey Audit - Branded.pdf",
        "h12-a-neighbourhood-worth-sharing.pdf": "H12 - Hands-on Practical - A Neighbourhood Worth Sharing - Branded.pdf",
    }
    for dst, src in m.items():
        s = os.path.join(DL, src)
        if os.path.exists(s): shutil.copyfile(s, os.path.join(out, dst))

# ---------------------------------------------------------------- pages
TN = {1: ("Term 1 · Land", "Trimestre 1 · Tierra", "Why does life differ from place to place? Six weekly homework tasks, alternating a digital Discovery Lab and a matching hands-on practical.", "¿Por qué la vida es distinta de un lugar a otro? Seis tareas semanales que alternan un Laboratorio de descubrimiento digital y una práctica manual a juego."),
      4: ("Term 4 · Planet and People", "Trimestre 4 · Planeta y personas", "How do our choices change the world around us? Six weekly homework tasks, alternating a digital Discovery Lab and a matching hands-on practical.", "¿Cómo cambian nuestras decisiones el mundo que nos rodea? Seis tareas semanales que alternan un Laboratorio de descubrimiento digital y una práctica manual a juego."),
      3: ("Term 3 · Ocean", "Trimestre 3 · Océano", "How do ocean ecosystems respond to heat, harvest and change? Six weekly homework tasks, alternating a digital Discovery Lab and a matching hands-on practical.", "¿Cómo responden los ecosistemas oceánicos al calor, a la pesca y al cambio? Seis tareas semanales que alternan un Laboratorio de descubrimiento digital y una práctica manual a juego."),
      2: ("Term 2 · Freshwater", "Trimestre 2 · Agua dulce", "What keeps freshwater ecosystems functioning? Six weekly homework tasks, alternating a digital Discovery Lab and a matching hands-on practical.", "¿Qué mantiene en funcionamiento los ecosistemas de agua dulce? Seis tareas semanales que alternan un Laboratorio de descubrimiento digital y una práctica manual a juego.")}
def hub():
    tiles = [
        ("concept/", "concept", T("Course Concept", "Concepto del curso"), T("The big idea at a glance: an interactive map of the whole course.", "La gran idea de un vistazo: un mapa interactivo de todo el curso.")),
        ("syllabus/", "syllabus", T("Course Layout and Syllabus", "Estructura y programa del curso"), T("Explore every term, week and homework slot. Download the full PDF.", "Explora cada trimestre, semana y tarea. Descarga el PDF completo.")),
        ("project/", "project", T("Student Project", "Proyecto del estudiante"), T("Five milestones, one final showcase and twelve project ideas to choose from.", "Cinco hitos, una presentación final y doce ideas de proyecto para elegir.")),
        ("laboratory/", "lab", T("Laboratory", "Laboratorio"), T("Discovery Labs and Hands-on Practicals, term by term. Try Snowline Secrets.", "Laboratorios de descubrimiento y prácticas manuales, trimestre a trimestre. Prueba Secretos de la línea de nieve.")),
    ]
    cards = "".join(f'<a class="olp-card olp-tile" href="{h}">{tile_icon(k)}<h3>{t}</h3><p>{d}</p><span class="olp-tile__go">{T("Open", "Abrir")} &rarr;</span></a>' for h, k, t, d in tiles)
    body = f"""
<section class="olp-hero">
  <span class="olp-badge">{T("Crimson Global Academy &middot; British pathway &middot; Pre-IGCSE elective", "Crimson Global Academy &middot; Itinerario británico &middot; Optativa Pre-IGCSE")}</span>
  <h1>Our Living <em>Planet</em></h1>
  <p>{T("Ecology and Environmental Science. Understand life. Investigate change. Make informed choices.", "Ecología y Ciencias Ambientales. Comprende la vida. Investiga el cambio. Toma decisiones informadas.")}</p>
  <div class="olp-pills"><span class="olp-pill">Zoom</span><span class="olp-pill">{T("2 hours / week", "2 horas / semana")}</span><span class="olp-pill">{T("4 terms", "4 trimestres")}</span><span class="olp-pill">{T("Course proposal: discussion draft", "Propuesta de curso: borrador de debate")}</span></div>
</section>
<section><h2 class="olp-h2">{T("Explore the course", "Explora el curso")}</h2><p class="olp-sub">{T("Four doors into the same course. Start anywhere.", "Cuatro puertas al mismo curso. Empieza por donde quieras.")}</p><div class="olp-grid olp-grid--4">{cards}</div></section>
"""
    write("index.html", shell(2, "Our Living Planet", "Nuestro planeta vivo", body, [("../../", "&larr; All courses", "&larr; Todos los cursos")]))

def concept():
    terms_js = json.dumps([{ "id": t["id"], "name": t["name"], "q": t["q"], "short": t["short"], "color": t["color"], "ok": t["ok"],
        "labs": [{"L": r["L"], "H": r["H"], "t": r["t"]} for r in t["rows"]] } for t in TERMS], ensure_ascii=False)
    alt = "Illustrated landscape from snowy mountain meadow, through river and lake, to the ocean and a town"
    scene = LANDSCAPE.replace("__ALT__", alt)
    hot = [(1, 17, 62), (2, 46, 74), (3, 72, 80), (4, 91, 44)]
    PH = ["land-mountain", "fresh-lake", "ocean-reef", "people-solar"]
    hot_html = "".join(f'<div class="olp-pp"><img src="../../../assets/photos/{PH[i-1]}.jpg" alt="" loading="lazy"><button type="button" class="olp-hot" data-t="{i}" style="left:50%;top:82%" aria-pressed="{"true" if i == 1 else "false"}" aria-controls="olp-detail"><span data-lang="en">T{i} {TERMS[i-1]["name"]["en"]}</span><span data-lang="es" hidden>T{i} {TERMS[i-1]["name"]["es"]}</span></button></div>' for i, x, y in hot)
    pillars = [
        ("Scientific understanding", "Comprensión científica", "Explain the living world", "Explicar el mundo vivo", "Students explain how organisms interact with each other and with their physical environment, using ideas like habitats, adaptation, food webs and cycles.", "Los estudiantes explican cómo interactúan los organismos entre sí y con su entorno físico, usando ideas como hábitats, adaptación, redes tróficas y ciclos."),
        ("Applied science", "Ciencia aplicada", "Use evidence to solve problems", "Usar la evidencia para resolver problemas", "Each term ends in a real decision: how water moves, how a reef copes, whether reuse makes sense. Students weigh evidence and name its limits.", "Cada trimestre termina en una decisión real: cómo se mueve el agua, cómo resiste un arrecife, si tiene sentido reutilizar. Los estudiantes sopesan la evidencia y nombran sus límites."),
        ("Student confidence", "Confianza del estudiante", "Investigate, discuss, present", "Investigar, debatir, presentar", "Zoom discussions, breakout investigations, shared data and virtual labs build voice and confidence, without essay-based homework.", "Los debates por Zoom, las investigaciones en grupos, los datos compartidos y los laboratorios virtuales desarrollan la voz y la confianza, sin tareas basadas en ensayos."),
    ]
    pil_html = "".join(f'<div class="olp-card"><span class="olp-badge" style="justify-self:start">{T(a, b)}</span><h3>{T(c, d)}</h3><button type="button" class="olp-x" aria-expanded="false">{T("What this means", "Qué significa")}</button><div class="olp-xb" hidden>{T(e, f)}</div></div>' for a, b, c, d, e, f in pillars)
    values = [("Curiosity", "Curiosidad", "An inviting route into science", "Una vía atractiva hacia la ciencia", "#E3B230"), ("Real-world relevance", "Relevancia real", "Ecology meets everyday decisions", "La ecología se une a las decisiones cotidianas", "#2a8fb5"), ("Visible achievement", "Logro visible", "A project students can showcase", "Un proyecto que los estudiantes pueden presentar", "#C9453B")]
    val_html = "".join(f'<div class="olp-card" style="border-top:6px solid {c}"><h3>{T(a, b)}</h3><p>{T(d, e)}</p></div>' for a, b, d, e, c in values)
    school = [
        ("No cover needed during the project block", "Sin necesidad de suplente durante el bloque de proyecto", "From 7 June 2027, recorded guidance, milestones and 15-minute one-to-one tutorials replace live group lessons, so no substitute teacher is required.", "Desde el 7 de junio de 2027, la guía grabada, los hitos y las tutorías individuales de 15 minutos sustituyen a las clases grupales en directo, así que no hace falta un profesor suplente."),
        ("Light, predictable homework", "Tareas ligeras y previsibles", "One digital Discovery Lab and one hands-on practical on alternate weeks: three of each per term, with no essay-based homework.", "Un Laboratorio de descubrimiento digital y una práctica manual en semanas alternas: tres de cada uno por trimestre, sin tareas basadas en ensayos."),
        ("Evidence of learning", "Evidencia de aprendizaje", "Each practical produces original evidence (data, photos, video, voice) and an 8-mark rubric judgement; the project has a separate 20-mark rubric.", "Cada práctica genera evidencia original (datos, fotos, vídeo, voz) y una valoración con rúbrica de 8 puntos; el proyecto tiene una rúbrica aparte de 20 puntos."),
        ("Inclusive by design", "Inclusivo por diseño", "Examples from New Zealand, Australia, Japan and Asia; an indoor alternative for every outdoor task, so access never limits achievement.", "Ejemplos de Nueva Zelanda, Australia, Japón y Asia; una alternativa de interior para cada tarea al aire libre, de modo que el acceso nunca limite el logro."),
    ]
    sc_html = "".join(f'<div class="olp-card"><h3>{T(a, b)}</h3><p>{T(c, d)}</p></div>' for a, b, c, d in school)
    inquiry = [("Observe", "Observar", "Ask a question", "Plantea una pregunta", "Notice something real and ask what could be tested.", "Fíjate en algo real y pregunta qué se podría comprobar.", "In Snowline Secrets: explore the meadow and choose the scientific question."),
               ("Hypothesise", "Hipotetizar", "Research and plan", "Investiga y planifica", "Predict before testing, with a reason, then plan a fair test.", "Predice antes de probar, con una razón, y planifica una prueba justa.", "In Snowline Secrets: record your prediction before opening any research."),
               ("Investigate", "Investigar", "Collect and analyse", "Recoge y analiza", "Change one thing, measure another, keep everything else the same.", "Cambia una cosa, mide otra y mantén todo lo demás igual.", "In Snowline Secrets: nine seasons, 27 plant heights, one live graph."),
               ("Conclude", "Concluir", "Evaluate and apply", "Evalúa y aplica", "Say what the evidence shows, what it cannot show, and what to test next.", "Di lo que muestra la evidencia, lo que no puede mostrar y qué probar después.", "In Snowline Secrets: explain the pattern and apply it to a warming meadow.")]
    inq_js = json.dumps([{"a": {"en": a, "es": b}, "b": {"en": c, "es": d}, "d": {"en": e, "es": f}, "x": {"en": g, "es": {"In Snowline Secrets: explore the meadow and choose the scientific question.": "En Secretos de la línea de nieve: explora el prado y elige la pregunta científica.", "In Snowline Secrets: record your prediction before opening any research.": "En Secretos de la línea de nieve: registra tu predicción antes de abrir cualquier investigación.", "In Snowline Secrets: nine seasons, 27 plant heights, one live graph.": "En Secretos de la línea de nieve: nueve temporadas, 27 alturas de plantas, un gráfico en vivo.", "In Snowline Secrets: explain the pattern and apply it to a warming meadow.": "En Secretos de la línea de nieve: explica el patrón y aplícalo a un prado que se calienta."}[g]}} for a, b, c, d, e, f, g in inquiry], ensure_ascii=False)
    body = f"""
<section class="olp-hero">
  <span class="olp-badge">{T("Course Concept", "Concepto del curso")}</span>
  <h1>Our Living <em>Planet</em></h1>
  <p>{T("Understand life. Investigate change. Make informed choices. A journey from the mountain meadow to the ocean, and back to the choices we make every day.", "Comprende la vida. Investiga el cambio. Toma decisiones informadas. Un viaje desde el prado de montaña hasta el océano, y de vuelta a las decisiones que tomamos cada día.")}</p>
  <div class="olp-btnrow" style="margin-top:1rem"><a class="btn btn--signal" href="../../../assets/pdf/our-living-planet-outline.pdf" download>{T("Download the proposal (PDF)", "Descargar la propuesta (PDF)")}</a></div>
</section>

<section>
  <h2 class="olp-h2">{T("One connected planet: tap a term", "Un planeta conectado: toca un trimestre")}</h2>
  <p class="olp-sub">{T("Three realms and one big question each term. Tap a button on the landscape to open that term.", "Tres reinos y una gran pregunta cada trimestre. Toca un botón del paisaje para abrir ese trimestre.")}</p>
  <div class="olp-scene olp-scene--ph"><div class="olp-pgrid">{hot_html}</div></div>
  <div class="olp-detail" id="olp-detail" aria-live="polite"></div>
</section>

<section>
  <h2 class="olp-h2">{T("The course in numbers", "El curso en cifras")}</h2>
  <div class="olp-stats" id="olp-stats">
    <div class="olp-stat"><b data-n="2">0</b><span>{T("hours of Zoom each week", "horas de Zoom por semana")}</span></div>
    <div class="olp-stat"><b data-n="4">0</b><span>{T("terms: Land, Freshwater, Ocean, Planet + People", "trimestres: Tierra, Agua dulce, Océano, Planeta + Personas")}</span></div>
    <div class="olp-stat"><b data-n="12">0</b><span>{T("Discovery Labs (digital)", "Laboratorios de descubrimiento (digitales)")}</span></div>
    <div class="olp-stat"><b data-n="12">0</b><span>{T("hands-on practicals at home", "prácticas manuales en casa")}</span></div>
    <div class="olp-stat"><b data-n="12">0</b><span>{T("project ideas to choose from", "ideas de proyecto para elegir")}</span></div>
    <div class="olp-stat"><b data-n="48" data-pre="40-">0</b><span>{T("allocated hours a year", "horas asignadas al año")}</span></div>
  </div>
</section>

<section>
  <h2 class="olp-h2">{T("Three things students gain", "Tres cosas que ganan los estudiantes")}</h2>
  <div class="olp-grid">{pil_html}</div>
</section>

<section>
  <h2 class="olp-h2">{T("Scientific inquiry, every week", "Indagación científica, cada semana")}</h2>
  <p class="olp-sub">{T("The same four-beat rhythm runs through every term. Tap a step.", "El mismo ritmo de cuatro pasos recorre cada trimestre. Toca un paso.")}</p>
  <div class="olp-calc">
    <svg class="olp-ring" viewBox="0 0 320 320" id="olp-ring" role="group" aria-label="{{}}"></svg>
    <div class="olp-detail" id="olp-inq" aria-live="polite" style="margin:0"></div>
  </div>
</section>

<section>
  <h2 class="olp-h2">{T("Mid-year Field Notes: your question, your evidence, your project", "Notas de campo de mitad de año: tu pregunta, tu evidencia, tu proyecto")}</h2>
  <p class="olp-sub">{T("A four-week guided project block from 7 June 2027, with teacher-recorded lessons, milestones and 15-minute one-to-one tutorials.", "Un bloque de proyecto guiado de cuatro semanas desde el 7 de junio de 2027, con lecciones grabadas por el profesor, hitos y tutorías individuales de 15 minutos.")}</p>
  <div class="olp-step" id="olp-field"></div>
  <div class="olp-detail" id="olp-fielddet" aria-live="polite"></div>
  <p style="margin-top:1rem"><a class="btn" href="../project/">{T("See the project in detail", "Ver el proyecto en detalle")} &rarr;</a></p>
</section>

<section>
  <h2 class="olp-h2">{T("A distinctive addition to the subject offer", "Una adición distintiva a la oferta de asignaturas")}</h2>
  <div class="olp-grid">{val_html}</div>
</section>

<section>
  <h2 class="olp-h2">{T("Suggested 2027 plan", "Plan sugerido 2027")}</h2>
  <div class="olp-grid">{sc_html}</div>
</section>

<section class="olp-btnrow">
  <a class="btn btn--signal" href="../syllabus/">{T("Course Layout and Syllabus", "Estructura y programa")} &rarr;</a>
  <a class="btn" href="../project/">{T("Student Project", "Proyecto del estudiante")} &rarr;</a>
  <a class="btn" href="../laboratory/">{T("Laboratory", "Laboratorio")} &rarr;</a>
</section>
<p class="olp-foot">{T("Discussion draft. Level, timetable, tutorial rotation and paid allocation to agree.", "Borrador de debate. Nivel, horario, rotación de tutorías y asignación remunerada por acordar.")}</p>
"""
    script = f"""
const TERMS = {terms_js}; const INQ = {inq_js};
const det = document.getElementById('olp-detail');
function showTerm(i){{
  const t = TERMS[i-1];
  document.querySelectorAll('.olp-hot').forEach(b=>b.setAttribute('aria-pressed', +b.dataset.t===i));
  det.style.borderLeftColor = t.color;
  det.innerHTML = '<span class="olp-badge" style="justify-self:start;background:'+t.color+';color:#fff">'+(ES?'Trimestre ':'Term ')+t.id+'</span><h3>'+X(t.name)+': '+X(t.short)+'</h3><p class="q">'+X(t.q)+'</p><div class="olp-chips">'+t.labs.map(l=>'<span class="olp-chip">'+l.L.split(' ')[0]+' '+X(l.t)+'</span>').join('')+'</div><p>'+X(t.ok)+'</p><a class="btn" href="../syllabus/">'+(ES?'Ver el trimestre en el programa':'See this term in the syllabus')+' &rarr;</a>';
}}
document.querySelectorAll('.olp-hot').forEach(b=>b.addEventListener('click',()=>showTerm(+b.dataset.t)));
showTerm(1);
/* count-up */
const calm = document.documentElement.getAttribute('data-reduced-motion')==='on' || matchMedia('(prefers-reduced-motion: reduce)').matches;
const io = new IntersectionObserver(es=>es.forEach(e=>{{ if(!e.isIntersecting) return; io.unobserve(e.target);
  e.target.querySelectorAll('b').forEach(b=>{{ const n=+b.dataset.n, pre=b.dataset.pre||''; if(calm){{b.textContent=pre+n;return;}} let k=0; const iv=setInterval(()=>{{k+=Math.max(1,Math.round(n/24)); if(k>=n){{k=n;clearInterval(iv);}} b.textContent=pre+k;}},40); }}); }}),{{threshold:.3}});
io.observe(document.getElementById('olp-stats'));
/* pillars accordion */
document.querySelectorAll('.olp-x').forEach(b=>b.addEventListener('click',()=>{{const o=b.getAttribute('aria-expanded')==='true'; b.setAttribute('aria-expanded',!o); b.nextElementSibling.hidden=o;}}));
/* inquiry ring */
const ring=document.getElementById('olp-ring'); const cols=['#3f8f4e','#2a8fb5','#E3B230','#C9453B'];
ring.setAttribute('aria-label', ES?'Ciclo de indagación científica':'Scientific inquiry cycle');
function ringDraw(sel){{
  let s='<circle cx="160" cy="160" r="62" fill="#fff" stroke="#23282d22"/><text x="160" y="156" text-anchor="middle" font-weight="800" font-size="15" fill="#23282d">'+(ES?'Indagación':'Scientific')+'</text><text x="160" y="176" text-anchor="middle" font-weight="800" font-size="15" fill="#23282d">'+(ES?'científica':'inquiry')+'</text>';
  INQ.forEach((q,i)=>{{ const a0=i*Math.PI/2-Math.PI/2+.05, a1=(i+1)*Math.PI/2-Math.PI/2-.05, R=148, r=80, p=(rr,a)=>(160+rr*Math.cos(a))+' '+(160+rr*Math.sin(a)); const m=(a0+a1)/2;
    s+='<g tabindex="0" role="button" data-i="'+i+'" aria-label="'+X(q.a)+'"><path d="M'+p(R,a0)+' A'+R+' '+R+' 0 0 1 '+p(R,a1)+' L'+p(r,a1)+' A'+r+' '+r+' 0 0 0 '+p(r,a0)+'z" fill="'+cols[i]+'" opacity="'+(sel===i?1:.72)+'" stroke="#fff" stroke-width="3"/><text x="'+(160+114*Math.cos(m))+'" y="'+(160+114*Math.sin(m)+5)+'" text-anchor="middle" font-weight="800" font-size="'+(ES&&i===2?12:14)+'" fill="#fff">'+X(q.a)+'</text></g>'; }});
  ring.innerHTML=s;
  ring.querySelectorAll('g').forEach(g=>{{ const f=()=>inq(+g.dataset.i); g.addEventListener('click',f); g.addEventListener('keydown',e=>{{if(e.key==='Enter'||e.key===' '){{e.preventDefault();f();}}}}); }});
}}
function inq(i){{ const q=INQ[i]; ringDraw(i); document.getElementById('olp-inq').style.borderLeftColor=cols[i]; document.getElementById('olp-inq').innerHTML='<h3>'+X(q.a)+': '+X(q.b)+'</h3><p class="q">'+X(q.d)+'</p><p>'+X(q.x)+'</p>'; }}
inq(0);
/* field notes */
const FIELD=[{{t:{{en:'1 · Question',es:'1 · Pregunta'}},s:{{en:'Choose and plan',es:'Elige y planifica'}},d:{{en:'Students choose one manageable question from the project bank (or propose their own), record a prediction and plan a safe, feasible method.',es:'Los estudiantes eligen una pregunta manejable del banco de proyectos (o proponen la suya), registran una predicción y planifican un método seguro y viable.'}}}},
 {{t:{{en:'2 · Evidence',es:'2 · Evidencia'}},s:{{en:'Investigate and analyse',es:'Investiga y analiza'}},d:{{en:'They collect original observations or model evidence, compare results, check units and name the limitations, with feedback in a 15-minute tutorial.',es:'Reúnen observaciones originales o evidencia del modelo, comparan resultados, revisan unidades y nombran las limitaciones, con retroalimentación en una tutoría de 15 minutos.'}}}},
 {{t:{{en:'3 · Showcase',es:'3 · Presentación'}},s:{{en:'Present a recommendation',es:'Presenta una recomendación'}},d:{{en:'A 3-4 minute documentary or model walkthrough and a short oral defence: one conclusion, two pieces of evidence, one limitation and a next step.',es:'Un documental o recorrido del modelo de 3-4 minutos y una breve defensa oral: una conclusión, dos evidencias, una limitación y un siguiente paso.'}}}},
 {{t:{{en:'15 min',es:'15 min'}},s:{{en:'One-to-one tutorials',es:'Tutorías individuales'}},d:{{en:'From 4 June 2027, for the four weeks that follow (June 2027). Evenings, New Zealand time. Students send their work beforehand; the teacher reviews it and gives feedback live. Teacher-recorded lessons and milestones carry the rest of the block.',es:'Desde el 4 de junio de 2027, durante las cuatro semanas siguientes (junio de 2027). Por las tardes, hora de Nueva Zelanda. Los estudiantes envían su trabajo antes; el profesor lo revisa y da retroalimentación en directo. Las lecciones grabadas y los hitos sostienen el resto del bloque.'}}}}];
const fe=document.getElementById('olp-field');
FIELD.forEach((f,i)=>{{ const b=document.createElement('button'); b.type='button'; b.className='olp-stepb'; b.innerHTML='<b>'+X(f.t)+'</b><small>'+X(f.s)+'</small>'; b.addEventListener('click',()=>{{ fe.querySelectorAll('.olp-stepb').forEach(x=>x.setAttribute('aria-pressed','false')); b.setAttribute('aria-pressed','true'); document.getElementById('olp-fielddet').innerHTML='<h3>'+X(f.t)+': '+X(f.s)+'</h3><p>'+X(f.d)+'</p>'; }}); fe.append(b); if(i===0) b.click(); }});
""".replace('aria-label="{}"', 'aria-label=""')
    write("concept/index.html", shell(3, "Course Concept", "Concepto del curso", body, [("../", "&larr; Our Living Planet", "&larr; Nuestro planeta vivo")], script))

def syllabus():
    terms_js = json.dumps([{"id": t["id"], "name": t["name"], "color": t["color"], "q": t["q"], "intro": t["intro"], "ok": t["ok"], "vocab": {"en": t["vocab"], "es": t["vocab_es"]},
        "rows": [{"w": r["w"], "t": r["t"], "k": r["k"], "L": r["L"], "H": r["H"]} for r in t["rows"]]} for t in TERMS], ensure_ascii=False)
    outcomes = [("Explain interactions", "Explicar interacciones", "Explain interactions among organisms and physical environments.", "Explicar las interacciones entre los organismos y los entornos físicos."),
        ("Frame testable questions", "Plantear preguntas comprobables", "Frame testable questions, make predictions, control variables and recognise observational comparisons.", "Plantear preguntas comprobables, hacer predicciones, controlar variables y reconocer comparaciones por observación."),
        ("Collect and interpret evidence", "Reunir e interpretar evidencia", "Collect, represent and interpret evidence, including means, rates, proportions and simple time series.", "Reunir, representar e interpretar evidencia, incluidas medias, tasas, proporciones y series temporales sencillas."),
        ("Evaluate models", "Evaluar modelos", "Evaluate assumptions, competing explanations and the limits of a model.", "Evaluar supuestos, explicaciones alternativas y los límites de un modelo."),
        ("Present a recommendation", "Presentar una recomendación", "Present a practical recommendation with original visual or spoken evidence.", "Presentar una recomendación práctica con evidencia visual u oral original.")]
    out_html = "".join(f'<div class="olp-card"><span class="olp-num">{i+1}</span><h3>{T(a, b)}</h3><button type="button" class="olp-x" aria-expanded="false">{T("Read the outcome", "Leer el resultado")}</button><div class="olp-xb" hidden>{T(c, d)}</div></div>' for i, (a, b, c, d) in enumerate(outcomes))
    facts = [("Level", "Nivel", "Pre-IGCSE; starting knowledge is reviewed at the beginning of the course.", "Pre-IGCSE; los conocimientos de partida se revisan al comienzo del curso."),
             ("Teaching", "Enseñanza", "2 allocated hours weekly across 4 terms; plan around 5-6 usable weeks per term, approximately 40-48 allocated hours annually.", "2 horas asignadas por semana durante 4 trimestres; planifica unas 5-6 semanas útiles por trimestre, aproximadamente 40-48 horas asignadas al año."),
             ("Homework", "Tareas", "3 Discovery Labs and 3 hands-on assignments per term; 12 of each annually.", "3 Laboratorios de descubrimiento y 3 tareas manuales por trimestre; 12 de cada tipo al año."),
             ("Communication", "Comunicación", "Original photographs, video, model demonstrations, graphs and voice; no essay-based homework.", "Fotografías originales, vídeo, demostraciones de modelos, gráficos y voz; sin tareas basadas en ensayos."),
             ("Showcase", "Presentación", "A four-week guided project from 7 June 2027, with a later short final-term design showcase.", "Un proyecto guiado de cuatro semanas desde el 7 de junio de 2027, con una breve presentación de diseño al final del último trimestre.")]
    fact_html = "".join(f'<div class="olp-card"><span class="olp-badge" style="justify-self:start">{T(a, b)}</span><p>{T(c, d)}</p></div>' for a, b, c, d in facts)
    body = f"""
<section class="olp-hero">
  <span class="olp-badge">{T("Course Layout and Syllabus", "Estructura y programa del curso")}</span>
  <h1>{T("A course students can", "Un curso que los estudiantes pueden")} <em>{T("investigate", "investigar")}</em></h1>
  <p>{T("Our Living Planet is a pre-IGCSE ecology and environmental science elective delivered over Zoom. It develops applied ecology and scientific enquiry through accessible investigations, practical models and evidence-based environmental decisions.", "Nuestro planeta vivo es una optativa Pre-IGCSE de ecología y ciencias ambientales impartida por Zoom. Desarrolla la ecología aplicada y la indagación científica con investigaciones accesibles, modelos prácticos y decisiones ambientales basadas en la evidencia.")}</p>
  <div class="olp-btnrow" style="margin-top:1rem"><a class="btn btn--signal" href="../../../assets/pdf/course-layout-and-syllabus.pdf" download>{T("Click here to download the full PDF", "Haz clic aquí para descargar el PDF completo")}</a></div>
</section>

<section><h2 class="olp-h2">{T("The course at a glance", "El curso de un vistazo")}</h2><div class="olp-grid">{fact_html}</div></section>

<section>
  <h2 class="olp-h2">{T("Explore the four terms", "Explora los cuatro trimestres")}</h2>
  <p class="olp-sub">{T("Pick a term to see its big question, the six-week sequence, the homework pairs and the vocabulary.", "Elige un trimestre para ver su gran pregunta, la secuencia de seis semanas, los pares de tareas y el vocabulario.")}</p>
  <div class="olp-tabs" role="tablist" id="olp-tabs"></div>
  <div id="olp-term"></div>
</section>

<section>
  <h2 class="olp-h2">{T("Learning outcomes", "Resultados de aprendizaje")}</h2>
  <div class="olp-grid">{out_html}</div>
</section>

<section>
  <h2 class="olp-h2">{T("A two-hour Zoom teaching week", "Una semana de enseñanza de dos horas por Zoom")}</h2>
  <p class="olp-sub">{T("Tap each hour to see how it runs.", "Toca cada hora para ver cómo transcurre.")}</p>
  <div class="olp-step" id="olp-hours"></div>
  <div class="olp-detail" id="olp-hourdet" aria-live="polite"></div>
</section>

<section>
  <h2 class="olp-h2">{T("The six-slot homework rhythm", "El ritmo de seis tareas")}</h2>
  <p class="olp-sub">{T("Labs and practicals alternate, one task each week. Slide through a six-week term.", "Los laboratorios y las prácticas se alternan, una tarea por semana. Recorre un trimestre de seis semanas.")}</p>
  <div class="olp-step" id="olp-slots"></div>
  <div class="olp-detail" id="olp-slotdet" aria-live="polite"></div>
</section>

<section>
  <h2 class="olp-h2">{T("The four-week June project", "El proyecto de cuatro semanas de junio")}</h2>
  <p>{T("From 7 June 2027, ordinary live group delivery is replaced by teacher-recorded guidance, defined milestones and 15-minute individual Zoom tutorials in the evenings, New Zealand time. Students choose one focused project instead of a second parallel set of major tasks.", "Desde el 7 de junio de 2027, la enseñanza grupal en directo se sustituye por guía grabada por el profesor, hitos definidos y tutorías individuales de 15 minutos por Zoom por las tardes, hora de Nueva Zelanda. Los estudiantes eligen un proyecto concreto en lugar de un segundo conjunto paralelo de tareas importantes.")}</p>
  <a class="btn" href="../project/">{T("See the Student Project", "Ver el Proyecto del estudiante")} &rarr;</a>
</section>

<section>
  <h2 class="olp-h2">{T("Assessment, access and inclusion", "Evaluación, acceso e inclusión")}</h2>
  <div class="olp-acc" id="olp-acc"></div>
</section>
"""
    script = f"""
const TERMS = {terms_js};
const tabs=document.getElementById('olp-tabs'), host=document.getElementById('olp-term');
function term(i){{
  const t=TERMS[i]; tabs.querySelectorAll('button').forEach((b,k)=>b.setAttribute('aria-selected',k===i));
  host.innerHTML='<div class="olp-detail" style="border-left-color:'+t.color+';margin:0 0 1rem"><h3>'+(ES?'Trimestre ':'Term ')+t.id+': '+X(t.name)+'</h3><p class="q">'+X(t.q)+'</p><p>'+X(t.intro)+'</p></div><div class="olp-row3">'+
  t.rows.map(r=>'<div class="olp-seq"><div class="olp-seq__w"><small>'+(ES?'Semanas':'Weeks')+'</small>'+r.w+'</div><div><h3 style="margin:0 0 .3rem">'+X(r.t)+'</h3><p style="margin:0 0 .5rem;color:var(--ink-2)">'+X(r.k)+'</p><div class="olp-chips"><span class="olp-tag olp-tag--lab">'+r.L+'</span><span class="olp-tag olp-tag--hands">'+r.H+'</span></div></div></div>').join('')+
  '</div><div class="olp-card" style="margin-top:1rem"><h3>'+(ES?'Aprendizaje logrado':'Successful learning')+'</h3><p>'+X(t.ok)+'</p><div class="olp-chips">'+X(t.vocab).map(v=>'<span class="olp-chip">'+v+'</span>').join('')+'</div></div>';
}}
TERMS.forEach((t,i)=>{{ const b=document.createElement('button'); b.type='button'; b.className='olp-tab'; b.setAttribute('role','tab'); b.textContent=(ES?'T':'T')+t.id+' · '+X(t.name); b.addEventListener('click',()=>term(i)); tabs.append(b); }});
term(0);
document.querySelectorAll('.olp-x').forEach(b=>b.addEventListener('click',()=>{{const o=b.getAttribute('aria-expanded')==='true'; b.setAttribute('aria-expanded',!o); b.nextElementSibling.hidden=o;}}));
/* hours */
const HRS=[{{t:{{en:'First hour',es:'Primera hora'}},s:{{en:'Learn and compare',es:'Aprender y comparar'}},d:{{en:'Short retrieval, a visual phenomenon, an explicit scientific explanation and a guided comparison.',es:'Breve repaso, un fenómeno visual, una explicación científica explícita y una comparación guiada.'}}}},
 {{t:{{en:'Second hour',es:'Segunda hora'}},s:{{en:'Investigate and discuss',es:'Investigar y debatir'}},d:{{en:'A breakout investigation or shared-data task, discussion of alternative explanations and an oral or visual check of understanding.',es:'Una investigación en grupos o una tarea con datos compartidos, debate de explicaciones alternativas y una comprobación oral o visual de la comprensión.'}}}},
 {{t:{{en:'Method first',es:'Primero el método'}},s:{{en:'Teach, then assign',es:'Enseñar y luego asignar'}},d:{{en:'Teach the method before assigning it independently. Use student observations to compare regions without ranking countries or assuming local access.',es:'Enseña el método antes de asignarlo de forma independiente. Usa las observaciones de los estudiantes para comparar regiones sin clasificar países ni suponer acceso local.'}}}},
 {{t:{{en:'Feedback and challenge',es:'Retroalimentación y reto'}},s:{{en:'Support, then stretch',es:'Apoyar y luego ampliar'}},d:{{en:'Model one example, then reduce prompts. Provide picture vocabulary, a completed sample graph and an oral sentence starter. Extend through uncertainty, an alternative hypothesis or a sensitivity test.',es:'Modela un ejemplo y luego reduce las ayudas. Ofrece vocabulario con imágenes, un gráfico de muestra completado y un inicio de frase oral. Amplía con incertidumbre, una hipótesis alternativa o una prueba de sensibilidad.'}}}}];
const he=document.getElementById('olp-hours');
HRS.forEach((h,i)=>{{ const b=document.createElement('button'); b.type='button'; b.className='olp-stepb'; b.innerHTML='<b>'+X(h.t)+'</b><small>'+X(h.s)+'</small>'; b.addEventListener('click',()=>{{ he.querySelectorAll('.olp-stepb').forEach(x=>x.setAttribute('aria-pressed','false')); b.setAttribute('aria-pressed','true'); document.getElementById('olp-hourdet').innerHTML='<h3>'+X(h.t)+'</h3><p>'+X(h.d)+'</p>'; }}); he.append(b); if(i===0) b.click(); }});
/* slots */
const SL=[['Discovery Lab 1','Laboratorio de descubrimiento 1','lab'],['Hands-on assignment 1','Tarea manual 1','hands'],['Discovery Lab 2','Laboratorio de descubrimiento 2','lab'],['Hands-on assignment 2','Tarea manual 2','hands'],['Discovery Lab 3','Laboratorio de descubrimiento 3','lab'],['Hands-on assignment 3','Tarea manual 3','hands']];
const se=document.getElementById('olp-slots');
SL.forEach((s,i)=>{{ const b=document.createElement('button'); b.type='button'; b.className='olp-stepb'; b.innerHTML='<small>'+(ES?'Semana ':'Week ')+(i+1)+'</small><b>'+(ES?s[1]:s[0])+'</b>'; b.addEventListener('click',()=>{{ se.querySelectorAll('.olp-stepb').forEach(x=>x.setAttribute('aria-pressed','false')); b.setAttribute('aria-pressed','true'); const w5=i===4; document.getElementById('olp-slotdet').innerHTML='<h3>'+(ES?'Semana ':'Week ')+(i+1)+': '+(ES?s[1]:s[0])+'</h3><p>'+(s[2]==='lab'?(ES?'Tarea digital (35-45 minutos): un laboratorio virtual que sigue el método científico y genera evidencia automáticamente.':'Digital homework (35-45 minutes): a virtual lab that follows the scientific method and produces evidence automatically.'):(ES?'Tarea manual (30-45 minutos de actividad): una investigación en casa o en un parque seguro, entregada como foto, vídeo, maqueta o voz, sin ensayo.':'Hands-on homework (30-45 active minutes): a home or safe-park investigation, submitted as photo, video, model or voice, never an essay.'))+'</p>'+(w5?'<p class="olp-note">'+(ES?'Si solo hay cinco semanas útiles: se conservan los laboratorios de las semanas 1, 3 y 5, y se usa una franja combinada más corta en la semana 5 (unos 20 minutos más 20-25 minutos). La práctica completa se hace en clase. Nunca se duplica en silencio la carga normal.':'If only five teaching weeks are usable: keep the labs in weeks 1, 3 and 5, and use a shortened combined lab/practical slot in week 5 (about 20 minutes plus 20-25 minutes). The fuller practical is done in supported lesson time. The normal workload is never silently doubled.')+'</p>':''); }}); se.append(b); if(i===0) b.click(); }});
/* access accordion */
const ACC=[{{t:{{en:'Assessment and inspection evidence',es:'Evaluación y evidencia para inspección'}},d:{{en:'Each activity keeps its brief, objectives, original evidence, saved virtual settings, graphs, rubric judgement and feedback. Each practical uses a four-criterion 8-mark rubric that judges scientific reasoning, not editing quality, family resources or a preferred environmental opinion. The project uses a separate 20-mark rubric.',es:'Cada actividad conserva su enunciado, objetivos, evidencia original, ajustes virtuales guardados, gráficos, valoración con rúbrica y retroalimentación. Cada práctica usa una rúbrica de cuatro criterios y 8 puntos que juzga el razonamiento científico, no la calidad de edición, los recursos familiares ni una opinión ambiental preferida. El proyecto usa una rúbrica aparte de 20 puntos.'}}}},
 {{t:{{en:'Access and responsible practical work',es:'Acceso y trabajo práctico responsable'}},d:{{en:'Choose the indoor alternative whenever access, weather, mobility, cost or family circumstances make an outing unsuitable. A parent or responsible adult agrees the location and supervision. No student enters water, approaches wildlife, collects organisms or visits an unsafe location. No paid trip, purchase or precise location disclosure is required.',es:'Elige la alternativa de interior siempre que el acceso, el clima, la movilidad, el coste o las circunstancias familiares hagan inadecuada una salida. Un padre o adulto responsable acuerda el lugar y la supervisión. Ningún estudiante entra en el agua, se acerca a animales salvajes, recoge organismos ni visita un lugar inseguro. No se exige ningún viaje de pago, compra ni revelar la ubicación exacta.'}}}},
 {{t:{{en:'Regional inclusion',es:'Inclusión regional'}},d:{{en:'Use student examples from New Zealand, Australia, Japan and other Asian locations, while identifying their actual season and habitat. Northern and Southern Hemisphere seasons differ. Local and Indigenous knowledge is included through named, appropriately sourced perspectives and permissions, not invented cultural generalisations.',es:'Usa ejemplos de estudiantes de Nueva Zelanda, Australia, Japón y otros lugares de Asia, indicando su estación y hábitat reales. Las estaciones difieren entre el hemisferio norte y el sur. El conocimiento local e indígena se incluye con perspectivas nombradas, bien fundamentadas y con permiso, no con generalizaciones culturales inventadas.'}}}},
 {{t:{{en:'Media, privacy and authenticity',es:'Medios, privacidad y autenticidad'}},d:{{en:'Use age-appropriate, school-approved media submission and local retention rules. No public posting is required. Authenticity is supported through process clips and short teacher questions.',es:'Usa un envío de medios apropiado para la edad y aprobado por el colegio, con las normas locales de conservación. No se exige publicar en público. La autenticidad se apoya con clips del proceso y preguntas breves del profesor.'}}}}];
const ae=document.getElementById('olp-acc');
ACC.forEach(a=>{{ const b=document.createElement('button'); b.type='button'; b.className='olp-x'; b.setAttribute('aria-expanded','false'); b.textContent=X(a.t); const d=document.createElement('div'); d.className='olp-xb'; d.hidden=true; d.textContent=X(a.d); b.addEventListener('click',()=>{{const o=b.getAttribute('aria-expanded')==='true'; b.setAttribute('aria-expanded',!o); d.hidden=o;}}); ae.append(b,d); }});
"""
    write("syllabus/index.html", shell(3, "Course Layout and Syllabus", "Estructura y programa del curso", body, [("../", "&larr; Our Living Planet", "&larr; Nuestro planeta vivo")], script))

def project():
    proj = []
    for realm, t, q, inv, prod, qual, acc, rel in PROJECTS:
        proj.append({"realm": realm, "t": t, "q": q, "inv": inv, "prod": prod, "qual": qual, "acc": acc, "rel": rel})
    realms = {k: {"en": v[0], "es": v[1], "c": v[2]} for k, v in REALMS.items()}
    ms = json.dumps(MILESTONES, ensure_ascii=False)
    rubric = [("Question and plan", "Pregunta y plan", "Focused question, recorded prediction and a safe, feasible method.", "Pregunta concreta, predicción registrada y un método seguro y viable."),
              ("Method and original evidence", "Método y evidencia original", "Traceable method, fair comparison or standard sampling and honest results.", "Método trazable, comparación justa o muestreo estándar y resultados honestos."),
              ("Scientific understanding", "Comprensión científica", "Accurate mechanisms, relevant vocabulary and correct use of the model.", "Mecanismos exactos, vocabulario pertinente y uso correcto del modelo."),
              ("Analysis and evaluation", "Análisis y evaluación", "At least two results, a justified interpretation and a meaningful limitation.", "Al menos dos resultados, una interpretación justificada y una limitación significativa."),
              ("Communication and reflection", "Comunicación y reflexión", "Clear visual/oral explanation, individual understanding and a realistic next step.", "Explicación visual u oral clara, comprensión individual y un siguiente paso realista.")]
    rub_js = json.dumps([{"t": {"en": a, "es": b}, "d": {"en": c, "es": d}} for a, b, c, d in rubric], ensure_ascii=False)
    body = f"""
<section class="olp-hero">
  <span class="olp-badge">{T("Mid-year Field Notes", "Notas de campo de mitad de año")}</span>
  <h1>{T("Your question. Your evidence.", "Tu pregunta. Tu evidencia.")} <em>{T("Your project.", "Tu proyecto.")}</em></h1>
  <p>{T("A four-week guided project block from 7 June 2027. Students choose one focused question, work through five milestones and finish with a documentary and a short oral defence.", "Un bloque de proyecto guiado de cuatro semanas desde el 7 de junio de 2027. Los estudiantes eligen una pregunta concreta, avanzan por cinco hitos y terminan con un documental y una breve defensa oral.")}</p>
  <div class="olp-btnrow" style="margin-top:1rem"><a class="btn btn--signal" href="../../../assets/pdf/student-project-bank.pdf" download>{T("Download the Student Project Bank (PDF)", "Descargar el Banco de proyectos (PDF)")}</a></div>
</section>

<section>
  <h2 class="olp-h2">{T("How the science course projects work", "Cómo funcionan los proyectos del curso de ciencias")}</h2>
  <p class="olp-sub">{T("One independent science project per term, connected to the content students study. The aim: experience what it is like to work as a scientist, building curiosity, independence, critical thinking and scientific understanding. The PDF has the full detail.", "Un proyecto científico independiente por trimestre, conectado con los contenidos que estudian. El objetivo: vivir cómo trabaja un científico, desarrollando curiosidad, autonomía, pensamiento crítico y comprensión científica. El PDF tiene todo el detalle.")}</p>
  <div class="olp-grid olp-grid--3"><div class="olp-card"><span class="olp-num">1</span><h3>{T("Student curiosity and ownership", "Curiosidad y autonomía del estudiante")}</h3><p>{T("The starting point is always something the student is genuinely interested in. Students explore their own interests, discuss ideas in lessons, and the teacher helps turn them into focused, realistic scientific questions. Students have considerable freedom, provided the project connects with the course and involves meaningful scientific thinking.", "El punto de partida es siempre algo que interesa de verdad al estudiante. Exploran sus propios intereses, comentan ideas en clase y el profesor les ayuda a convertirlos en preguntas científicas concretas y realistas. Tienen mucha libertad, siempre que el proyecto se conecte con el curso e implique pensamiento científico real.")}</p></div><div class="olp-card"><span class="olp-num">2</span><h3>{T("Learning through the scientific method", "Aprender con el método científico")}</h3><p>{T("Every project follows the scientific method, adapted to age, level and chosen investigation: ask questions, research, predict, plan, gather evidence, find patterns, analyse, conclude and reflect. It does not have to be a lab experiment. It can be fieldwork, observation, interviews, data analysis, comparisons, model building or practical experiments.", "Todo proyecto sigue el método científico, adaptado a la edad, el nivel y la investigación elegida: preguntar, investigar, predecir, planificar, reunir evidencia, hallar patrones, analizar, concluir y reflexionar. No tiene que ser un experimento de laboratorio: puede ser trabajo de campo, observación, entrevistas, análisis de datos, comparaciones, maquetas o experimentos prácticos.")}</p></div><div class="olp-card"><span class="olp-num">4</span><h3>{T("Flexibility in the final product", "Flexibilidad en el producto final")}</h3><p>{T("Students choose how to communicate their findings: documentary, video, presentation, scientific report, poster, physical model, photo journal or field notebook. The format should suit the investigation and the student. The quality of scientific thinking and understanding is assessed, not the ability to produce a professionally edited video.", "Los estudiantes eligen cómo comunicar sus hallazgos: documental, vídeo, presentación, informe científico, póster, maqueta, diario fotográfico o cuaderno de campo. El formato debe ajustarse a la investigación y al estudiante. Se evalúa la calidad del pensamiento y la comprensión científica, no la habilidad para editar un vídeo profesional.")}</p></div><div class="olp-card"><span class="olp-num">6</span><h3>{T("Authentic student work and AI", "Trabajo auténtico y uso de IA")}</h3><p>{T("The project must represent the student's own thinking, investigation, understanding and conclusions. Where school policy permits, students may use AI to understand concepts or explore ideas, but AI must not generate the work they submit. Photos, measurements, observations, drafts, discussions and reflections show genuine involvement as the investigation develops.", "El proyecto debe reflejar el pensamiento, la investigación, la comprensión y las conclusiones del propio estudiante. Si la política del colegio lo permite, pueden usar IA para entender conceptos o explorar ideas, pero la IA no debe generar el trabajo entregado. Fotos, mediciones, observaciones, borradores, conversaciones y reflexiones muestran la participación real a lo largo de la investigación.")}</p></div><div class="olp-card"><span class="olp-num">8</span><h3>{T("Organisation in the LMS", "Organización en el LMS")}</h3><p>{T("Each course has a dedicated project module with the overall instructions, the detailed assessment rubric and five separate milestone assignments. Everything is available from the beginning, and students submit the completed project through the main project assignment.", "Cada curso tiene un módulo de proyecto con las instrucciones generales, la rúbrica detallada y cinco tareas de hito independientes. Todo está disponible desde el principio y los estudiantes entregan el proyecto final en la tarea principal del proyecto.")}</p></div></div>
  <div class="olp-card olp-how"><span class="olp-num">3</span><h3>{T("Progressive development through five milestones", "Desarrollo progresivo en cinco hitos")}</h3><p>{T("Instead of one large independent task, the process is divided into five manageable milestones, normally about two weeks apart. They are not five separate assignments: they are progressive stages of the same investigation. Each one lets the teacher review progress, give individual feedback and help the student overcome difficulties before moving on.", "En lugar de una tarea grande e independiente, el proceso se divide en cinco hitos manejables, normalmente separados unas dos semanas. No son cinco tareas distintas: son etapas progresivas de la misma investigación. Cada hito permite al profesor revisar el avance, dar retroalimentación individual y ayudar a superar dificultades antes de seguir.")}</p>
  <ol class="olp-mslist"><li><b>{T("Milestone 1: Question and curiosity", "Hito 1: Pregunta y curiosidad")}</b><span>{T("Choose a topic, develop an investigation question and explain the motivation behind it.", "Elegir un tema, formular una pregunta de investigación y explicar qué la motiva.")}</span></li><li><b>{T("Milestone 2: Research, prediction and planning", "Hito 2: Investigación, predicción y planificación")}</b><span>{T("Build background knowledge, make a hypothesis or prediction where appropriate, and design the investigation.", "Desarrollar conocimientos previos, plantear una hipótesis o predicción cuando proceda y diseñar la investigación.")}</span></li><li><b>{T("Milestone 3: Investigation and evidence", "Hito 3: Investigación y evidencia")}</b><span>{T("Carry out the investigation and collect authentic evidence: observations, measurements, photographs or data.", "Realizar la investigación y reunir evidencia auténtica: observaciones, mediciones, fotografías o datos.")}</span></li><li><b>{T("Milestone 4: Analysis and interpretation", "Hito 4: Análisis e interpretación")}</b><span>{T("Organise the evidence, identify patterns, explain findings and begin the final product.", "Organizar la evidencia, identificar patrones, explicar los hallazgos y empezar el producto final.")}</span></li><li><b>{T("Milestone 5: Conclusion and reflection", "Hito 5: Conclusión y reflexión")}</b><span>{T("Answer the original question, evaluate limitations, suggest improvements and prepare the final product.", "Responder a la pregunta original, evaluar las limitaciones, proponer mejoras y preparar el producto final.")}</span></li><li class="olp-mslist__final"><b>{T("Final project submission", "Entrega final del proyecto")}</b><span>{T("Bring the five stages together and communicate the completed investigation.", "Reunir las cinco etapas y comunicar la investigación completa.")}</span></li></ol></div>
  <div class="olp-card olp-how"><span class="olp-num">5</span><h3>{T("Assessment", "Evaluación")}</h3><p>{T("Students receive a detailed rubric at the start so they know exactly what is expected. Each criterion has five clearly defined performance levels with specific descriptors.", "Los estudiantes reciben una rúbrica detallada al empezar, para saber exactamente qué se espera. Cada criterio tiene cinco niveles de desempeño claramente definidos con descriptores específicos.")}</p>
  <table class="olp-wtab"><tbody><tr><td>{T("Scientific thinking and scientific method", "Pensamiento científico y método científico")}</td><td><div class="olp-wt"><i style="width:100%"></i></div></td><td><b>25%</b></td></tr><tr><td>{T("Evidence and research", "Evidencia e investigación")}</td><td><div class="olp-wt"><i style="width:80%"></i></div></td><td><b>20%</b></td></tr><tr><td>{T("Course-specific scientific understanding", "Comprensión científica propia del curso")}</td><td><div class="olp-wt"><i style="width:80%"></i></div></td><td><b>20%</b></td></tr><tr><td>{T("Analysis and conclusion", "Análisis y conclusión")}</td><td><div class="olp-wt"><i style="width:60%"></i></div></td><td><b>15%</b></td></tr><tr><td>{T("Reflection and improvement", "Reflexión y mejora")}</td><td><div class="olp-wt"><i style="width:40%"></i></div></td><td><b>10%</b></td></tr><tr><td>{T("Communication and authentic student voice", "Comunicación y voz auténtica del estudiante")}</td><td><div class="olp-wt"><i style="width:20%"></i></div></td><td><b>5%</b></td></tr><tr><td>{T("Project process and milestones", "Proceso del proyecto e hitos")}</td><td><div class="olp-wt"><i style="width:20%"></i></div></td><td><b>5%</b></td></tr><tr class="olp-wtab__tot"><td>{T("Total", "Total")}</td><td></td><td><b>100%</b></td></tr></tbody></table></div>
  <div class="olp-grid olp-grid--3" style="margin-top:1rem"><div class="olp-card olp-hrs"><span class="olp-badge" style="justify-self:start">{T("Junior High", "Secundaria inicial")}</span><b class="olp-big">5-10 {T("hours", "horas")}</b><p>{T("Total workload across the term, including milestones and final submission.", "Carga total durante el trimestre, incluidos los hitos y la entrega final.")}</p></div><div class="olp-card olp-hrs"><span class="olp-badge" style="justify-self:start">{T("US Diploma High School", "Bachillerato del Diploma de EE. UU.")}</span><b class="olp-big">15-20 {T("hours", "horas")}</b><p>{T("Greater independence, scientific depth, research and analysis.", "Mayor autonomía, profundidad científica, investigación y análisis.")}</p></div><div class="olp-card olp-hrs"><span class="olp-badge" style="justify-self:start">{T("Deadline", "Fecha límite")}</span><b class="olp-big">{T("1 week before the end", "1 semana antes del final")}</b><p>{T("The final project is normally submitted one week before the end of the course.", "El proyecto final se entrega normalmente una semana antes del final del curso.")}</p></div></div>
  <div class="olp-card olp-how"><h3>{T("Why it matters", "Por qué importa")}</h3><p>{T("Beyond scientific knowledge, projects teach students to manage their time, take responsibility for their learning, investigate independently, respond to feedback, solve problems and communicate findings. The goal is for students to finish feeling they investigated something meaningful to them, not just completed another school assignment.", "Más allá del conocimiento científico, los proyectos enseñan a gestionar el tiempo, asumir la responsabilidad del aprendizaje, investigar con autonomía, responder a la retroalimentación, resolver problemas y comunicar hallazgos. La meta es que terminen sintiendo que investigaron algo significativo para ellos, no que cumplieron otra tarea escolar más.")}</p></div>
</section>

<section>
  <h2 class="olp-h2">{T("Four weeks, five milestones, one showcase", "Cuatro semanas, cinco hitos, una presentación")}</h2>
  <p class="olp-sub">{T("Milestones mean students never submit everything at once. Tap a milestone to see what it asks for.", "Los hitos evitan que los estudiantes entreguen todo de una vez. Toca un hito para ver qué se pide.")}</p>
  <div class="olp-step" id="olp-ms"></div>
  <div class="olp-prog" aria-live="polite"><div class="olp-prog__top"><b>{T("Course completion", "Avance del curso")}</b><span id="olp-pv">0%</span></div><div class="olp-prog__bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="olp-pb"><i id="olp-pf"></i><u style="left:6.67%"></u><u style="left:13.33%"></u><u style="left:20%"></u><u style="left:26.67%"></u><u style="left:33.33%"></u></div><div class="olp-prog__key"><span>{T("5 milestones = one third", "5 hitos = un tercio")}</span><span>{T("Final = two thirds", "Final = dos tercios")}</span></div></div>
  <div class="olp-detail" id="olp-msdet" aria-live="polite"></div>
</section>

<section>
  <h2 class="olp-h2">{T("How the grade works", "Cómo funciona la nota")}</h2>
  <p class="olp-sub">{T("Each milestone is worth 10 points, the final submission 100. Milestones handed in on time make one third of the grade; the final submission, two thirds. Try it.", "Cada hito vale 10 puntos y la entrega final 100. Los hitos entregados a tiempo suman un tercio de la nota; la entrega final, dos tercios. Pruébalo.")}</p>
  <div class="olp-calc">
    <div class="olp-card"><h3>{T("Milestones handed in on time", "Hitos entregados a tiempo")}</h3><div id="olp-cks" class="olp-row3"></div>
      <label class="field__label" for="olp-fin">{T("Final submission score (out of 100)", "Puntuación de la entrega final (sobre 100)")}: <b id="olp-finv">80</b></label><input id="olp-fin" type="range" min="0" max="100" value="80" style="accent-color:var(--accent);width:100%"></div>
    <div class="olp-card"><h3>{T("Your total", "Tu total")}</h3><p class="olp-big" id="olp-total">0%</p>
      <div class="olp-bar" aria-hidden="true"><i id="olp-b1" style="background:var(--signal);width:0"></i><i id="olp-b2" style="background:var(--accent);width:0"></i></div>
      <p id="olp-tt" style="margin:0"></p><p class="olp-note" style="margin:0">{T("Proposed weighting: 5 milestones x 10 = 50 points (one third of 150) and the final 100 points (two thirds).", "Ponderación propuesta: 5 hitos x 10 = 50 puntos (un tercio de 150) y la entrega final de 100 puntos (dos tercios).")}</p></div>
  </div>
</section>

<section>
  <h2 class="olp-h2">{T("What students hand in", "Qué entregan los estudiantes")}</h2>
  <div class="olp-grid">
    <div class="olp-card"><h3>{T("A 3-4 minute documentary", "Un documental de 3-4 minutos")}</h3><p>{T("Or a model walkthrough, or a photo sequence with voice.", "O un recorrido del modelo, o una secuencia de fotos con voz.")}</p></div>
    <div class="olp-card"><h3>{T("Process evidence", "Evidencia del proceso")}</h3><p>{T("At least one short uncut clip, or a live method demonstration.", "Al menos un clip corto sin editar, o una demostración del método en vivo.")}</p></div>
    <div class="olp-card"><h3>{T("A visual results comparison", "Una comparación visual de resultados")}</h3><p>{T("A labelled graph, a measured comparison or a clearly explained evidence board.", "Un gráfico rotulado, una comparación medida o un tablero de evidencias bien explicado.")}</p></div>
    <div class="olp-card"><h3>{T("A short oral defence", "Una breve defensa oral")}</h3><p>{T("One conclusion, two pieces of evidence, one limitation and a next step.", "Una conclusión, dos evidencias, una limitación y un siguiente paso.")}</p></div>
    <div class="olp-card"><h3>{T("Sources and help", "Fuentes y ayuda")}</h3><p>{T("A record of sources and assistance, spoken or shown briefly. No extended written report.", "Un registro de fuentes y ayuda, dicho o mostrado brevemente. Sin informe escrito extenso.")}</p></div>
  </div>
</section>

<section>
  <h2 class="olp-h2">{T("The project rubric: 20 marks", "La rúbrica del proyecto: 20 puntos")}</h2>
  <p class="olp-sub">{T("Five criteria, each marked 0 to 4. Technical film quality and outdoor access earn no extra marks.", "Cinco criterios, cada uno de 0 a 4. La calidad técnica del vídeo y el acceso al exterior no dan puntos extra.")}</p>
  <div class="olp-step" id="olp-rub"></div>
  <div class="olp-detail" id="olp-rubdet" aria-live="polite"></div>
  <p class="olp-note" style="margin-top:.8rem">{T("Scale per criterion: 0 absent · 1 limited · 2 developing · 3 secure · 4 precise and well supported.", "Escala por criterio: 0 ausente · 1 limitado · 2 en desarrollo · 3 sólido · 4 preciso y bien respaldado.")}</p>
</section>

<section>
  <h2 class="olp-h2">{T("The Project Bank: choose a question worth investigating", "El Banco de proyectos: elige una pregunta que valga la pena investigar")}</h2>
  <p class="olp-sub">{T("Twelve prepared options across the three realms and Planet and People. Choose one manageable question with your teacher. You can also propose your own, based on your interests, as long as it is safe, testable and approved.", "Doce opciones preparadas en los tres reinos y Planeta y Personas. Elige una pregunta manejable con tu profesor. También puedes proponer la tuya, según tus intereses, siempre que sea segura, comprobable y aprobada.")}</p>
  <div class="olp-filter" id="olp-filter"></div>
  <div class="olp-grid" id="olp-bank"></div>
  <div class="olp-card" style="margin-top:1rem;border:2px dashed var(--accent)"><h3>{T("Or bring your own idea", "O trae tu propia idea")}</h3><p>{T("Students can choose a different project based on their own interests. It uses the same milestones and rubric, and the teacher approves a safe, focused question in week 1.", "Los estudiantes pueden elegir otro proyecto según sus propios intereses. Usa los mismos hitos y rúbrica, y el profesor aprueba una pregunta segura y concreta en la semana 1.")}</p></div>
</section>
<section class="olp-card"><h3>{T("Before you begin", "Antes de empezar")}</h3><p>{T("Choose the indoor alternative whenever access, weather, mobility, cost or family circumstances make an outing unsuitable. A parent or responsible adult agrees the location and supervision. No student enters water, approaches wildlife, collects organisms or visits an unsafe location.", "Elige la alternativa de interior siempre que el acceso, el clima, la movilidad, el coste o las circunstancias familiares hagan inadecuada una salida. Un padre o adulto responsable acuerda el lugar y la supervisión. Ningún estudiante entra en el agua, se acerca a animales salvajes, recoge organismos ni visita un lugar inseguro.")}</p></section>
"""
    script = f"""
const MS = {ms}, PROJ = {json.dumps(proj, ensure_ascii=False)}, REALMS = {json.dumps(realms, ensure_ascii=False)}, RUB = {rub_js};
const me=document.getElementById('olp-ms'); function olpP(v){{ document.getElementById('olp-pf').style.width=v+'%'; document.getElementById('olp-pv').textContent=Math.round(v)+'%'; document.getElementById('olp-pb').setAttribute('aria-valuenow',Math.round(v)); }}
MS.forEach((m,i)=>{{ const b=document.createElement('button'); b.type='button'; b.className='olp-stepb'; b.innerHTML='<small>'+(ES?'Hito ':'Milestone ')+(i+1)+' · '+(ES?'Semana ':'Week ')+m.wk+'</small><b>'+X(m.t)+'</b>'; b.addEventListener('click',()=>{{ me.querySelectorAll('.olp-stepb').forEach(x=>x.setAttribute('aria-pressed','false')); b.setAttribute('aria-pressed','true'); olpP((i+1)*100/15); document.getElementById('olp-msdet').innerHTML='<h3>'+(ES?'Hito ':'Milestone ')+(i+1)+': '+X(m.t)+'</h3><p>'+X(m.d)+'</p><p class="olp-chips"><span class="olp-chip">10 '+(ES?'puntos':'points')+'</span><span class="olp-chip">'+(ES?'Semana ':'Week ')+m.wk+'</span><span class="olp-chip">'+(ES?'Tutoría de 15 min':'15-min tutorial')+'</span></p>'; }}); me.append(b); if(i===0) b.click(); }});
const fb=document.createElement('button'); fb.type='button'; fb.className='olp-stepb'; fb.innerHTML='<small>'+(ES?'Final':'Final')+' · '+(ES?'Semana 4':'Week 4')+'</small><b>'+(ES?'Documental y defensa oral':'Documentary and oral defence')+'</b>'; fb.addEventListener('click',()=>{{ me.querySelectorAll('.olp-stepb').forEach(x=>x.setAttribute('aria-pressed','false')); fb.setAttribute('aria-pressed','true'); olpP(100); document.getElementById('olp-msdet').innerHTML='<h3>'+(ES?'Entrega final: 100 puntos':'Final submission: 100 points')+'</h3><p>'+(ES?'Se entrega el documental (o recorrido del modelo) y se responde una breve pregunta oral en la tutoría final. Se identifica la siguiente prueba más útil.':'Submit the documentary (or model walkthrough) and answer a brief oral question in the final tutorial. Identify the most useful next test.')+'</p><p class="olp-chips"><span class="olp-chip">100 '+(ES?'puntos':'points')+'</span><span class="olp-chip">'+(ES?'dos tercios de la nota':'two thirds of the grade')+'</span></p>'; }}); me.append(fb);
/* calculator */
const ck=document.getElementById('olp-cks');
MS.forEach((m,i)=>{{ const l=document.createElement('label'); l.className='olp-ck'; l.innerHTML='<input type="checkbox" checked> <span>'+(ES?'Hito ':'M')+(i+1)+' · '+X(m.t)+' (10)</span>'; l.querySelector('input').addEventListener('change',calc); ck.append(l); }});
const fin=document.getElementById('olp-fin'); fin.addEventListener('input',calc);
function calc(){{ const n=[...ck.querySelectorAll('input')].filter(i=>i.checked).length, f=+fin.value; document.getElementById('olp-finv').textContent=f;
  const pm=n*10/150*100, pf=f/150*100, tot=Math.round(pm+pf); document.getElementById('olp-total').textContent=tot+'%'; document.getElementById('olp-b1').style.width=pm+'%'; document.getElementById('olp-b2').style.width=pf+'%';
  document.getElementById('olp-tt').textContent=(ES?'Hitos: ':'Milestones: ')+(n*10)+'/50 · '+(ES?'Final: ':'Final: ')+f+'/100 · '+(ES?'Total: ':'Total: ')+(n*10+f)+'/150'; }}
calc();
/* rubric */
const re=document.getElementById('olp-rub');
RUB.forEach((r,i)=>{{ const b=document.createElement('button'); b.type='button'; b.className='olp-stepb'; b.innerHTML='<small>4 '+(ES?'puntos':'marks')+'</small><b>'+X(r.t)+'</b>'; b.addEventListener('click',()=>{{ re.querySelectorAll('.olp-stepb').forEach(x=>x.setAttribute('aria-pressed','false')); b.setAttribute('aria-pressed','true'); document.getElementById('olp-rubdet').innerHTML='<h3>'+X(r.t)+' (4)</h3><p>'+(ES?'Evidencia para la máxima puntuación: ':'Evidence for full marks: ')+X(r.d)+'</p>'; }}); re.append(b); if(i===0) b.click(); }});
/* bank */
let cur='all'; const flt=document.getElementById('olp-filter'), bank=document.getElementById('olp-bank');
const fopts=[['all',{{en:'All twelve',es:'Las doce'}}]].concat(Object.keys(REALMS).map(k=>[k,REALMS[k]]));
fopts.forEach(([k,l])=>{{ const b=document.createElement('button'); b.type='button'; b.className='olp-tab'; b.setAttribute('aria-pressed',k==='all'); b.textContent=X(l); b.addEventListener('click',()=>{{ cur=k; flt.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed','false')); b.setAttribute('aria-pressed','true'); draw(); }}); flt.append(b); }});
function draw(){{ bank.innerHTML=''; PROJ.filter(p=>cur==='all'||p.realm===cur).forEach(p=>{{ const c=REALMS[p.realm].c; const d=document.createElement('div'); d.className='olp-proj';
  d.innerHTML='<div class="olp-proj__top" style="background:'+c+'"><small>'+X(REALMS[p.realm])+' · '+p.rel+'</small><h3>'+X(p.t)+'</h3></div><p class="olp-proj__q">'+X(p.q)+'</p>';
  const b=document.createElement('button'); b.type='button'; b.className='olp-x'; b.setAttribute('aria-expanded','false'); b.textContent=ES?'Ver el proyecto':'See the project'; const dl=document.createElement('dl'); dl.hidden=true;
  dl.innerHTML='<dt>'+(ES?'Investigación':'Investigation')+'</dt><dd>'+X(p.inv)+'</dd><dt>'+(ES?'Producto final':'Final product')+'</dt><dd>'+X(p.prod)+'</dd><dt>'+(ES?'Calidad científica':'Scientific quality')+'</dt><dd>'+X(p.qual)+'</dd><dt>'+(ES?'Ruta accesible':'Accessible route')+'</dt><dd>'+X(p.acc)+'</dd>';
  b.addEventListener('click',()=>{{ const o=b.getAttribute('aria-expanded')==='true'; b.setAttribute('aria-expanded',!o); dl.hidden=o; }}); d.append(b,dl); bank.append(d); }}); }}
draw();
"""
    write("project/index.html", shell(3, "Student Project", "Proyecto del estudiante", body, [("../", "&larr; Our Living Planet", "&larr; Nuestro planeta vivo")], script))

def laboratory():
    cards = ""
    for t in TERMS:
        live = t["id"] in (1, 2, 3, 4)
        labs = "".join(f'<li><b>{r["L"]}</b> + {r["H"]}</li>' for r in t["rows"])
        tag = f'<span class="olp-tag olp-tag--live">{T("Preview ready", "Vista previa lista")}</span>' if live else f'<span class="olp-tag olp-tag--soon">{T("Coming soon", "Próximamente")}</span>'
        inner = f'<img class="olp-tile__ic olp-tile__ph" src="../../../assets/photos/{["land-mountain","fresh-lake","ocean-reef","people-solar"][t["id"]-1]}.jpg" alt="" loading="lazy">{tag}<h3>{T("Term", "Trimestre")} {t["id"]}: {T(t["name"]["en"], t["name"]["es"])}</h3><p>{T(t["short"]["en"], t["short"]["es"])}</p><ul style="margin:0;padding-left:1.1rem;color:var(--ink-2);font-size:.9rem">{labs}</ul>'
        if live:
            cards += f'<a class="olp-card olp-tile" href="term-{t["id"]}/">{inner}<span class="olp-tile__go">{T("Open Term", "Abrir Trimestre")} {t["id"]} &rarr;</span></a>'
        else:
            cards += f'<div class="olp-card" style="opacity:.92;border-style:dashed">{inner}</div>'
    body = f"""
<section class="olp-hero">
  <span class="olp-badge">{T("Laboratory · Practicals", "Laboratorio · Prácticas")}</span>
  <h1>{T("The", "El")} <em>{T("Laboratory", "Laboratorio")}</em></h1>
  <p>{T("Every term has three Discovery Labs (digital, following the scientific method) and three Hands-on Practicals (filmed, photographed or modelled at home). They alternate week by week as homework.", "Cada trimestre tiene tres Laboratorios de descubrimiento (digitales, siguiendo el método científico) y tres Prácticas manuales (filmadas, fotografiadas o modeladas en casa). Se alternan semana a semana como tarea.")}</p>
</section>
<section><h2 class="olp-h2">{T("Choose a term", "Elige un trimestre")}</h2><div class="olp-grid olp-grid--4">{cards}</div></section>
"""
    write("laboratory/index.html", shell(3, "Laboratory", "Laboratorio", body, [("../", "&larr; Our Living Planet", "&larr; Nuestro planeta vivo")]))

def term_page(tn, LABS):
    tiles = ""
    for l in LABS:
        live = l.get("live")
        kind = f'<span class="olp-tag olp-tag--lab">{T("Discovery Lab (digital)", "Laboratorio de descubrimiento (digital)")}</span>' if l["kind"] == "lab" else f'<span class="olp-tag olp-tag--hands">{T("Hands-on Practical", "Práctica manual")}</span>'
        state = f'<span class="olp-tag olp-tag--live">{T("Full preview", "Vista previa completa")}</span>' if live else f'<span class="olp-tag olp-tag--soon">{T("Coming soon", "Próximamente")}</span>'
        inner = f'<div class="olp-lab"><span class="olp-num">{l["n"]}</span><div style="display:grid;gap:.4rem">{kind}<h3 style="margin:0">{l["code"]} &middot; {T(l["t"]["en"], l["t"]["es"])}</h3></div></div>{lab_art(l["art"])}<p>{T(l["q"]["en"], l["q"]["es"])}</p>{state}'
        href = f'{l["slug"]}/activity.html' if live else f'{l["slug"]}/'
        tiles += f'<a class="olp-card olp-tile" href="{href}">{inner}<span class="olp-tile__go">{T("Open", "Abrir")} &rarr;</span></a>'
    body = f"""
<section class="olp-hero">
  <span class="olp-badge">{T(TN[tn][0], TN[tn][1])}</span>
  <h1>{T("Term", "Trimestre")} {tn} <em>{T("practicals", "prácticas")}</em></h1>
  <p>{T(TN[tn][2], TN[tn][3])}</p>
</section>
<section><div class="olp-grid">{tiles}</div></section>
<p class="olp-foot">{T("Only the first Discovery Lab is built as a full preview. The others open their briefs while they are in development.", "Solo el primer Laboratorio de descubrimiento está construido como vista previa completa. Los demás abren sus enunciados mientras están en desarrollo.")}</p>
"""
    write(f"laboratory/term-{tn}/index.html", shell(4, f"Term {tn} practicals", f"Prácticas del Trimestre {tn}", body, [("../", "&larr; Laboratory", "&larr; Laboratorio")]))

def placeholders(tn, LABS):
    for l in LABS:
        if l.get("live"): continue
        kind = T("Discovery Lab (digital)", "Laboratorio de descubrimiento (digital)") if l["kind"] == "lab" else T("Hands-on Practical", "Práctica manual")
        body = f"""
<section class="olp-hero" style="position:relative">
  <span class="olp-badge">{T("Coming soon", "Próximamente")}</span>
  <h1>{l["code"]} &middot; <em>{T(l["t"]["en"], l["t"]["es"])}</em></h1>
  <p>{T(l["q"]["en"], l["q"]["es"])}</p>
  <div class="olp-pills"><span class="olp-pill">{T(TN[tn][0], TN[tn][1])}</span><span class="olp-pill">{kind}</span><span class="olp-pill">{T("Slot", "Tarea")} {l["n"]} / 6</span></div>
</section>
<section>
  <p class="olp-note">{T("This activity is in development. Below is the brief as written for the course (the PDF is in English). The interactive version will follow the same format as Snowline Secrets.", "Esta actividad está en desarrollo. Abajo está el enunciado tal como se redactó para el curso (el PDF está en inglés). La versión interactiva seguirá el mismo formato que Secretos de la línea de nieve.")}</p>
  <div class="olp-btnrow" style="margin:1rem 0"><a class="btn btn--signal" href="../../../../../assets/pdf/{l["pdf"]}" download>{T("Download the PDF", "Descargar el PDF")}</a><a class="btn" href="../">{T("Back to Term", "Volver al Trimestre")} {tn}</a></div>
  <iframe class="olp-pdf" title="{l["code"]} PDF" src="../../../../../assets/pdf/{l["pdf"]}#toolbar=0&navpanes=0"></iframe>
</section>
"""
        write(f"laboratory/term-{tn}/{l['slug']}/index.html", shell(5, f"{l['code']} {l['t']['en']}", f"{l['code']} {l['t']['es']}", body, [("../", f"&larr; Term {tn} practicals", f"&larr; Prácticas del Trimestre {tn}")]))

if __name__ == "__main__":
    copy_pdfs(); hub(); concept(); syllabus(); project(); laboratory(); term_page(1, LABS_T1); term_page(2, LABS_T2); term_page(3, LABS_T3); term_page(4, LABS_T4); placeholders(1, LABS_T1); placeholders(2, LABS_T2); placeholders(3, LABS_T3); placeholders(4, LABS_T4)
    print("pages built")

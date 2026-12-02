# -*- coding: utf-8 -*-
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAB = os.path.join(ROOT, "courses", "our-living-planet", "laboratory")

HELP = '''
const PHP = "../../../../../assets/photos/";
const PH = (n, alt) => `<img class="lp-ph" src="${PHP}${n}.jpg" alt="${alt}" loading="lazy">`;
const CREDIT = (items) => `<p class="lp-credit">${L("Photos", "Fotos")}: ${items} &middot; Wikimedia Commons</p>`;
'''
STYLE = '''<style>
.lp-ph{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:12px;box-shadow:0 6px 0 rgba(0,0,0,.08),0 14px 24px -12px rgba(0,0,0,.4)}
.lp-duo{display:grid;grid-template-columns:repeat(auto-fit,minmax(14rem,1fr));gap:.8rem;margin-bottom:.8rem}
.lp-duo .lp-ph{aspect-ratio:16/9}
.lp-credit{font-size:.72rem;color:var(--ink-2,#555);margin:.6rem 0 0}
.sl-obs__card .lp-ph{aspect-ratio:4/3;margin-bottom:.4rem}
</style>
</head>'''

CFG = {
    "term-1/l1-snowline-secrets": dict(
        backdrop="land-mountain",
        credit='Olympic National Park (public domain), Bouke ten Cate (CC BY 4.0), Robert Flogaus-Faust (CC BY 4.0), Indigo Wolfsbane (public domain)',
        funcs={"plantSVG": "k"},
    ),
    "term-2/f1-catchment-in-a-cloudburst": dict(
        backdrop="valley",
        credit='National Park Service (public domain), Marco Dias (CC BY 3.0), W.carter (CC0), Tree Lawn (CC0)',
        funcs={"houseSVG": "w = 120", "gardenSVG": "w = 120", "roadSVG": "w = 120"},
    ),
    "term-3/o1-rockpool-survival": dict(
        backdrop="shore",
        credit='USFWS (public domain), James St. John (CC BY 2.0), Edwardtbabinski (CC BY 2.5), Nuno Miguel Valente (CC BY 3.0)',
        funcs={"animalSVG": "T, w = 130"},
    ),
    "term-4/p1-the-reuse-reveal": dict(
        backdrop=None,
        credit='Alanthebox (CC0), Worlds Direction (CC0), Femivaco (CC BY 4.0)',
        funcs={"cupSVG": "w = 110", "bottleSVG": "w = 110", "washSVG": "w = 110"},
    ),
}
BODY = {
    "plantSVG": '`${PH({A:"cushion",B:"tussock",C:"willow"}[k], {A:L("Cushion plant","Planta en cojín"),B:L("Alpine grass","Hierba alpina"),C:L("Creeping willow","Sauce rastrero")}[k])}`',
    "houseSVG": 'PH("roof", L("A roof: a hard, impervious surface", "Un tejado: una superficie dura e impermeable"))',
    "gardenSVG": 'PH("lawn", L("A lawn and garden: a pervious surface", "Un jardín con césped: una superficie permeable"))',
    "roadSVG": 'PH("road", L("A road: a hard, impervious surface", "Una calle: una superficie dura e impermeable"))',
    "animalSVG": 'PH({A:"limpet",B:"mussel",C:"anemone"}[T], L("A real animal like this model type (the model animal is fictional)", "Un animal real parecido a este tipo del modelo (el animal del modelo es ficticio)"))',
    "cupSVG": 'PH("cups", L("Disposable paper cups: used once, then thrown away", "Vasos de papel desechables: se usan una vez y se tiran"))',
    "bottleSVG": 'PH("bottles", L("Reusable bottles: made once, used many times", "Botellas reutilizables: se fabrican una vez y se usan muchas veces"))',
    "washSVG": 'PH("washing", L("Washing and refilling a reusable bottle", "Lavar y rellenar una botella reutilizable"))',
}

for rel, c in CFG.items():
    p = os.path.join(LAB, rel, "activity.html")
    s = open(p, encoding="utf-8").read()
    if "const PHP =" in s:
        print("already", rel); continue
    # replace picture functions
    for fn, args in c["funcs"].items():
        pat = re.compile(r"function " + fn + r"\([^)]*\) \{(?:[^\n]*\}\n|[\s\S]*?\n\}\n)")
        assert pat.search(s), fn
        s = pat.sub("function %s(%s) { return %s; }\n" % (fn, args, BODY[fn]), s, count=1)
    # helpers right before the first picture function
    first = list(c["funcs"])[0]
    i = s.index("function " + first)
    s = s[:i] + HELP + s[i:]
    # orient hero for L1: replace svg diagram with real photos
    if rel.startswith("term-1"):
        pat = re.compile(r"host\.innerHTML = `<svg viewBox=\"0 0 520 190\"[\s\S]*?</svg>\n")
        assert pat.search(s)
        s = pat.sub('host.innerHTML = `<div class="lp-duo">${PH("land-mountain", L("Alpine meadow with snow patches", "Prado alpino con manchas de nieve"))}${PH("cushion", L("A cushion plant in flower beside melting snow", "Una planta en cojín en flor junto a la nieve que se derrite"))}</div>\n', s, count=1)
    # credits at the end of orient and observation
    s = s.replace("\n  },\n\n  observation(host", '\n    host.insertAdjacentHTML("beforeend", CREDIT(%r));\n  },\n\n  observation(host' % c["credit"], 1)
    s = s.replace("\n  },\n\n  investigate(host", '\n    host.insertAdjacentHTML("beforeend", CREDIT(%r));\n  },\n\n  investigate(host' % c["credit"], 1)
    # 3D backdrop photo
    if c["backdrop"]:
        pat = re.compile(r"scene\.background = canv\(4, 256,[^\n]*\n")
        assert pat.search(s)
        s = pat.sub('scene.background = new T.TextureLoader().load(PHP + "%s.jpg", tx => { tx.encoding = T.sRGBEncoding; }); scene.fog = null;\n' % c["backdrop"], s, count=1)
    s = s.replace("</head>", STYLE, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("patched", rel)

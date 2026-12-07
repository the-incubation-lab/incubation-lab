"""Premium trailer builder (v3).
usage: python build2.py <workdir> <lang> <out.mp4>
workdir: raw.webm, marks.txt (from sync-markers.py), guide.pdf (from the recorder)."""
import sys, os, subprocess, asyncio, wave, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import edge_tts, pymupdf

W, LANG, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
ES = LANG == "es"
FB = "C:/Windows/Fonts/segoeuib.ttf"; FR = "C:/Windows/Fonts/segoeui.ttf"; FX = "C:/Windows/Fonts/seguibl.ttf"
if not os.path.exists(FX): FX = FB
VOICE = "es-ES-AlvaroNeural" if ES else "en-GB-RyanNeural"
TITLE = "Our Living Planet"
# CGA Slide Design Standard (Drive, CGA Branding Resources): red #DD0426, off-white #F6F4ED, black, white; Mona Sans headlines, Geist body; official wordmark only; no gradients
CRED = (221, 4, 38); CINK = (0, 0, 0); CCREAM = (246, 244, 237)
BR = os.path.dirname(os.path.abspath(__file__)) + "/brand/"
FMONA = BR + "MonaSans-SemiBold.ttf"; FGEI = BR + "Geist-Regular.ttf"; FGEIS = BR + "Geist-SemiBold.ttf"
MARK = Image.open(BR + "cga-wordmark-red.png").convert("RGBA").crop(Image.open(BR + "cga-wordmark-red.png").getbbox())
def mark(w): return MARK.resize((w, int(MARK.height * w / MARK.width)), Image.LANCZOS)
GOLD = CRED
FPS = 30
XF = 0.35  # transition length

# key, kicker, headline, voice line, min seconds, source video
SEG = [
 ("hook", "A NEW COURSE", "OUR LIVING PLANET", "What shapes the life around you? How are forests, rivers, oceans and your choices connected?", 6.0),
 ("concept", "THE COURSE", "SCIENCE, CONNECTED", "Our Living Planet brings together biology, geography, climate and environmental science.", 0),
 ("l1", "DISCOVERY LAB · LAND", "VIRTUAL LABS", "Through virtual Discovery Labs", 2.6),
 ("f1", "HANDS-ON", "FIELD INVESTIGATIONS", "and hands-on investigations,", 2.6),
 ("o1", "DISCOVERY LAB · OCEAN", "MARINE LIFE", "you'll explore extraordinary organisms", 2.6),
 ("p1", "PLANET + PEOPLE", "CHANGING ENVIRONMENTS", "and changing environments,", 2.6),
 ("project", "PROJECTS", "ONE SCIENTIFIC PROJECT", "and follow your curiosity through one project, completed using the scientific method.", 0),
 ("end", "", "", "Our Living Planet. Connect ideas. Think scientifically. See your world differently.", 0),
]
print("chars", sum(len(x[3]) for x in SEG))
if "--count" in sys.argv: sys.exit()
def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode().strip())
ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]

VOICE_ENGINE = os.environ.get("TRAILER_VOICE", "elevenlabs")
if VOICE_ENGINE == "elevenlabs":
    sys.path.insert(0, "C:/Users/dugue/Documents/Claude/discovery-lab/tools/trailer")
    import el
    for k, _, _, line, _ in SEG:
        if not os.path.exists(f"{W}/v_{k}.mp3"): el.tts(line, LANG, f"{W}/v_{k}.mp3")  # never pay twice for unchanged audio
else:
    async def tts():
        for k, _, _, line, _ in SEG:
            await edge_tts.Communicate(line, VOICE, rate="+6%").save(f"{W}/v_{k}.mp3")
    asyncio.run(tts())

BRANDED = "C:/Users/dugue/Documents/Claude/incubating-lab/assets/"
DOCS0 = {"concept": "pdf/course-layout-and-syllabus.pdf", "l1": "pdf/l1-snowline-secrets.pdf", "f1": "pdf/f1-catchment-in-a-cloudburst.pdf",
        "o1": "pdf/o1-rockpool-survival.pdf", "p1": "pdf/p1-the-reuse-reveal.pdf", "project": "pdf/milestone-1-question-and-curiosity.pdf",
        "hook": "trailer/olp-branded.png"}
DOCS = {}  # no branded-resource overlays (Diego 2026-12-08)
def docimg(k, w=250):
    f = BRANDED + DOCS[k]
    if f.endswith(".pdf"):
        pg = pymupdf.open(f)[0]; z = w / pg.rect.width; pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z))
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    else:
        im = Image.open(f).convert("RGB"); im = im.resize((w, int(im.height * w / im.width)))
    card = Image.new("RGBA", (im.width + 60, im.height + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([30, 36, im.width + 30, im.height + 36], fill=(0, 0, 0, 150))
    card.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); card.paste(im, (30, 30))
    return card.rotate(-4, expand=True, resample=Image.BICUBIC)

def overlay(kicker, head, path, big=False, key=None):
    """CGA lower-third: white rounded card, red section label (Geist SemiBold), black headline (Mona Sans SemiBold). No gradients."""
    im = Image.new("RGBA", (1280, 720), (0, 0, 0, 0))
    fk = ImageFont.truetype(FGEIS, 22); fh = ImageFont.truetype(FMONA, 64 if big else 50)
    d = ImageDraw.Draw(im)
    tw = max(d.textlength(kicker, font=fk), d.textlength(head, font=fh))
    ch = 150 if big else 128; x0, y1 = 48, 672; y0 = y1 - ch; x1 = x0 + int(tw) + 72
    sh = Image.new("RGBA", (1280, 720), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 6, x1, y1 + 6], 18, fill=(0, 0, 0, 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, y0, x1, y1], 18, fill=(255, 255, 255, 255))
    d.text((x0 + 36, y0 + 24), kicker, font=fk, fill=CRED + (255,))
    d.text((x0 + 34, y0 + (52 if big else 50)), head, font=fh, fill=CINK + (255,))
    im.save(path)

def clip(src, st, L, out, speed=1.0, ov=None, punch=False):
    """cut L seconds of raw footage starting at st, optionally sped up, with a sliding headline overlay"""
    sp = f"setpts=(PTS-STARTPTS)/{speed:.3f}," if speed > 1 else "setpts=PTS-STARTPTS,"
    zoom = "scale=1344:756,crop=1280:720:(in_w-1280)/2:(in_h-720)/2," if punch else ""
    if ov:
        fc = (f"[0:v]{sp}fps={FPS},{zoom}scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,tpad=stop_mode=clone:stop_duration=30[b];"
              f"[1:v]format=rgba,fade=t=in:st=0.12:d=0.3:alpha=1[o];"
              f"[b][o]overlay=x='-220*pow(max(0\\,1-(t-0.12)/0.45)\\,3)':y=0,trim=duration={L}[v]")
        run(["ffmpeg", "-y", "-ss", f"{st:.2f}", "-i", src, "-loop", "1", "-i", ov, "-filter_complex", fc, "-map", "[v]", "-t", f"{L:.2f}"] + ENC + [out])
    else:
        run(["ffmpeg", "-y", "-ss", f"{st:.2f}", "-i", src, "-vf", f"{sp}fps={FPS},{zoom}scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,tpad=stop_mode=clone:stop_duration=30,trim=duration={L}", "-t", f"{L:.2f}"] + ENC + [out])

def pdf_scroll(L, out, ov):
    doc = pymupdf.open(f"{W}/guide.pdf")
    pw = 700; pages = []
    for pg in doc:
        z = pw / pg.rect.width
        pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z))
        pages.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
    gap = 28
    H = sum(p.height for p in pages) + gap * (len(pages) - 1)
    strip = Image.new("RGB", (pw, H), (30, 30, 40)); y = 0
    for p in pages: strip.paste(p, (0, y)); y += p.height + gap
    bg = Image.new("RGB", (1280, 720)); px = np.zeros((720, 1280, 3), np.uint8)
    yy = np.linspace(0, 1, 720)[:, None]; xx = np.linspace(0, 1, 1280)[None, :]
    px[..., 0] = 16 + 26 * xx; px[..., 1] = 18 + 10 * yy; px[..., 2] = 42 + 48 * (1 - yy) * xx
    bg = Image.fromarray(px)
    shadow = Image.new("RGBA", (pw + 80, 720 + 80), (0, 0, 0, 0)); ImageDraw.Draw(shadow).rectangle([40, 0, pw + 40, 760], fill=(0, 0, 0, 170))
    shadow = shadow.filter(ImageFilter.GaussianBlur(22))
    ovl = Image.open(ov)
    x0 = (1280 - pw) // 2 + 180
    travel = H - 720 + 60
    n = int(L * FPS)
    proc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720", "-r", str(FPS), "-i", "-"] + ENC + [out],
                            stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(n):
        t = i / FPS
        f = min(1, max(0, (t - 0.6) / (L - 1.4)))
        e = f * f * (3 - 2 * f)
        off = int(e * travel)
        # slide in from right during first 0.5 s
        slide = int(600 * (1 - min(1, t / 0.5)) ** 3)
        fr = bg.copy().convert("RGBA")
        fr.alpha_composite(shadow, (x0 - 40 + slide, -20))
        fr.paste(strip.crop((0, off, pw, off + 720)), (x0 + slide, 0))
        a = min(1, max(0, (t - 0.12) / 0.3))
        o2 = ovl.copy(); o2.putalpha(o2.getchannel("A").point(lambda v: int(v * a)))
        dx = int(-220 * max(0, 1 - (t - 0.12) / 0.45) ** 3)
        fr.alpha_composite(o2, (dx, 0) if dx >= 0 else (0, 0)) if dx >= 0 else fr.alpha_composite(o2.crop((-dx, 0, 1280, 720)), (0, 0))
        proc.stdin.write(fr.convert("RGB").tobytes())
    proc.stdin.close(); proc.wait()

A = BRANDED + "pdf/"
def page(name, i, w):
    """render a branded PDF page, removing the small header line that says Pre-IGCSE"""
    d = pymupdf.open(A + name + ".pdf"); pg = d[i]
    for b in pg.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for sp in l["spans"]:
                if "IGCSE" in sp["text"].upper() and sp["bbox"][1] < 60: pg.add_redact_annot(pymupdf.Rect(sp["bbox"]), fill=False)
    pg.apply_redactions()
    z = w / pg.rect.width; pix = pg.get_pixmap(matrix=pymupdf.Matrix(z, z))
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
def card(im, rot):
    c = Image.new("RGBA", (im.width + 80, im.height + 80), (0, 0, 0, 0))
    sh = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([40, 50, im.width + 40, im.height + 50], fill=(0, 0, 0, 80))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16))); c.paste(im, (40, 40))
    return c.rotate(rot, expand=True, resample=Image.BICUBIC)
def ink_bg():
    """CGA off-white field with the official red wordmark, small, top-right"""
    bg = Image.new("RGBA", (1280, 720), CCREAM + (255,)); m = mark(150); bg.alpha_composite(m, (1280 - m.width - 44, 28)); return bg
def showcase(L, out, ov, cards):
    """cards: (image, x, y, appear_time, from_dx, from_dy). Cards are dealt onto the CGA ink background with a slow push-in."""
    bg = ink_bg(); ovl = Image.open(ov); n = int(L * FPS)
    proc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720", "-r", str(FPS), "-i", "-"] + ENC + [out],
                            stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(n):
        t = i / FPS; fr = bg.copy()
        for im, x, y, t0, fx, fy in cards:
            e = 1 - (1 - min(1, max(0, (t - t0) / 0.55))) ** 3
            if e <= 0: continue
            c = im if e >= 1 else im.copy()
            if e < 1: c.putalpha(c.getchannel("A").point(lambda v: int(v * min(1, e * 1.6))))
            fr.alpha_composite(c, (int(x + fx * (1 - e)), int(y + fy * (1 - e))))
        z = 1 + 0.05 * t / L
        if z > 1:
            W2, H2 = int(1280 * z), int(720 * z)
            fr = fr.resize((W2, H2), Image.BILINEAR).crop(((W2 - 1280) // 2, (H2 - 720) // 2, (W2 - 1280) // 2 + 1280, (H2 - 720) // 2 + 720))
        a = min(1, max(0, (t - 0.12) / 0.3)); o2 = ovl.copy(); o2.putalpha(o2.getchannel("A").point(lambda v: int(v * a)))
        fr.alpha_composite(o2)
        proc.stdin.write(fr.convert("RGB").tobytes())
    proc.stdin.close(); proc.wait()
def concept_cards():
    p1 = card(page("course-layout-and-syllabus", 0, 330), 7); p2 = card(page("course-layout-and-syllabus", 1, 330), -6)
    po = card(page("our-living-planet-outline", 0, 440), -2)
    return [(p1, 40, 70, 0.0, -400, 0), (p2, 300, 100, 0.25, -400, 0), (po, 720, 60, 0.45, 500, 0)]
def project_cards():
    names = [("project-guide-and-rubric", 0, 8), ("milestone-1-question-and-curiosity", 0, -5), ("milestone-3-investigation-and-evidence", 0, 4), ("final-project-submission", 0, -3)]
    out = []
    for j, (nm, pi, rot) in enumerate(names):
        out.append((card(page(nm, pi, 320), rot), 20 + j * 268, 90 + (j % 2) * 30, 0.05 + j * 0.3, 0, 600))
    return out

def endcard(L, out):
    """CGA closing: off-white field, large official wordmark top-left, black Mona Sans title, red CTA with white text"""
    GREY = (90, 90, 90)
    m = mark(330)
    ft = ImageFont.truetype(FMONA, 92); fc = ImageFont.truetype(FMONA, 40); fs = ImageFont.truetype(FGEI, 30); fcr = ImageFont.truetype(FGEI, 15)
    CR = "Footage: Wikimedia Commons (Flykit production, Adam Fish, CC BY 3.0; Ifremer, CC BY 4.0; Raysonho, CC0) and Pexels."
    n = int(L * FPS)
    proc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720", "-r", str(FPS), "-i", "-"] + ENC + [out],
                            stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    def mix(c, e): return tuple(int(b + (v - b) * e) for v, b in zip(c, CCREAM))
    for i in range(n):
        t = i / FPS
        def ease(t0): return 1 - (1 - min(1, max(0, (t - t0) / 0.45))) ** 3
        fr = Image.new("RGBA", (1280, 720), CCREAM + (255,))
        e = ease(0.0); mm = m.copy(); mm.putalpha(mm.getchannel("A").point(lambda v: int(v * e))); fr.alpha_composite(mm, (70, 56))
        d = ImageDraw.Draw(fr)
        e = ease(0.15); d.text((70 - int(50 * (1 - e)), 250), "Our Living Planet", font=ft, fill=mix(CINK, e))
        e = ease(0.9); d.text((72, 372), "Connect ideas. Think scientifically. See your world differently.", font=fs, fill=mix(CINK, e))
        e = ease(0.4)
        if e > 0:
            w = d.textlength("Coming soon", font=fc)
            d.rounded_rectangle([72, 450, 72 + w + 64, 524], 37, fill=mix(CRED, e)); d.text((104, 461), "Coming soon", font=fc, fill=mix((255, 255, 255), e) if e < 1 else (255, 255, 255))
        e = ease(0.6); d.text((72, 676), CR, font=fcr, fill=mix(GREY, e))
        proc.stdin.write(fr.convert("RGB").tobytes())
    proc.stdin.close(); proc.wait()

# ---- build segments (video only) ----
STOCK = "C:/Users/dugue/AppData/Local/Temp/claude/s/284935320743/scratchpad/stock"
LABS = ("l1", "o1", "f1", "p1")
def srcinfo(k):
    if k == "concept": f = f"{W}/r_concept2.webm"; return (f, 2.8, dur(f) - 3.6)  # course page: hero, four realms, term card
    if k == "project": f = f"{W}/r_project2.webm"; return (f, 4.2, dur(f) - 5.0)  # project page: scientific method tiles, five milestones
    f = f"{W}/r_{k}.webm"; d = dur(f)
    return (f, d - 8.5, 8.0) if k in LABS else (f, 2.4, d - 2.8)
vids, lens = [], []
for k, kick, head, _, mn in SEG:
    vd = dur(f"{W}/v_{k}.mp3"); L = round(max(vd + (1.0 if k == 'end' else 0.5), mn), 2)
    out = f"{W}/s_{k}.mp4"
    if k == "hook":
        cuts, picks = [], [("forest", 20), ("river", 8), ("ocean", 2), ("people", 12)]
        per = L / len(picks)
        for j, (sk, st) in enumerate(picks):
            cf = f"{W}/h{j}.mp4"; clip(f"{STOCK}/{sk}.webm", st, per, cf); cuts.append(cf)
        with open(f"{W}/hl.txt", "w") as fh:
            for c in cuts: fh.write("file '" + c + "'" + chr(10))
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/hl.txt", "-c", "copy", f"{W}/hook_raw.mp4"])
        overlay(kick, head, f"{W}/o_{k}.png", big=True, key=k)
        run(["ffmpeg", "-y", "-i", f"{W}/hook_raw.mp4", "-loop", "1", "-i", f"{W}/o_{k}.png", "-filter_complex",
             f"[1:v]format=rgba,fade=t=in:st=0.1:d=0.3:alpha=1[o];[0:v][o]overlay=x='-260*pow(max(0\\,1-(t-0.1)/0.5)\\,3)':y=0,trim=duration={L},fade=t=in:d=0.3[v]",
             "-map", "[v]"] + ENC + [out])
    elif k == "pdf":
        overlay(kick, head, f"{W}/o_{k}.png"); pdf_scroll(L, out, f"{W}/o_{k}.png")
    elif k == "end":
        endcard(L, out)
    else:
        overlay(kick, head, f"{W}/o_{k}.png", key=k)
        STK = {"f1": ("binoc2.mp4", 0.3), "p1": ("plant.mp4", 10)}  # Pexels clips (free licence)
        if k in STK: f, st, win = f"{STOCK}/{STK[k][0]}", STK[k][1], L
        else: f, st, win = srcinfo(k)
        speed = max(1.0, win / L)
        clip(f, st, L, out, speed=speed, ov=f"{W}/o_{k}.png")
        print(k, "speed", round(speed, 2))
    vids.append(out); lens.append(L)

# ---- join with transitions ----
TRANS = ["fade", "slideleft", "smoothleft", "slideup", "circleopen", "smoothleft", "slideleft", "wipeleft", "smoothup", "fadeblack"]
inputs = sum([["-i", v] for v in vids], [])
fc, prev, off, starts = [], "[0:v]", 0.0, [0.0]
for i in range(1, len(vids)):
    off += lens[i - 1] - XF
    starts.append(off)
    lab = f"[x{i}]"
    fc.append(f"{prev}[{i}:v]xfade=transition={TRANS[(i - 1) % len(TRANS)]}:duration={XF}:offset={off:.3f}{lab}")
    prev = lab
total = starts[-1] + lens[-1]
run(["ffmpeg", "-y"] + inputs + ["-filter_complex", ";".join(fc), "-map", prev] + ENC + [f"{W}/cut.mp4"])

# ---- music: energetic 124 bpm loop with whooshes at each cut ----
sr = 48000; n = int(sr * (total + 0.5)); t = np.arange(n) / sr; beat = 60 / 124; bar = beat * 4
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
chords = [[57, 64, 69, 72], [53, 60, 65, 69], [55, 62, 67, 71], [52, 59, 64, 67]]
mus = np.zeros(n); rng = np.random.default_rng(3)
def add(a, sig):
    if a >= n: return
    e = min(n, a + len(sig)); mus[a:e] += sig[:e - a]
for i in range(int(total / bar) + 2):
    ch = chords[i % 4]; s0 = int(i * bar * sr)
    if s0 >= n: break
    Lb = int(bar * sr); tt = np.arange(Lb) / sr
    env = np.minimum(1, tt / 0.05) * np.exp(-tt * 0.7)
    pad = sum(np.sin(2 * np.pi * hz(m) * tt) + 0.3 * np.sin(2 * np.pi * hz(m) * 2.003 * tt) for m in ch)
    add(s0, 0.035 * env * pad)
    bass = hz(ch[0] - 12)
    for j in range(8):  # driving 8th-note bass
        a = s0 + int(j * beat / 2 * sr); L = int(0.2 * sr); t2 = np.arange(L) / sr
        add(a, 0.16 * np.exp(-t2 * 9) * np.tanh(3 * np.sin(2 * np.pi * bass * t2)))
    for j in range(16):  # arp
        a = s0 + int(j * beat / 4 * sr); L = int(0.12 * sr); t2 = np.arange(L) / sr
        note = ch[[0, 1, 2, 3, 2, 1, 3, 2][j % 8]] + 12
        add(a, 0.045 * np.exp(-t2 * 22) * np.sign(np.sin(2 * np.pi * hz(note) * t2)))
    for j in range(4):  # kick + snare + hats
        a = s0 + int(j * beat * sr); L = int(0.3 * sr); t2 = np.arange(L) / sr
        add(a, 0.5 * np.exp(-t2 * 16) * np.sin(2 * np.pi * (48 + 110 * np.exp(-t2 * 35)) * t2))
        if j % 2 == 1:
            Ls = int(0.18 * sr); add(a, 0.18 * np.exp(-np.arange(Ls) / sr * 22) * rng.standard_normal(Ls))
        for h in (0, 0.5):
            ah = a + int(h * beat * sr); Lh = int(0.04 * sr)
            add(ah, 0.05 * np.exp(-np.arange(Lh) / sr * 90) * rng.standard_normal(Lh))
# whoosh on each transition
for s in starts[1:]:
    L = int(0.6 * sr); t2 = np.arange(L) / sr; a = int((s - 0.35) * sr)
    nz = rng.standard_normal(L); nz = np.convolve(nz, np.ones(6) / 6, "same")
    add(max(0, a), 0.22 * np.sin(np.pi * t2 / 0.6) ** 2 * nz)
fade = np.ones(n); fl = int(2.5 * sr); fade[-fl:] = np.linspace(1, 0, fl); fade[:int(0.3 * sr)] = np.linspace(0, 1, int(0.3 * sr))
mus = mus * fade; mus = mus / (np.abs(mus).max() + 1e-9) * 0.9
with wave.open(f"{W}/music.wav", "w") as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes((mus * 32000).astype(np.int16).tobytes())

# ---- voice track placed on the timeline ----
vin, vfc, vl = [], [], []
for i, (k, *_ ) in enumerate(SEG):
    vin += ["-i", f"{W}/v_{k}.mp3"]
    d = int((starts[i] + (0.15 if i == 0 else 0.25)) * 1000)
    vfc.append(f"[{i}:a]aformat=channel_layouts=stereo:sample_rates=48000,adelay={d}|{d}[a{i}]"); vl.append(f"[a{i}]")
vfc.append("".join(vl) + f"amix=inputs={len(vl)}:normalize=0,apad,atrim=duration={total:.2f}[v]")
run(["ffmpeg", "-y"] + vin + ["-filter_complex", ";".join(vfc), "-map", "[v]", f"{W}/voice.wav"])

SLOW = 0.95  # whole trailer at 0.95x speed, voice kept in sync (student feedback 2026-12-07: cuts felt too fast)
run(["ffmpeg", "-y", "-i", f"{W}/cut.mp4", "-i", f"{W}/voice.wav", "-i", f"{W}/music.wav", "-filter_complex",
     f"[0:v]setpts=PTS/{SLOW}[vs];[1:a]atempo={SLOW}[vo];[2:a]atempo={SLOW}[mu];"
     "[mu]aformat=channel_layouts=stereo,volume=0.42[m];[vo]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=450[dm];"
     "[v1][dm]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.2[a]",
     "-map", "[vs]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT])
print("done", OUT, round(dur(OUT), 1))


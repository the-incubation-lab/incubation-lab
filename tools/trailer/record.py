"""Record one short webm per trailer segment. usage: python record.py <workdir> <lang>"""
import sys, os, shutil
from playwright.sync_api import sync_playwright
W, LANG = sys.argv[1], sys.argv[2]
os.makedirs(W, exist_ok=True)
B = "http://localhost:8613/"
C = B + "courses/our-living-planet/"
LAB = C + "laboratory/"
SCROLL = """async ([dy, ms]) => { const y0 = scrollY, t0 = performance.now();
  await new Promise(r => { const f = () => { const k = Math.min(1, (performance.now()-t0)/ms), e = k*k*(3-2*k);
    scrollTo(0, y0 + dy*e); k < 1 ? requestAnimationFrame(f) : r(); }; f(); }); }"""
CINEMA = """() => { const s = document.querySelector('[data-stage-panel=investigate], #stage-investigate') || document;
  const c = [...document.querySelectorAll('canvas')].sort((a,b)=>b.width*b.height-a.width*a.height)[0];
  const p = c.parentElement; document.body.appendChild(p); document.querySelectorAll('header,.site-head,[class*=weather],[class*=goals],[class*=a11y],[aria-label*=accessibility]').forEach(e=>{if(!p.contains(e))e.style.display='none'}); p.style.cssText += ';position:fixed;inset:0;width:100vw;height:100vh;z-index:99999;margin:0;border-radius:0;max-width:none';
  c.style.width = '100vw'; c.style.height = '100vh'; dispatchEvent(new Event('resize')); }"""
GOTO_INV = "() => { const b = document.querySelector('.rail__step[data-stage=investigate]'); b && b.click(); }"

def lab(pg, url):
    pg.goto(url, wait_until="domcontentloaded"); pg.wait_for_timeout(1500)
    pg.evaluate(GOTO_INV); pg.wait_for_timeout(3500)
    pg.evaluate(CINEMA); pg.wait_for_timeout(1500)
    pg.mouse.move(500, 380)
    pg.mouse.down()
    for i in range(80): pg.mouse.move(500 + i * 6, 380 - i * 0.8); pg.wait_for_timeout(40)
    pg.mouse.up(); pg.wait_for_timeout(1500)

def page(pg, url, dy, ms=5000, pre=0):
    pg.goto(url, wait_until="domcontentloaded"); pg.wait_for_timeout(2200)
    if pre: pg.evaluate("y => scrollTo(0, y)", pre); pg.wait_for_timeout(600)
    pg.evaluate(SCROLL, [dy, ms]); pg.wait_for_timeout(800)

FIND = """t => { const e = [...document.querySelectorAll('h1,h2,h3,b,strong')].find(x => x.textContent.trim().startsWith(t));
  return e ? Math.max(0, e.getBoundingClientRect().top + scrollY - 110) : 0; }"""
def page_at(pg, url, text, dy, ms):
    pg.goto(url, wait_until="domcontentloaded"); pg.wait_for_timeout(2200)
    pg.evaluate("() => document.querySelectorAll('.pm-rv').forEach(e => e.classList.add('pm-in'))")
    y = pg.evaluate(FIND, text) if text else 0
    pg.evaluate("y => scrollTo(0, y)", y); pg.wait_for_timeout(900)
    pg.evaluate(SCROLL, [dy, ms]); pg.wait_for_timeout(800)

SEGS = {
 "concept2": lambda pg: page_at(pg, C + "concept/", None, 1100, 6500),
 "project2": lambda pg: page_at(pg, C + "project/", "Learning through the scientific method", 1100, 6500),
 "home": lambda pg: page(pg, B, 500, 4000),
 "concept": lambda pg: page(pg, C + "concept/", 1400, 5500),
 "terms": lambda pg: page(pg, LAB, 1000, 5000),
 "l1": lambda pg: lab(pg, LAB + "term-1/l1-snowline-secrets/activity.html"),
 "o1": lambda pg: lab(pg, LAB + "term-3/o1-rockpool-survival/activity.html"),
 "f1": lambda pg: lab(pg, LAB + "term-2/f1-catchment-in-a-cloudburst/activity.html"),
 "p1": lambda pg: lab(pg, LAB + "term-4/p1-the-reuse-reveal/activity.html"),
 "project": lambda pg: page(pg, C + "project/", 1800, 6000),
}
only = sys.argv[3:] or list(SEGS)
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge", headless=True, args=["--use-angle=d3d11", "--enable-gpu", "--ignore-gpu-blocklist"])
    for k in only:
        ctx = b.new_context(viewport={"width": 1280, "height": 720}, record_video_dir=f"{W}/_v", record_video_size={"width": 1280, "height": 720})
        ctx.add_init_script(f"localStorage.setItem('il-lang','{LANG}');localStorage.setItem('dl-lang','{LANG}');")
        pg = ctx.new_page()
        try: SEGS[k](pg)
        except Exception as e: print(k, "ERR", e)
        v = pg.video; ctx.close()
        shutil.move(v.path(), f"{W}/r_{k}.webm"); print("rec", k, flush=True)
    b.close()

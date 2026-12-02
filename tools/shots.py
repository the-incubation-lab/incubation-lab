import sys
from playwright.sync_api import sync_playwright
LABS={"l1-snowline-secrets":"term-1","f1-catchment-in-a-cloudburst":"term-2","o1-rockpool-survival":"term-3","p1-the-reuse-reveal":"term-4"}
slug=sys.argv[1];t=LABS[slug]
base="http://localhost:8612/courses/our-living-planet/laboratory/"
with sync_playwright() as p:
    b=p.chromium.launch(channel="msedge",headless=True,args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=b.new_page(viewport={"width":1280,"height":760})
    pg.goto(base+t+"/"+slug+"/activity.html",wait_until="domcontentloaded",timeout=20000)
    pg.wait_for_timeout(2000)
    pg.locator(".rail__step[data-stage=investigate]").click()
    pg.wait_for_timeout(6000)
    c=pg.locator("#stage-investigate canvas").first
    c.scroll_into_view_if_needed(); pg.wait_for_timeout(2500)
    print(slug, c.bounding_box(), flush=True)
    c.screenshot(path="C:/Users/dugue/AppData/Local/Temp/scene_%s.png"%slug)
    b.close()

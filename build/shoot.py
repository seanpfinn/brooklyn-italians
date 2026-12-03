import sys, json, subprocess, time
from playwright.sync_api import sync_playwright
import harness
OUT=harness.S+'/shots/'; import os; os.makedirs(OUT,exist_ok=True)
srv=subprocess.Popen(['python3','-m','http.server','8765','-d','/home/claude/brooklyn-italians'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8)
CSS=harness.css()
init="document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent=%s;document.head.appendChild(s)})"%json.dumps(CSS)
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [(1440,900),(390,844),(360,780)]:
        ctx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
        pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        harness.setup(pg); pg.add_init_script(init)
        pg.goto('http://localhost:8765/index.html'); pg.wait_for_timeout(5200)
        pg.screenshot(path=f'{OUT}hero-{w}.png')
        info=pg.evaluate("""()=>({sw:document.documentElement.scrollWidth,fonts:[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family+' '+f.style).slice(0,10),
          over:[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&r.width>0&&!e.closest('.rail,.chips,.perks,.prog,.news-grid,.names,.mnav')}).slice(0,8).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right))})""")
        print(w,errs,json.dumps(info))
        pg.add_style_tag(content='html{scroll-behavior:auto}')
        pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
        H=pg.evaluate('document.documentElement.scrollHeight')
        for y in range(0,H,600): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(60)
        pg.wait_for_timeout(1800)
        pg.screenshot(path=f'{OUT}full-{w}.png',full_page=True)
        print('height',H)
        ctx.close()
    b.close()
finally: srv.kill()

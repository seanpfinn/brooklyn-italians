import json, subprocess, time
from playwright.sync_api import sync_playwright
import harness
AXE=harness.S+'/node_modules/axe-core/axe.min.js'
srv=subprocess.Popen(['python3','-m','http.server','8765','-d','/home/claude/brooklyn-italians'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8)
init="document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent=%s;document.head.appendChild(s)})"%json.dumps(harness.css())
def open_(b,w,h,rm='no-preference'):
    ctx=b.new_context(viewport={'width':w,'height':h},reduced_motion=rm); pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    harness.setup(pg); pg.add_init_script(init); pg.goto('http://localhost:8765/index.html'); pg.wait_for_timeout(4800)
    pg.add_style_tag(content='html{scroll-behavior:auto!important}'); return ctx,pg,errs
try:
 with sync_playwright() as p:
  b=p.chromium.launch()
  for w,h in [(1440,900),(390,844)]:
    ctx,pg,errs=open_(b,w,h)
    pg.add_script_tag(path=AXE)
    r=pg.evaluate("""async()=>{const r=await axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa','best-practice']});return r.violations.map(v=>({id:v.id,n:v.nodes.length,t:v.nodes.slice(0,3).map(x=>x.target.join(' ')+' '+JSON.stringify((x.any[0]||{}).data||'').slice(0,90))}))}""")
    print(w,'axe',json.dumps(r,indent=1),'errs',errs)
    small=pg.evaluate("""()=>[...document.querySelectorAll('a,button,input,select,textarea')].filter(e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.width>0&&s.visibility!='hidden'&&(r.width<24||r.height<24)&&!e.closest('p,.sr,.opts')}).map(e=>e.tagName+'.'+e.className+' '+e.textContent.trim().slice(0,20)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height))""")
    print('small',small)
    if w==390:
      for sel in ['#top','#club','#pathway','#college','#story','#news','#contact','footer']:
        pg.evaluate(f"document.querySelector('{sel}').scrollIntoView()"); pg.wait_for_timeout(250)
        print(sel, pg.evaluate("()=>{const t=document.getElementById('tabbar'),r=t.getBoundingClientRect();return [getComputedStyle(t).transform,Math.round(r.bottom),innerHeight,[...t.querySelectorAll('.tb.on')].map(x=>x.textContent.trim())]}"))
      # layout stability across pathway tabs
      pg.evaluate("document.querySelector('#pathway').scrollIntoView()")
      tops=[]
      for i in range(5):
        pg.click(f'#st-{i}'); pg.wait_for_timeout(250); tops.append(pg.evaluate("Math.round(document.querySelector('#college').getBoundingClientRect().top+scrollY)"))
      print('college top per stage',tops)
      tops=[]
      for i in range(5):
        pg.click(f'#tr-{i}'); pg.wait_for_timeout(200); tops.append(pg.evaluate("Math.round(document.querySelector('#news').getBoundingClientRect().top+scrollY)"))
      print('news top per trophy',tops)
    else:
      print('tabbar display',pg.evaluate("getComputedStyle(document.getElementById('tabbar')).display"))
      pg.evaluate("scrollTo(0,0)"); pg.keyboard.press('Tab'); print('first tab:',pg.evaluate("document.activeElement.className"))
      pg.focus('#st-0'); pg.keyboard.press('ArrowDown'); pg.keyboard.press('End'); print('tabs:',pg.evaluate("[document.activeElement.id,document.getElementById('pp-4').hidden,document.getElementById('pp-0').hidden]"))
      pg.click('#signctl'); print('pause:',pg.evaluate("document.getElementById('signctl').getAttribute('aria-pressed')"))
      tops=[]
      for i in range(5):
        pg.click(f'#tr-{i}'); pg.wait_for_timeout(200); tops.append(pg.evaluate("Math.round(document.querySelector('#news').getBoundingClientRect().top+scrollY)"))
      print('news top per trophy',tops)
    ctx.close()
  ctx,pg,errs=open_(b,390,844,'reduce')
  print('RM',pg.evaluate("()=>[getComputedStyle(document.getElementById('tabbar')).transform,getComputedStyle(document.querySelector('.sign-in')).opacity,document.getElementById('city').className,document.getElementById('signctl').getAttribute('aria-pressed')]"),errs)
  ctx.close()
  # menu
  ctx,pg,errs=open_(b,390,844); pg.click('#burger'); a=pg.evaluate("document.activeElement.textContent"); pg.keyboard.press('Escape'); print('menu',a,pg.evaluate("document.activeElement.id"))
  b.close()
finally: srv.kill()

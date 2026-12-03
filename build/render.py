import sys, json, subprocess, time, os
from playwright.sync_api import sync_playwright
import harness
FULL='--full' in sys.argv
srv=subprocess.Popen(['python3','-m','http.server','8766','-d','/home/claude/brooklyn-italians'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.8)
O='/home/claude/brooklyn-italians/og/'
try:
 with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':630}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
  harness.setup(pg); pg.goto('http://localhost:8766/og/og-video.html'); harness.fonts(pg); pg.wait_for_timeout(800)
  st=pg.locator('#stage')
  if not FULL:
    for t in [1.0,1.55,2.7,4.2,5.0,7.99]:
      pg.evaluate(f'render({t})'); st.screenshot(path=f'{harness.S}/shots/og-{t}.png')
    print(errs)
  else:
    N=480
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','60','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',O+'og-video.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(N):
      pg.evaluate(f'render({i/60})'); ff.stdin.write(st.screenshot(type='jpeg',quality=92))
    ff.stdin.close(); rc=ff.wait()
    if rc==0: os.replace(O+'og-video.tmp.mp4',O+'og-video.mp4')
    pg.evaluate('render(7.99)'); st.screenshot(path=O+'og-image.jpg',type='jpeg',quality=90)
    print('rc',rc,errs)
  b.close()
finally: srv.kill()

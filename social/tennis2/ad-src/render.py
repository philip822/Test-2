import os, subprocess
from playwright.sync_api import sync_playwright
meta=open('cap/meta.json').read()
open('ad_run.html','w').write(open('ad.html').read().replace('__META__',meta))
FPS=30; B=[0,3,9,13,17.1,21.5,26]
os.makedirs('scenes',exist_ok=True)
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
  pg.goto('file://'+os.path.abspath('ad_run.html')); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(800)
  for si in range(len(B)-1):
    f0,f1=round(B[si]*FPS),round(B[si+1]*FPS)
    tmp=f'scenes/s{si}.tmp.mp4'
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
    for f in range(f0,f1):
      pg.evaluate(f'render({f/FPS})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
    ff.stdin.close()
    if ff.wait()==0: os.replace(tmp,f'scenes/s{si}.mp4')
    print('scene',si,f1-f0,flush=True)
  b.close()
open('scenes/list.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(len(B)-1)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','scenes/list.txt','-c','copy','scenes/video.mp4'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','scenes/video.mp4','-i','music.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','tsc-reel-apple.mp4'],check=True)
print('done')

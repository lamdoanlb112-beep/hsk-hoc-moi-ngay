import sys,base64,subprocess,os
from playwright.sync_api import sync_playwright
html,mode=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    GL=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-webgl'];b=p.chromium.launch(**({'executable_path':os.environ['CHROME_PATH'],'args':['--no-sandbox']+GL} if os.environ.get('CHROME_PATH') else {'args':GL}));pg=b.new_page(viewport={'width':1280,'height':720})
    errs=[];pg.on('console',lambda m:errs.append(m.text));pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+os.path.abspath(html));pg.evaluate('window.ready')
    if mode=='stills':
        for t in sys.argv[3].split(','):
            d=pg.evaluate(f"draw({t});c.toDataURL('image/jpeg',0.9)")
            os.makedirs('stills',exist_ok=True);open(f'stills/s_{t}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    else:
        out=sys.argv[3];fps=30;N=int(pg.evaluate('typeof TOTAL!=="undefined"?TOTAL:44')*fps)
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(N):
            d=pg.evaluate(f"draw({i/fps});c.toDataURL('image/jpeg',0.92)")
            ff.stdin.write(base64.b64decode(d.split(',')[1]))
            if i%300==0: print('frame',i,'/',N,flush=True)
        ff.stdin.close();ff.wait();print('rc',ff.returncode)
    print('errors:',errs[:5]);b.close()

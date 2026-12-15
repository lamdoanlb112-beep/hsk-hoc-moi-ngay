# Quay phim 3D: chạy trang HTML trong Chrome (SwiftShader), chụp từng khung, ghép mp4
import sys, base64, subprocess, os, time
from playwright.sync_api import sync_playwright
html, mode = sys.argv[1], sys.argv[2]
ARGS = ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--enable-webgl']
with sync_playwright() as p:
    kw = {'args': ARGS}
    if os.environ.get('CHROME_PATH'): kw['executable_path'] = os.environ['CHROME_PATH']
    b = p.chromium.launch(**kw); pg = b.new_page(viewport={'width': 1280, 'height': 720})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
    pg.goto('file://' + os.path.abspath(html)); pg.evaluate('window.ready')
    if errs: print('LỖI TRANG:', errs[:5], flush=True)
    if mode == 'stills':
        os.makedirs('stills', exist_ok=True)
        for t in sys.argv[3].split(','):
            d = pg.evaluate(f"draw({t});c.toDataURL('image/jpeg',0.9)")
            open(f'stills/s_{float(t):07.1f}.jpg', 'wb').write(base64.b64decode(d.split(',')[1]))
    else:
        out = sys.argv[3]; fps = 30; N = int(pg.evaluate('TOTAL') * fps)
        crf = os.environ.get('CRF', '23')
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', crf, '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        t0 = time.time()
        for i in range(N):
            d = pg.evaluate(f"draw({i/fps});c.toDataURL('image/jpeg',0.9)")
            ff.stdin.write(base64.b64decode(d.split(',')[1]))
            if i % 900 == 0: print(f'khung {i}/{N}  ({time.time()-t0:.0f}s)', flush=True)
        ff.stdin.close(); ff.wait(); print('rc', ff.returncode)
    print('errors:', errs[:5]); b.close()

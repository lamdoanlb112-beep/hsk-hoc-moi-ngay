# Dựng tập phim 3D từ kịch bản (episodes/<tap>.json, "type": "3d")
# 1) đọc lời thoại bằng edge-tts, đo độ dài từng câu
# 2) canh giờ: mỗi "beat" kéo dài đủ cho lời thoại + hành động
# 3) dựng hình bằng engine3d.js (Three.js) qua render.py
# 4) tạo nhạc nền + hiệu ứng theo sự kiện, trộn giọng, ghép video
import json, os, sys, re, subprocess, wave, hashlib
import numpy as np
import build as B   # dùng lại tts(), read_audio(), trim_silence(), sh()

SR = B.SR
GAP = 0.35

def tts_len(text, who, cache):
    os.makedirs(cache, exist_ok=True)
    f = os.path.join(cache, hashlib.md5((who + '|' + text).encode()).hexdigest() + '.mp3')
    if not os.path.exists(f) or os.path.getsize(f) < 500:
        eng = B.tts(text, who, f)
        print(f'[{eng}] {who}: {text}', flush=True)
    sig = B.trim_silence(B.read_audio(f))
    return f, sig

def resolve_at(at, b0, lt):
    if isinstance(at, (int, float)): return b0 + at
    m = re.match(r'^([LE])(\d+)([+-][\d.]+)?$', str(at))
    if not m: return b0
    i = int(m.group(2)); base = lt[i][0] if m.group(1) == 'L' else lt[i][1]
    return base + float(m.group(3) or 0)

def compile_ep(ep, work):
    cache = os.path.join(work, 'tts')
    t = 0.0; lines = []; ev = []; voices = []
    for bi, bt in enumerate(ep['beats']):
        b0 = t; cur = b0 + bt.get('delay', 0.3); lt = []
        for li, (who, text) in enumerate(bt.get('say', [])):
            f, sig = tts_len(text, who, cache)
            L = len(sig) / SR
            lt.append((cur, cur + L)); lines.append({'who': who, 'start': round(cur, 3), 'end': round(cur + L, 3), 'text': text})
            voices.append((cur, sig)); cur += L + bt.get('gap', GAP)
        end_lines = (lt[-1][1] if lt else b0) + bt.get('pause', 0) + bt.get('tail', 0.5)
        acts_end = b0
        for a in bt.get('do', []):
            at = resolve_at(a[0], b0, lt); k = a[1]; args = a[2:]
            e = None
            if k == 'place': e = {'k': 'pos', 'a': 'place', 'who': args[0], 'x': args[1], 'z': args[2]}
            elif k == 'pos': e = {'k': 'pos', 'a': 'move', 'who': args[0], 'x': args[1], 'z': args[2], 'd': args[3] if len(args) > 3 else 1.5}
            elif k == 'face': e = {'k': 'face', 'who': args[0], 'f': args[1]}
            elif k == 'anim': e = {'k': 'anim', 'who': args[0], 'a': args[1], 'd': args[2] if len(args) > 2 else 2}
            elif k == 'cam': e = {'k': 'cam', 'shot': args[0], 'on': args[1] if len(args) > 1 else 'both', 'd': args[2] if len(args) > 2 else 1.2, 'side': args[3] if len(args) > 3 else 0}
            elif k == 'camprop': e = {'k': 'cam', 'shot': 'prop', 'id': args[0], 'd': args[1] if len(args) > 1 else 1.0}
            elif k == 'prop': e = dict({'k': 'prop', 'id': args[0], 'a': args[1]}, **(args[2] if len(args) > 2 else {}))
            elif k == 'card': e = dict({'k': 'card', 'style': args[0], 'text': args[1], 'd': args[2]}, **(args[3] if len(args) > 3 else {}))
            elif k == 'num': e = dict({'k': 'num', 'text': args[0], 'd': args[1] if len(args) > 1 else 1.2}, **(args[2] if len(args) > 2 else {}))
            elif k == 'counter': e = {'k': 'counter', 'label': args[0], 'n': args[1], 'icon': args[2] if len(args) > 2 else 'bong'}
            elif k == 'fx': e = {'k': 'fx', 'a': args[0], 'd': args[1]}
            elif k == 'candles': e = {'k': 'candles', 'on': args[0]}
            elif k == 'fade': e = {'k': 'fade', 'dir': args[0], 'd': args[1]}
            elif k == 'music': e = {'k': 'music', 'style': args[0]}
            elif k == 'sfx': e = {'k': 'sfx', 'name': args[0]}
            if e is None: print('BỎ QUA hành động lạ:', a); continue
            e['t'] = round(at, 3); ev.append(e)
            acts_end = max(acts_end, at + float(e.get('d', 0) or 0))
        t = max(b0 + bt.get('min', 0), end_lines, acts_end if bt.get('wait_acts', True) else 0)
    total = round(t + 0.5, 2)
    return {'title': ep['title'], 'total': total, 'lines': lines, 'ev': ev}, voices

# ---------- âm thanh ----------
def tt(d): return np.arange(int(d * SR)) / SR
def note(n): return 440 * 2 ** ((n - 69) / 12)
def pluck(f, d=.45, a=.2):
    x = tt(d); return a * np.exp(-x * 6) * (np.sin(2*np.pi*f*x) + .45*np.sin(4*np.pi*f*x) + .2*np.sin(6*np.pi*f*x))
def bell(f, d=.8, a=.15):
    x = tt(d); return a * np.exp(-x * 4) * (np.sin(2*np.pi*f*x) + .3*np.sin(2*np.pi*f*2.76*x))
def sweep(f0, f1, d, a=.2, decay=4):
    x = tt(d); f = f0 + (f1 - f0) * x / d
    return a * np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-x * decay)
_rng = np.random.default_rng(11)
def noise(d, a=.1, decay=30):
    x = tt(d); return a * _rng.normal(0, 1, len(x)) * np.exp(-x * decay)
STYLES = {  # bpm, giai điệu, âm lượng
    'happy': (118, [72,76,79,76, 77,76,74,72, 74,77,81,79, 77,76,74,-1, 76,79,84,79, 81,79,77,76, 74,76,77,74, 72,-1,72,-1], .8, [48,53,55,48]),
    'calm':  (92,  [72,-1,76,-1, 79,-1,76,-1, 74,-1,77,-1, 76,-1,72,-1], .55, [48,45,41,43]),
    'dance': (128, [72,72,76,79, 81,79,76,72, 74,74,77,81, 79,77,74,71, 72,76,79,84, 83,79,76,79, 81,79,77,74, 72,-1,72,-1], 1.15, [48,53,55,48]),
    'tense': (100, [64,-1,63,-1, 64,-1,66,-1, 67,-1,66,-1, 64,-1,-1,-1], .5, [40,40,39,39]),
    'sneak': (96,  [60,-1,63,-1, 60,-1,58,-1, 60,-1,63,-1, 65,63,60,-1], .55, [36,36,34,34]),
    'none':  (100, [], 0, []),
}
def make_bed(TL):
    T = TL['total']; N = int(T * SR); out = np.zeros(N)
    def add(sig, t, g=1.0):
        i = int(t * SR); j = min(N, i + len(sig))
        if 0 <= i < N: out[i:j] += g * sig[:j - i]
    mus = sorted([e for e in TL['ev'] if e['k'] == 'music'], key=lambda e: e['t'])
    if not mus or mus[0]['t'] > 0: mus.insert(0, {'t': 0, 'style': 'happy'})
    for i, m in enumerate(mus):
        t0 = m['t']; t1 = mus[i + 1]['t'] if i + 1 < len(mus) else T - 1
        bpm, mel, vol, bass = STYLES.get(m['style'], STYLES['happy'])
        if not mel: continue
        beat = 60 / bpm; k = 0; t = t0
        while t < t1 - .02:
            n = mel[k % len(mel)]
            if n > 0: add(pluck(note(n), .4, .075 * vol), t)
            if k % 4 == 0: add(pluck(note(bass[(k // 8) % 4]), .9, .12 * vol), t)
            if k % 2 == 1: add(noise(.04, .02 * vol, 90), t)
            if m['style'] == 'dance' and k % 2 == 0: add(sweep(150, 45, .14, .3 * vol, 22), t)
            k += 1; t += beat / 2
    # hiệu ứng tự động theo sự kiện
    for e in TL['ev']:
        t = e['t']
        if e['k'] == 'pos' and e.get('a') == 'move':
            d = e.get('d', 1.5)
            if e['who'] == 'bunny':
                for x in np.arange(t, t + d, 1 / 2.4): add(sweep(250, 650, .2, .09, 10), x)
            else:
                for x in np.arange(t, t + d, .28): add(sweep(110, 70, .09, .26, 30), x)
        elif e['k'] == 'prop':
            if e['a'] == 'pop': add(noise(.15, .5, 25), t); add(sweep(900, 200, .1, .2, 20), t)
            elif e['a'] == 'fly': add(sweep(300, 1400, 1.2, .1, 2), t)
            elif e['a'] == 'show' and not e.get('quiet'): add(bell(note(84), .5, .08), t)
            elif e['a'] == 'attach': add(sweep(600, 900, .12, .1, 10), t)
        elif e['k'] == 'card':
            if e['style'] == 'title':
                for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .8, .13), t + .2 + i * .12)
            elif e['style'] == 'answer':
                for i, n in enumerate([72, 76, 79]): add(bell(note(n), 1.0, .13), t + i * .1)
                add(bell(note(84), 1.3, .15), t + .3)
            elif e['style'] == 'question': add(sweep(400, 800, .3, .1, 5), t)
            elif e['style'] == 'lesson':
                for i, n in enumerate([72, 79, 84]): add(bell(note(n), 1.2, .13), t + i * .15)
        elif e['k'] == 'num': add(bell(note(79 + (hash(str(e['text'])) % 5)), .6, .12), t)
        elif e['k'] == 'counter' and e.get('n') is not None: add(bell(note(76), .4, .07), t)
        elif e['k'] == 'anim':
            a = e['a']; d = e.get('d', 2)
            if a == 'jump': add(sweep(250, 900, .35, .14, 6), t)
            elif a == 'surprise': add(sweep(400, 1000, .3, .14, 6), t)
            elif a == 'sad':
                for i, n in enumerate([62, 61, 60]): add(sweep(note(n), note(n) * .97, .45, .09, 3), t + i * .45)
            elif a == 'clap':
                for x in np.arange(t, t + d, 1 / 3): add(noise(.05, .25, 60), x)
            elif a == 'float': add(sweep(200, 700, 1.5, .1, 1), t)
            elif a == 'eat':
                for x in np.arange(t + .2, t + d, .6): add(noise(.07, .1, 40), x)
        elif e['k'] == 'fx':
            if e['a'] == 'confetti':
                for i in range(12): add(bell(note(84 + [0, 4, 7, 12][i % 4]), .5, .06), t + i * .12)
            elif e['a'] in ('stars', 'hearts'):
                for i in range(6): add(bell(note(88 + [0, 3, 7][i % 3]), .5, .05), t + i * .15)
        elif e['k'] == 'candles' and not e['on']: add(noise(.6, .25, 4), t)
        elif e['k'] == 'sfx':
            n = e['name']
            if n == 'tick':
                for i in range(6): add(noise(.03, .18, 200), t + i * .5)
            elif n == 'rustle': add(noise(.5, .1, 5), t)
            elif n == 'boing': add(sweep(200, 1000, .35, .2, 5), t)
            elif n == 'tada':
                for i, n2 in enumerate([72, 76, 79, 84]): add(bell(note(n2), 1.2, .14), t + i * .12)
    fe = int((T - 1.2) * SR); out[fe:] *= np.linspace(1, 0, N - fe)
    m = np.max(np.abs(out)); out = out / m * .85 if m > 0 else out
    return np.repeat(out[:, None], 2, 1)

def slug(s):
    import unicodedata
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().replace('đ', 'd').replace('Đ', 'D')
    return re.sub(r'[^A-Za-z0-9]+', '-', s).strip('-')

def build(ep_json):
    ep = json.load(open(ep_json, encoding='utf-8'))
    d = os.path.dirname(ep_json); name = os.path.splitext(os.path.basename(ep_json))[0]
    work = os.path.join('build', name); os.makedirs(work, exist_ok=True); os.makedirs('out', exist_ok=True)
    TL, voices = compile_ep(ep, work)
    print(f"Tổng thời lượng: {TL['total']:.1f} giây ({TL['total']/60:.1f} phút), {len(TL['lines'])} câu thoại", flush=True)
    json.dump(TL, open(os.path.join(work, 'timeline.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    html = os.path.join(d, '_gen_' + name + '.html')
    open(html, 'w', encoding='utf-8').write('<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#000}</style></head><body>\n'
        '<script src="three.min.js"></script>\n<script>window.TL=' + json.dumps(TL, ensure_ascii=False) + ';</script>\n<script src="engine3d.js"></script>\n</body></html>\n')
    silent = os.path.join(work, 'video.mp4')
    if os.environ.get('ONLY_STILLS'):
        B.sh(sys.executable, 'render3d.py', html, 'stills', os.environ['ONLY_STILLS']); return
    B.sh(sys.executable, 'render3d.py', html, 'video', silent, env={**os.environ, 'CRF': os.environ.get('CRF', '23')})
    N = int(TL['total'] * SR)
    bed = make_bed(TL)[:N]; bed = np.pad(bed, ((0, max(0, N - len(bed))), (0, 0)))
    vox = np.zeros(N); envl = np.ones(N)
    for t0, sig in voices:
        sig = sig / max(1e-6, np.max(np.abs(sig))) * .9
        a = int(t0 * SR); b = min(N, a + len(sig)); vox[a:b] += sig[:b - a]
        envl[max(0, a - int(.15 * SR)):min(N, b + int(.15 * SR))] = .3
    k = int(.12 * SR); envl = np.convolve(envl, np.ones(k) / k, 'same')
    mix = bed * envl[:, None] + vox[:, None] * .95
    mix = mix / max(1e-6, np.max(np.abs(mix))) * .9
    wav = os.path.join(work, 'mix.wav')
    w = wave.open(wav, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
    out = os.path.join('out', slug(ep['title']) + '.mp4')
    B.sh('ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out)
    print('XONG:', out, os.path.getsize(out) // 1048576, 'MB', flush=True)

if __name__ == '__main__':
    for e in sys.argv[1:]: build(e)

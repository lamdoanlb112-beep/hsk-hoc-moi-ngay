# GIỌNG NHẸ NHÀNG (yêu cầu 23/12/2026): mọi video tiếng Trung và tiếng Anh đọc chậm, êm; podcast theo kiểu "nghe để chữa lành".
# Đổi giọng thì chỉ sửa bảng V dưới đây. Mỗi giọng: (tên giọng edge-tts, tốc độ, cao độ).
import os, subprocess, asyncio, time
import numpy as np
SR = 44100
V = {
    'zh':  ('zh-CN-XiaoyiNeural', '-24%', '-30Hz'), 'zhs': ('zh-CN-XiaoyiNeural', '-18%', '-30Hz'),
    'zhB': ('zh-CN-YunxiNeural', '-16%', '-6Hz'),
    'en':  ('en-US-AvaNeural', '-24%', '-4Hz'), 'ens': ('en-US-AvaNeural', '-18%', '-4Hz'),
    'vi':  ('vi-VN-HoaiMyNeural', '-7%', '-8Hz'), 'viB': ('vi-VN-NamMinhNeural', '-7%', '-4Hz'),  # chỉ dùng khi giọng Hà Nội lỗi
    # podcast chữa lành: chậm hơn nữa, trầm và ấm
    'podA': ('zh-CN-XiaoxiaoNeural', '-27%', '-16Hz'), 'podB': ('zh-CN-YunxiNeural', '-25%', '-12Hz'),
    'podEA': ('en-US-AvaNeural', '-24%', '-8Hz'), 'podEB': ('en-US-AndrewNeural', '-22%', '-6Hz'),
    'podVA': ('vi-VN-HoaiMyNeural', '-12%', '-10Hz'), 'podVB': ('vi-VN-NamMinhNeural', '-12%', '-6Hz'),
}
# làm ấm: bớt chói, bớt gắt, đều tiếng
WARM = 'highpass=f=70,equalizer=f=220:t=q:w=1:g=2.2,equalizer=f=3800:t=q:w=1.1:g=-2.5,treble=g=-3:f=7500,acompressor=threshold=0.12:ratio=2.2:attack=12:release=180:makeup=1.3'

# êm hơn nữa, dành cho podcast (yêu cầu 31/12/2026): bớt gió, bớt chói, nói nhỏ nhẹ
EM = 'highpass=f=65,equalizer=f=200:t=q:w=1:g=2.6,equalizer=f=3400:t=q:w=1.2:g=-4,equalizer=f=6500:t=q:w=1:g=-4,treble=g=-5:f=8000,lowpass=f=11000,acompressor=threshold=0.09:ratio=2.6:attack=18:release=240:makeup=1.3'

# GIỌNG TIẾNG VIỆT CHUẨN HÀ NỘI (người dùng tự chọn 31/12/2026): nữ số 3 Quỳnh Anh, nữ số 4 Ngọc Huyền, nam số 7 Thiền Tâm Đức, CHIA ĐỀU.
# Không dùng Đoan Trang nữa. Bộ VieNeu-TTS, chạy ngay trên máy dựng. Mỗi giọng: (tên giọng VieNeu, tốc độ, nâng tông tính bằng nửa cung).
QA, NH, TD = ('Quỳnh Anh', .88, 0), ('Ngọc Huyền', .87, 0), ('Thiền Tâm Đức', 1.0, 0)
HN = {'bear': ('Thiền Tâm Đức', 1.08, -1), 'bunny': ('Trúc Ly', .97, 2.5),
      'begai': ('Ngọc Huyền', .95, 4), 'betrai': ('Thanh Bình', .97, 5.5)}   # bạn nhỏ trong Thỏ Bông: bé gái, bé trai
def chon(n, phim=False):
    """Chia đều giọng theo số bài: vi = giọng giảng bài, viB = giọng đối đáp. Thỏ Bông: người dẫn chuyện luân phiên hai giọng nữ."""
    HN['vi'] = (QA, NH, TD)[n % 3]
    HN['viB'] = (TD, TD, QA if n % 2 else NH)[n % 3]
    nu = (QA, NH)[n % 2]
    HN['narr'] = (nu[0], nu[1] + .02, 0)
    # podcast: chỉ đúng hai giọng, đối đáp với nhau (yêu cầu 31/12/2026)
    HN['podVA'] = ('Quỳnh Anh', .84, 0); HN['podVB'] = ('Thiền Tâm Đức', .94, 0)
def _so():
    import re, sys
    m = re.findall(r'(?:bai|tap)(\d+)', ' '.join(sys.argv[1:])); return int(m[-1]) if m else 0
chon(_so())
_vn = {}
_SO = dict(zip('một hai ba bốn năm sáu bảy tám chín mười'.split(), '1 2 3 4 5 6 7 8 9 10'.split()))
def _chuan(s):
    import re, unicodedata
    return [_SO.get(w, w) for w in re.sub(r'[^\w ]', ' ', unicodedata.normalize('NFC', s).lower()).split()]

def _nghe(raw, tu=False):
    """Tự nghe lại một file, trả về (chữ nghe được, danh sách từ kèm thời gian)."""
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', raw, '-af', 'adelay=400,apad=pad_dur=0.4', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    S = list(_vn['nghe'].transcribe(a, language='vi', beam_size=3, word_timestamps=tu)[0])
    return ' '.join(x.text for x in S).strip(), [(w.word, w.start - .4, w.end - .4) for x in S for w in (x.words or [])] if tu else []

def _diem(t, heard):
    import difflib
    return difflib.SequenceMatcher(None, ' '.join(_chuan(t)), ' '.join(_chuan(heard))).ratio()

def _tu_ngan(t, voice, out, best):
    """Từ quá ngắn đọc một mình hay bị méo: cho đọc trong câu "Nghĩa là, …" rồi cắt lấy phần từ đó."""
    for k in range(5, 14):
        raw, cut = f'{out}.hn{k}.goc.wav', f'{out}.hn{k}.wav'
        try:
            _vn['tts'].save(_vn['tts'].infer(f'Nghĩa là, {t[0].lower() + t[1:]}.', voice=voice, temperature=.7), raw)
            _, W = _nghe(raw, True)
            if len(W) < 3 or _chuan(W[1][0]) not in (['là'], ['la'], ['lạ']): continue
            a, b = W[1][1] + .08, W[2][2]   # chỗ lặng nhất giữa chữ "là" và từ cần lấy
            x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', raw, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
            b = min(b, W[2][1] + .15); n = 320
            E = [(float(np.sqrt((x[i:i + n] ** 2).mean() + 1e-12)), i / 16000) for i in range(int(max(0, a) * 16000), max(int(a * 16000) + 1, int(b * 16000)), 160)]
            c = min(E)[1] + .01
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{c:.3f}', '-i', raw, '-af', 'afade=t=in:d=0.015', cut], check=True)
            heard, _ = _nghe(cut); sc = _diem(t, heard)
            if sc > best[0]: best = (sc, cut, heard + ' (cắt từ câu)')
            if sc >= .99: break
        except Exception as e: print('từ ngắn lỗi:', str(e)[:100], flush=True)
        finally:
            if os.path.exists(raw): os.remove(raw)
    return best

def hanoi(text, kind, out):
    """Đọc bằng giọng Hà Nội. Đọc xong tự nghe lại; câu nào nghe chưa rõ thì đọc lại và lấy lần rõ nhất."""
    import re
    voice, tempo, semi = HN[kind]
    t = re.sub(r'[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]', '', text).replace('…', ',').replace('...', ',').replace(' / ', ', ').replace(' = ', ', ').replace(' + ', ', ').strip(' ,')
    if not t: t = text
    if 'tts' not in _vn:
        from vieneu import Vieneu
        _vn['tts'] = Vieneu()
        try:
            from faster_whisper import WhisperModel
            _vn['nghe'] = WhisperModel('small', compute_type='int8')
        except Exception as e: print('Không tự nghe lại được:', str(e)[:100], flush=True); _vn['nghe'] = None
    say = t if t[-1] in '.!?' else t + '.'
    best = None
    for k in range(5):
        raw = f'{out}.hn{k}.wav'
        _vn['tts'].save(_vn['tts'].infer(say, voice=voice, temperature=.8 if k < 2 else .6), raw)
        heard, score = '', 1.0
        if _vn['nghe'] is not None:
            heard, _ = _nghe(raw); score = _diem(t, heard)
        if best is None or score > best[0]: best = (score, raw, heard)
        if score >= (.9 if len(_chuan(t)) > 3 else .99): break
    if best[0] < .9 and len(_chuan(t)) <= 4 and _vn['nghe'] is not None: best = _tu_ngan(t, voice, out, best)
    print(f'[Hà Nội {voice}] {best[0]:.2f} lần {k + 1} | {t} | nghe: {best[2]}', flush=True)
    p = 2 ** (semi / 12)
    af = (f'aresample=48000,asetrate={int(48000 * p)},aresample=48000,atempo={tempo / p:.4f},' if semi else f'atempo={tempo},') + (EM if kind.startswith('pod') else WARM)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', best[1], '-af', af, '-ar', '44100', '-b:a', '160k', out], check=True)
    for q in range(14):
        if os.path.exists(f'{out}.hn{q}.wav'): os.remove(f'{out}.hn{q}.wav')
    return 'Hà Nội ' + voice

def _tach(text):
    """Tách câu tiếng Việt có xen chữ Hán: [('vi', 'Nói thêm:'), ('zh', '还有'), ('vi', 'còn có')]"""
    import re
    P = [(('zh' if re.search(r'[\u4e00-\u9fff]', p) else 'vi'), p) for p in re.split(r'([\u4e00-\u9fff]+(?:[，、…？！]+[\u4e00-\u9fff]+)*)', text)]
    return [(k, p.strip(' =+,.:;…–-()"')) for k, p in P if re.search(r'\w', p)]

def _cat_cau(V, kind, out):
    """Đọc liền cả câu tiếng Việt (bỏ chữ Hán) cho tự nhiên, rồi cắt đúng chỗ để chèn chữ Hán. Không cắt chắc chắn được thì trả về None."""
    N = [len(_chuan(p)) for p in V]; cau = ', '.join(V) + ('' if V[-1][-1] in '.!?' else '.'); f = f'{out}.cau.mp3'
    for _ in range(4):
        hanoi(cau, kind, f); _, W = _nghe(f, True)
        w = [c for x in W for c in [(x[1], x[2])] * len(_chuan(x[0]))]
        if len(w) != sum(N) or _diem(cau, ' '.join(x[0] for x in W)) < .85: continue
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
        cut, c, tot = [0], 0, max(1e-6, float(np.abs(x).max()))
        for n in N[:-1]:
            c += n; a, b = w[c - 1][1] - .12, w[c][0] + .12
            i0, i1 = max(cut[-1], int(a * SR)), min(len(x), int(b * SR))
            E = [(float(np.sqrt((x[i:i + 660] ** 2).mean())), i + 330) for i in range(i0, max(i0 + 1, i1 - 660), 220)]
            e, at = min(E)
            if e > .05 * tot: cut = None; break
            cut.append(at)
        if not cut: continue
        cut.append(len(x)); R = []
        for i in range(len(V)):
            g = f'{out}.v{i}.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', g], input=x[cut[i]:cut[i + 1]].tobytes(), check=True); R.append(g)
        print('[đọc liền câu]', cau, flush=True); os.remove(f); return R
    if os.path.exists(f): os.remove(f)
    return None

def tron(parts, kind, out):
    """Chữ Hán do giọng Trung đọc, phần tiếng Việt do giọng Hà Nội đọc, ghép lại đều tiếng."""
    X = []; V = [p for k, p in parts if k == 'vi']; R = None
    if len(V) > 1 and not os.environ.get('HSK_FAKE_TTS'):
        try: R = _cat_cau(V, kind, out)
        except Exception as e: print('đọc liền câu lỗi:', str(e)[:150], flush=True)
    for i, (k, p) in enumerate(parts):
        f = f'{out}.p{i}.mp3'
        if k == 'vi' and R: f = R.pop(0)
        else: speak(p, 'zh' if k == 'zh' else kind, f)
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy(); os.remove(f)
        on = np.where(np.abs(x) > .02 * np.abs(x).max())[0]; x = x[max(0, on[0] - 900):on[-1] + 2600]
        n = min(600, len(x) // 4); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
        loud = x[np.abs(x) > .05 * np.abs(x).max()]; X.append(x * .16 / np.sqrt((loud ** 2).mean()))
        X.append(np.zeros(int(.10 * SR), np.float32))
    y = np.concatenate(X); y *= min(1, .93 / np.abs(y).max())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '160k', out], input=y.astype(np.float32).tobytes(), check=True)
    print('[ghép Việt–Trung]', ' | '.join(p for _, p in parts), flush=True)
    return 'ghép'

def speak(text, kind, out):
    if os.environ.get('HSK_FAKE_TTS'):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'sine=f=300:d={max(.5, len(text) * .08):.2f}', out], check=True); return 'fake'
    if kind in ('vi', 'viB'):
        parts = _tach(text)
        if any(k == 'zh' for k, _ in parts) and len(parts) > 1: return tron(parts, kind, out)
    if kind in HN:
        try: return hanoi(text, kind, out)
        except Exception as e: print('GIỌNG HÀ NỘI LỖI, tạm dùng giọng cũ:', str(e)[:200], flush=True)
    voice, rate, pitch = V[kind]; raw = out + '.goc.mp3'; ok = False
    for attempt in range(6):
        try:
            import edge_tts
            asyncio.run(edge_tts.Communicate(text, voice, rate=rate, pitch=pitch).save(raw))
            if os.path.getsize(raw) > 1000: ok = True; break
        except Exception as e:
            print(f'edge-tts lỗi (lần {attempt + 1}):', str(e)[:120], flush=True)
        time.sleep(2 + attempt * 3)
    if not ok:
        print('CHUYỂN SANG gTTS cho:', text, flush=True)
        from gtts import gTTS
        gTTS(text, lang='vi' if voice.startswith('vi') else 'en' if voice.startswith('en') else 'zh-CN').save(raw)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', EM if kind.startswith('pod') else WARM, '-b:a', '128k', out], check=True)
    return 'edge' if ok else 'gtts'

def _note(m): return 440 * 2 ** ((m - 69) / 12)

def healing(dur, seed=7, rain=True):
    """Nhạc nền chữa lành: đệm dày mềm, piano thưa chậm, mưa rất nhẹ. Trả về mono, biên độ đỉnh ~0.5."""
    N = int(dur * SR); rng = np.random.default_rng(seed); out = np.zeros(N + SR * 8)
    bar = 7.2; chords = [(45, 52, 57, 60, 64), (41, 48, 57, 60, 64), (48, 55, 59, 64, 67), (43, 50, 57, 59, 62)]
    k = 0; t0 = 0.0
    while t0 < dur:
        c = chords[k % 4]; L = int((bar + 3) * SR); t = np.arange(L) / SR
        env = np.minimum(1, t / 2.6) * np.minimum(1, (bar + 3 - t) / 3.0)
        pad = np.zeros(L)
        for m in c:
            f = _note(m)
            for det in (-.12, .11): pad += np.sin(2 * np.pi * (f + det) * t + rng.uniform(0, 6.28)) + .16 * np.sin(4 * np.pi * (f + det) * t)
        i = int(t0 * SR); e = min(len(out), i + L); out[i:e] += (pad * env * .020)[:e - i]
        # piano thưa: 3–4 nốt mỗi ô nhịp
        for b, m in zip((0.0, 1.8, 3.6, 5.4), rng.permutation([c[2] + 12, c[3] + 12, c[4] + 12, c[2] + 24])):
            if b and rng.random() < .28: continue
            ts = t0 + b + rng.uniform(-.03, .05); n = int(4.2 * SR); tt = np.arange(n) / SR; f = _note(m)
            s = (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 1.1) + .35 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 2.0) + .10 * np.sin(6 * np.pi * f * tt) * np.exp(-tt * 3.5)) * np.minimum(1, tt / .012)
            i = max(0, int(ts * SR)); e = min(len(out), i + n); out[i:e] += (s * rng.uniform(.055, .08))[:e - i]
        k += 1; t0 += bar
    out = room(out, .35, 2.6, seed)[:N]
    if rain:
        w = rng.standard_normal(N); F = np.fft.rfft(w); fr = np.fft.rfftfreq(N, 1 / SR)
        F *= 1 / (1 + (fr / 1400) ** 2) * (fr / (fr + 260)); r = np.fft.irfft(F, N); r /= np.abs(r).max()
        sl = .8 + .2 * np.sin(2 * np.pi * np.arange(N) / SR / 17); out = out + r * .035 * sl
    f = min(N // 3, int(3 * SR)); out[:f] *= np.linspace(0, 1, f); out[-f:] *= np.linspace(1, 0, f)
    return out / max(1e-6, np.abs(out).max()) * .5

def room(x, wet=.16, secs=1.3, seed=3):
    """Tiếng vang phòng nhỏ, êm."""
    n = int(secs * SR); rng = np.random.default_rng(seed); t = np.arange(n) / SR
    h = rng.standard_normal(n) * np.exp(-t * 5.2 / secs); H = np.fft.rfft(h); fr = np.fft.rfftfreq(n, 1 / SR); h = np.fft.irfft(H / (1 + (fr / 2600) ** 2), n)
    h[:int(.012 * SR)] = 0; h /= np.sqrt((h ** 2).sum())
    M = len(x) + n; y = np.fft.irfft(np.fft.rfft(x, M) * np.fft.rfft(h, M), M)[:len(x)]
    return x + y * wet

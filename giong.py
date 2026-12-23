# GIỌNG NHẸ NHÀNG (yêu cầu 23/12/2026): mọi video tiếng Trung và tiếng Anh đọc chậm, êm; podcast theo kiểu "nghe để chữa lành".
# Đổi giọng thì chỉ sửa bảng V dưới đây. Mỗi giọng: (tên giọng edge-tts, tốc độ, cao độ).
import os, subprocess, asyncio, time
import numpy as np
SR = 44100
V = {
    'zh':  ('zh-CN-XiaoyiNeural', '-24%', '-30Hz'), 'zhs': ('zh-CN-XiaoyiNeural', '-18%', '-30Hz'),
    'zhB': ('zh-CN-YunxiNeural', '-16%', '-6Hz'),
    'en':  ('en-US-AvaNeural', '-24%', '-4Hz'), 'ens': ('en-US-AvaNeural', '-18%', '-4Hz'),
    'vi':  ('vi-VN-HoaiMyNeural', '-7%', '-8Hz'), 'viB': ('vi-VN-NamMinhNeural', '-7%', '-4Hz'),
    # podcast chữa lành: chậm hơn nữa, trầm và ấm
    'podA': ('zh-CN-XiaoxiaoNeural', '-24%', '-14Hz'), 'podB': ('zh-CN-YunxiNeural', '-22%', '-10Hz'),
}
# làm ấm: bớt chói, bớt gắt, đều tiếng
WARM = 'highpass=f=70,equalizer=f=220:t=q:w=1:g=2.2,equalizer=f=3800:t=q:w=1.1:g=-2.5,treble=g=-3:f=7500,acompressor=threshold=0.12:ratio=2.2:attack=12:release=180:makeup=1.3'

def speak(text, kind, out):
    if os.environ.get('HSK_FAKE_TTS'):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'sine=f=300:d={max(.5, len(text) * .08):.2f}', out], check=True); return 'fake'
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
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', WARM, '-b:a', '128k', out], check=True)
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

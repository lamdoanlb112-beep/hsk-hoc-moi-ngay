# Nhạc nền + hiệu ứng cho Tập 41: Hình nào khác nhỉ? 🔍 (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 93.0; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(41)
def add(sig, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if 0 <= i < N: out[i:j] += g * sig[:j - i]
def tt(d): return np.arange(int(d * SR)) / SR
def note(n): return 440 * 2 ** ((n - 69) / 12)
def pluck(f, d=.45, a=.2):
    x = tt(d); return a * np.exp(-x * 6) * (np.sin(2*np.pi*f*x) + .45*np.sin(4*np.pi*f*x) + .2*np.sin(6*np.pi*f*x))
def bell(f, d=.8, a=.15):
    x = tt(d); return a * np.exp(-x * 4) * (np.sin(2*np.pi*f*x) + .3*np.sin(2*np.pi*f*2.76*x))
def sweep(f0, f1, d, a=.2, decay=4):
    x = tt(d); f = f0 + (f1 - f0) * x / d
    return a * np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-x * decay)
def noise(d, a=.1, decay=30):
    x = tt(d); return a * rng.normal(0, 1, len(x)) * np.exp(-x * decay)
beat = 60 / 104
mel = [79, 76, 77, 74, 76, 72, 74, -1, 72, 74, 76, 77, 79, 77, 76, -1]
bass = [48, 53, 55, 48]
def music(t0, t1, vol):
    k = 0; t = t0
    while t < t1 - .01:
        n = mel[k % len(mel)]
        if n > 0: add(pluck(note(n), .5, .08 * vol), t)
        if k % 4 == 0: add(pluck(note(bass[(k // 8) % len(bass)]), 1.1, .1 * vol), t)
        if k % 2 == 1: add(noise(.05, .015 * vol, 60), t)
        k += 1; t += beat / 2
for a, b, v in [(0, 6.8, 1.1), (6.8, 83.2, 0.6), (83.2, 92.0, 0.95)]: music(a, b, v)
for i, n in enumerate([74, 78, 81, 86]): add(bell(note(n), .7, .12), .4 + i * .12)
for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .8, .13), 23.3 + i * .1)
for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .8, .13), 35.3 + i * .1)
for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .8, .13), 47.5 + i * .1)
for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .8, .13), 60.0 + i * .1)
for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .8, .13), 67.10000000000001 + i * .1)
for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .8, .13), 72.1 + i * .1)
fe = int((T - 1.5) * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

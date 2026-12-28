# Nhạc nền + hiệu ứng cho Tập 38: Tiếng nhạc gì thế? 🥁🎹 (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 94.0; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(38)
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
for a, b, v in [(0, 6.8, 1.1), (6.8, 18.8, 0.6), (27.3, 30.8, 0.6), (39.7, 43.5, 0.6), (53.0, 56.5, 0.6), (65.4, 68.6, 0.6), (73.7, 84.2, 0.6), (84.2, 93.0, 0.95)]: music(a, b, v)
for i, n in enumerate([74, 78, 81, 86]): add(bell(note(n), .7, .12), .4 + i * .12)

def drum(t, v=.5): add(sweep(170, 70, .32, v, 11), t); add(noise(.08, .1, 55), t)
def flute(n, d, a=.16):
    x = tt(d); f = note(n) * (1 + .006 * np.sin(2 * np.pi * 5 * x)); env = np.minimum(1, x / .06) * np.minimum(1, (d - x) / .1)
    return a * env * (np.sin(2 * np.pi * np.cumsum(f) / SR) + .18 * np.sin(4 * np.pi * np.cumsum(f) / SR)) + env * noise(d, .006, 0)

T1, T2, T3, T4, T5 = 19.2, 31.2, 43.9, 56.9, 68.9
for i in range(7): drum(T1 + [0, .4, .8, 1.2, 1.4, 1.6, 2.0][i] * 1.3)
for i in range(4): drum(25.1 + .2 + i * .35, .35)
for i in range(9): add(bell(note([88, 93][i % 2]), .9, .2), T2 + i * .36)
for i in range(5): add(bell(note([88, 93][i % 2]), .8, .13), 37.5 + .2 + i * .34)
for i, n in enumerate([60, 62, 64, 65, 67, 65, 64, 62, 60]): add(pluck(note(n + 12), .9, .3), T3 + i * .4)
for i, n in enumerate([72, 76, 79, 84]): add(pluck(note(n), .9, .22), 50.8 + .2 + i * .3)
for n, s, d in [(79, 0, .8), (81, .8, .4), (79, 1.2, .4), (76, 1.6, .8), (74, 2.4, .4), (76, 2.8, .4), (72, 3.2, .8)]: add(flute(n, d), T4 + s)
for n, s, d in [(76, 0, .5), (79, .5, .5), (84, 1.0, 1.0)]: add(flute(n, d, .11), 63.2 + .2 + s)
for i in range(12): drum(T5 + i * .38, .32 if i % 2 else .45)
for i, n in enumerate([72, 72, 79, 79, 81, 81, 79, -1, 77, 77, 76, 76]):
    if n > 0: add(pluck(note(n), .8, .24), T5 + i * .38); add(flute(n, .36, .07), T5 + i * .38)
for i in range(6): add(bell(note([84, 88][i % 2]), .6, .09), T5 + i * .76)
for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .8, .13), 73.7 + i * .1)
fe = int((T - 1.5) * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = np.tanh(out * 2.6); out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

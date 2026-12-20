# Nhạc nền + hiệu ứng cho Tập 9: Ăn rau xanh mau lớn (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 115.0; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(9)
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
beat = 60 / 106
mel = [72, 74, 76, 72, 76, 77, 79, -1, 79, 81, 79, 77, 76, 72, 74, -1, 72, 74, 76, 79, 77, 76, 74, 72, 71, 72, 74, 76, 72, -1, 72, -1]
bass = [48, 53, 55, 48]
def music(t0, t1, vol):
    k = 0; t = t0
    while t < t1 - .01:
        n = mel[k % len(mel)]
        if n > 0: add(pluck(note(n), .5, .08 * vol), t)
        if k % 4 == 0: add(pluck(note(bass[(k // 8) % len(bass)]), 1.1, .1 * vol), t)
        if k % 2 == 1: add(noise(.05, .015 * vol, 60), t)
        k += 1; t += beat / 2
for a, b, v in [(0, 6.6, 1.1), (6.6, 36.3, 0.7), (36.3, 56.4, 0.5), (56.4, 91.9, 0.8), (101.0, 114, 0.9)]: music(a, b, v)
for i, n in enumerate([74, 78, 81, 86]): add(bell(note(n), .7, .12), .4 + i * .12)
for t in np.arange(6.8, 8.9, 1/2.2): add(sweep(250, 700, .22, .1, 10), t)
for t in np.arange(12.5, 14.5, .32): add(sweep(110, 70, .09, .28, 30), t)
add(sweep(600, 250, .6, .12, 3), 18.6)
add(bell(note(72), .9, .17), 36.3)
add(bell(note(76), .9, .17), 41.2)
add(bell(note(79), .9, .17), 46.2)
add(bell(note(84), .9, .17), 50.5)
for i in range(4): add(noise(.07, .14, 45), 62.4+i*.8)
for i, n in enumerate([84, 88, 91, 96]): add(bell(note(n), .8, .12), 62.4 + i * .12)
for t in np.arange(72.8, 89.6, .3): add(sweep(110, 70, .07, .15, 30), t)
for i, n in enumerate([72, 79, 84]): add(bell(note(n), 1.2, .13), 92.0 + i * .15)
for i, n in enumerate([79, 76, 72]): add(bell(note(n), 1.0, .12), 109.3 + i * .3)
fe = int((T - 1.5) * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

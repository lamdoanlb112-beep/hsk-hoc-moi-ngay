# Nhạc nền + hiệu ứng cho Tập 10: Dọn dẹp đồ chơi (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 114.0; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(10)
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
beat = 60 / 110
mel = [72, 76, 79, 76, 74, 77, 81, 77, 72, 76, 79, 84, 79, -1, 76, -1, 77, 76, 74, 72, 71, 74, 79, 77, 76, 74, 72, 71, 72, -1, 72, -1]
bass = [48, 53, 55, 48]
def music(t0, t1, vol):
    k = 0; t = t0
    while t < t1 - .01:
        n = mel[k % len(mel)]
        if n > 0: add(pluck(note(n), .5, .08 * vol), t)
        if k % 4 == 0: add(pluck(note(bass[(k // 8) % len(bass)]), 1.1, .1 * vol), t)
        if k % 2 == 1: add(noise(.05, .015 * vol, 60), t)
        k += 1; t += beat / 2
for a, b, v in [(0, 6.6, 1.1), (6.6, 28.9, 0.7), (29.9, 55.1, 0.6), (55.1, 89.4, 0.75), (99.3, 113, 0.9)]: music(a, b, v)
for i, n in enumerate([74, 78, 81, 86]): add(bell(note(n), .7, .12), .4 + i * .12)
for i in range(8): add(bell(note(76+i), .4, .08), 7.5+i*.2)
for t in np.arange(14.5, 20.1, 1/2.2): add(sweep(250, 700, .22, .1, 10), t)
for t in np.arange(21.9, 28.9, .32): add(sweep(110, 70, .09, .28, 30), t)
add(noise(.3, .3, 10), 28.9+.3); add(sweep(500, 120, .6, .2, 3), 28.9+.3)
add(bell(note(72), .9, .17), 55.1)
add(bell(note(76), .9, .17), 58.4)
add(bell(note(79), .9, .17), 62.1)
d=(72.7-(66.5))/8
for k in range(8): add(bell(note(72+[0,2,4,5,7,9,11,12][k]), .5, .12), 66.5+k*d+.6)
for i, n in enumerate([84, 88, 91, 96]): add(bell(note(n), .8, .12), 73.5 + i * .12)
for i, n in enumerate([72, 79, 84]): add(bell(note(n), 1.2, .13), 89.5 + i * .15)
for i, n in enumerate([79, 76, 72]): add(bell(note(n), 1.0, .12), 108.2 + i * .3)
fe = int((T - 1.5) * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

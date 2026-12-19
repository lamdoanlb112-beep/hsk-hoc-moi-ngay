# Nhạc nền + hiệu ứng cho Tập 8: Chơi cùng nhau vui hơn (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 113.0; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(8)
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
beat = 60 / 108
mel = [72, 76, 79, 76, 77, 74, 71, -1, 72, 76, 79, 84, 83, -1, 79, -1, 81, 79, 77, 76, 74, 77, 76, 74, 72, 74, 76, 79, 72, -1, 72, -1]
bass = [48, 55, 57, 53]
def music(t0, t1, vol):
    k = 0; t = t0
    while t < t1 - .01:
        n = mel[k % len(mel)]
        if n > 0: add(pluck(note(n), .5, .08 * vol), t)
        if k % 4 == 0: add(pluck(note(bass[(k // 8) % len(bass)]), 1.1, .1 * vol), t)
        if k % 2 == 1: add(noise(.05, .015 * vol, 60), t)
        k += 1; t += beat / 2
for a, b, v in [(0, 6.6, 1.1), (6.6, 29.6, 0.7), (29.6, 54.4, 0.4), (54.4, 88.7, 0.75), (97.8, 112, 0.9)]: music(a, b, v)
for i, n in enumerate([74, 78, 81, 86]): add(bell(note(n), .7, .12), .4 + i * .12)
for t in np.arange(18.5, 20.900000000000002, .32): add(sweep(110, 70, .09, .28, 30), t)
add(sweep(500, 180, .9, .12, 2), 29.6)
for t in np.arange(30.0, 33.2, .4): add(sweep(110, 70, .09, .22, 30), t)
for t in np.arange(35.2, 42.4, 1.3): add(sweep(300, 900, .25, .1, 6), t); add(noise(.06, .12, 50), t+1.25)
for t in np.arange(48.5, 51.7, .25): add(noise(.05, .06, 40), t)
for i, n in enumerate([84, 88, 91, 96]): add(bell(note(n), .8, .12), 63.8 + i * .12)
d=(72.4-(68.8))/5
for k in range(5): add(bell(note([72,74,76,77,79][k]), .7, .16), 68.8+k*d); add(noise(.05, .14, 50), 68.8+(k+1)*d-.05)
for i, n in enumerate([72, 79, 84]): add(bell(note(n), 1.2, .13), 88.8 + i * .15)
for i, n in enumerate([79, 76, 72]): add(bell(note(n), 1.0, .12), 107.4 + i * .3)
fe = int((T - 1.5) * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

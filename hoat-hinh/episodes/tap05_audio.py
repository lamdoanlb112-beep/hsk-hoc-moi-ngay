# Nhạc nền + hiệu ứng cho Tập 5: Cùng đếm sao trên trời (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 120.0; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(5)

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

# ---- nhạc ru êm (Đô trưởng), 84 bpm ----
beat = 60 / 84
mel = [72,76,79,76, 74,77,81,77, 72,76,79,84, 79,-1,76,-1,
       77,81,84,81, 76,79,84,79, 74,77,79,74, 72,-1,72,-1]
bass = [48, 53, 55, 48]
def music(t0, t1, vol, m=mel):
    k = 0; t = t0
    while t < t1 - .01:
        n = m[k % len(m)]
        if n > 0: add(bell(note(n), .9, .07 * vol), t)
        if k % 4 == 0: add(pluck(note(bass[(k // 8) % 4]), 1.2, .1 * vol), t)
        k += 1; t += beat / 2
music(0, 6.4, 1.1)
music(6.4, 25.0, .7)
music(25.0, 49.0, .5)
music(49.0, 96.0, .7)
music(102.2, 119.0, .9)

# ---- hiệu ứng ----
for i, n in enumerate([74, 78, 81, 86]): add(bell(note(n), .7, .12), .4 + i * .12)
for t in np.arange(6.8, 10.0, 1 / 2.2): add(sweep(250, 700, .22, .1, 10), t)       # Thỏ nhảy vào
for t in np.arange(14.4, 18.6, .32): add(sweep(110, 70, .09, .28, 30), t)          # bước chân Gấu
for i, t in enumerate([25.4, 27.4, 29.4, 31.4, 33.4, 35.4, 37.4, 39.4, 41.4, 43.4]):
    add(bell(note(72 + [0, 2, 4, 5, 7, 9, 11, 12, 14, 16][i]), .9, .16), t)       # sao sáng lên
for i, n in enumerate([84, 88, 91, 96]): add(bell(note(n), .8, .1), 45.6 + i * .12)
add(sweep(2400, 600, 1.6, .12, 1.5), 50.0)                                           # sao băng
for i in range(8): add(bell(note(84 + [0, 4, 7, 12, 16, 19, 24, 19][i]), .6, .07), 56.2 + i * .14)
for t in np.arange(63.2, 70.0, .45): add(bell(note(96 + (int(t * 10) % 3) * 2), .3, .04), t)  # đom đóm
add(sweep(500, 260, 1.2, .1, 1.5), 71.5)                                             # ngáp
for i, n in enumerate([72, 79, 84]): add(bell(note(n), 1.2, .13), 96.2 + i * .15)
for i, t in enumerate([102.9, 103.5, 104.1, 104.7, 105.3, 106.0, 106.6, 107.2, 107.8, 108.5]):
    add(bell(note(72 + [0, 2, 4, 5, 7, 9, 11, 12, 14, 16][i]), .6, .1), t)
for i, n in enumerate([79, 76, 72]): add(bell(note(n), 1.0, .12), 115.0 + i * .3)

fe = int(118.5 * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

# Nhạc nền + hiệu ứng cho Tập 2: Cầu vồng sau mưa (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 120.0; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(7)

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

# ---- nhạc nền vui (Sol trưởng), 112 bpm ----
beat = 60 / 112
mel = [74,79,83,79, 81,79,76,79, 74,76,79,81, 83,81,79,-1,
       79,83,86,83, 81,79,76,74, 76,79,81,79, 79,-1,79,-1]
bass = [43, 48, 50, 43]
def music(t0, t1, vol, m=mel):
    k = 0; t = t0
    while t < t1 - .01:
        n = m[k % len(m)]
        if n > 0: add(pluck(note(n), .4, .08 * vol), t)
        if k % 4 == 0: add(pluck(note(bass[(k // 8) % 4]), .9, .12 * vol), t)
        if k % 2 == 1: add(noise(.04, .02 * vol, 90), t)
        k += 1; t += beat / 2
music(0, 6.4, 1.1)
music(6.4, 28.0, .8)
# đoạn mưa: nhạc chậm, giọng thứ
for i, t in enumerate(np.arange(33.0, 46.0, beat)):
    add(pluck(note([55, 58, 62, 58][i % 4]), .7, .05), t)
music(46.0, 56.5, .55, [79,-1,76,-1, 74,-1,76,-1, 79,-1,81,-1, 79,-1,-1,-1])
music(61.4, 69.6, .8)
music(85.6, 104.3, .85)
music(112.0, 119.0, 1.1)

# ---- tiếng mưa (nhiễu lọc) 34 -> 57.4 ----
a, b = int(33.8 * SR), int(57.6 * SR)
r = rng.normal(0, 1, b - a)
k = 6; r = np.convolve(r, np.ones(k) / k, 'same')
env = np.clip((np.arange(b - a) / SR) / 1.2, 0, 1) * np.clip(((b - a) / SR - np.arange(b - a) / SR) / 1.6, 0, 1)
out[a:b] += r * .07 * env
for t in np.arange(34.2, 57, .23):  # tí tách
    add(sweep(2400 + rng.random() * 1500, 1800, .03, .05 * rng.random() + .02, 80), t)

# ---- hiệu ứng ----
for i, n in enumerate([74, 78, 81, 86]): add(bell(note(n), .7, .12), .4 + i * .12)      # tiêu đề
for t in np.arange(6.6, 11.6, 1 / 2.2): add(sweep(250, 700, .22, .1, 10), t)          # Thỏ nhảy vào
for t in np.arange(12.0, 14.8, 1 / 1.6): add(sweep(300, 800, .18, .07, 10), t)
for t in np.arange(14.0, 19.2, .32): add(sweep(110, 70, .09, .28, 30), t)              # bước chân Gấu
add(noise(2.5, .06, 1.2), 28.0)                                                         # gió nổi
add(noise(2.0, .5, 2.2) * np.sin(np.linspace(0, 3, int(2.0 * SR)))[: int(2.0 * SR)], 33.65)  # sấm
add(sweep(90, 50, 1.6, .35, 2), 33.7)
for i, n in enumerate([67, 66, 65]): add(sweep(note(n), note(n) * .97, .35, .1, 4), 35.7 + i * .35)  # Thỏ ướt
add(sweep(300, 1400, .25, .18, 6), 39.4); add(noise(.12, .12, 30), 39.6)              # bật ô
for t in np.arange(43.2, 44.8, 1 / 2.2): add(sweep(250, 700, .22, .1, 10), t)          # Thỏ nhảy vào ô
for i in range(6): add(bell(note(86 + [0, 2, 4, 7, 9, 12][i]), .6, .07), 57.4 + i * .15)  # nắng lên
for i in range(10): add(bell(note(84 + [0, 4, 7, 12, 16][i % 5]), .7, .08), 61.4 + i * .12)  # cầu vồng
for i, t in enumerate([70.0, 72.2, 74.4, 76.6, 78.8, 81.0, 83.2]):                      # từng màu
    add(bell(note(72 + [0, 2, 4, 5, 7, 9, 11][i]), 1.0, .16), t)
    add(sweep(600, 1400, .15, .06, 10), t)
for i, t in enumerate(np.arange(87.2, 90.6, (90.6 - 87.2) / 7)): add(bell(note(84 + [0, 2, 4, 5, 7, 9, 11][i]), .5, .1), t)
for t in np.arange(100, 104.3, 1 / 2): add(sweep(250, 700, .2, .08, 10), t)            # nhảy múa
for i, n in enumerate([72, 79, 84]): add(bell(note(n), 1.2, .13), 104.4 + i * .15)     # bài học
for i, n in enumerate([74, 78, 81, 86, 81, 86]): add(bell(note(n), .6, .12), 117.2 + i * .14)

fe = int(118.5 * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

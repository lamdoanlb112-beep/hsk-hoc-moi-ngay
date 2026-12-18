# Nhạc nền + hiệu ứng cho Tập 3: Chiếc diều mắc trên cây (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 120.0; N = int(SR * T)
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

# ---- nhạc nền vui (Sol trưởng), 116 bpm ----
beat = 60 / 116
mel = [79,83,86,83, 81,79,76,79, 74,76,79,81, 83,-1,79,-1,
       81,83,86,88, 86,83,81,79, 76,79,81,83, 79,-1,79,-1]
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
music(6.4, 36.0, .7)
music(36.0, 48.0, 1.0)
for i, t in enumerate(np.arange(48.2, 61.0, beat)):   # đoạn diều mắc cây: nhạc chậm
    add(pluck(note([55, 58, 62, 58][i % 4]), .7, .05), t)
music(61.0, 96.0, .8)
music(109.2, 119.0, 1.1)

# ---- hiệu ứng ----
for i, n in enumerate([74, 78, 81, 86]): add(bell(note(n), .7, .12), .4 + i * .12)
for t in np.arange(6.6, 11.0, .32): add(sweep(110, 70, .09, .28, 30), t)          # bước chân Gấu
for t in np.arange(6.6, 9.6, 1 / 2.2): add(sweep(250, 700, .22, .1, 10), t)       # Thỏ nhảy vào
add(bell(note(84), .8, .14), 15.2)
for i, t in enumerate([16.4, 17.2, 18.0]): add(bell(note(76 + i * 4), .6, .14), t)  # đếm cạnh
add(bell(note(88), .9, .14), 24.6); add(bell(note(84), .9, .14), 28.2)
for i, t in enumerate([32.2, 33.1, 34.0]): add(bell(note(79 + i * 5), .7, .13), t)
for t in np.arange(36.2, 38.8, 1 / 2.2): add(sweep(250, 700, .22, .1, 10), t)
for t in np.arange(39.6, 44.2, .26): add(sweep(110, 70, .09, .28, 30), t)          # Gấu chạy
add(sweep(400, 1400, 1.2, .1, 1.5), 40.0)                                            # diều bay lên
add(noise(3.0, .12, .9), 47.6)                                                       # gió mạnh
add(sweep(1200, 300, 1.4, .15, 2), 48.4)                                             # diều rơi
add(noise(.3, .2, 15), 50.9)                                                          # mắc vào lá
for i, n in enumerate([67, 66, 65]): add(sweep(note(n), note(n) * .97, .35, .1, 4), 52.6 + i * .35)
add(bell(note(91), .8, .16), 61.0); add(bell(note(96), .8, .12), 61.15)              # ý tưởng
for i, t in enumerate([66.1, 66.8, 67.4]): add(sweep(300 + i * 150, 600 + i * 200, .2, .14, 8), t)
add(sweep(300, 900, .3, .14, 6), 67.6)
add(noise(.25, .15, 15), 70.8); 
for i in range(6): add(bell(note(84 + [0, 4, 7, 12, 16, 19][i]), .6, .08), 71.0 + i * .1)
for t in np.arange(83, 95, 1 / 2): add(sweep(250, 700, .2, .06, 10), t)
for i, n in enumerate([72, 79, 84]): add(bell(note(n), 1.2, .13), 96.2 + i * .15)
for i, t in enumerate([104.4, 105.3, 106.2]): add(bell(note(79 + i * 5), .7, .13), t)
for i, n in enumerate([74, 78, 81, 86, 81, 86]): add(bell(note(n), .6, .12), 112.8 + i * .14)

fe = int(118.5 * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

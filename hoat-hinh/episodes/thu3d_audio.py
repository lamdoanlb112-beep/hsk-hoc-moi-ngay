# Nhạc nền + hiệu ứng cho đoạn 3D thử (30 giây)
import numpy as np, wave, os
SR = 44100; T = 30.0; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(9)
def add(sig, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i < N: out[i:j] += g * sig[:j - i]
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
beat = 60 / 120
mel = [72,76,79,76, 77,76,74,72, 74,77,81,79, 77,76,74,-1, 76,79,84,79, 81,79,77,76, 74,76,77,74, 72,-1,72,-1]
bass = [48, 53, 55, 48]
def music(t0, t1, vol):
    k = 0; t = t0
    while t < t1 - .01:
        m = mel[k % len(mel)]
        if m > 0: add(pluck(note(m), .4, .08 * vol), t)
        if k % 4 == 0: add(pluck(note(bass[(k // 8) % 4]), .9, .13 * vol), t)
        if k % 2 == 1: add(noise(.04, .025 * vol, 90), t)
        if k % 4 == 2: add(sweep(160, 50, .12, .25 * vol, 25), t)   # trống nhẹ
        k += 1; t += beat / 2
music(0, 15.4, .9); music(15.4, 22.4, 1.3); music(22.4, 29.2, .9)
for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .8, .13), .4 + i * .12)      # tiêu đề
for t in np.arange(2.0, 4.8, 1 / 2.4): add(sweep(250, 700, .22, .12, 10), t)             # Thỏ nhảy vào
for t in np.arange(8.4, 11, .28): add(sweep(110, 70, .09, .3, 30), t)                     # bước chân Gấu
for t in np.arange(15.5, 22.2, 1 / 2.1): add(sweep(300, 800, .18, .07, 12), t)          # nhảy múa
for i in range(10): add(bell(note(84 + [0, 4, 7, 12][i % 4]), .5, .06), 25 + i * .15)   # lấp lánh tạm biệt
fe = int(29 * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

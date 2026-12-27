# Nhạc nền + hiệu ứng cho phim mèo 01 (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 23.5; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(101)
def add(sig, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if 0 <= i < N: out[i:j] += g * sig[:j - i]
def tt(d): return np.arange(int(d * SR)) / SR
def note(n): return 440 * 2 ** ((n - 69) / 12)
def pluck(f, d=.45, a=.2):
    x = tt(d); return a * np.exp(-x * 6) * (np.sin(2*np.pi*f*x) + .45*np.sin(4*np.pi*f*x) + .2*np.sin(6*np.pi*f*x))
def sweep(f0, f1, d, a=.2, decay=4):
    x = tt(d); f = f0 + (f1 - f0) * x / d
    return a * np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-x * decay)
def noise(d, a=.1, decay=30):
    x = tt(d); return a * rng.normal(0, 1, len(x)) * np.exp(-x * decay)
beat = 60 / 118
mel = [72, -1, 75, 77, 79, -1, 77, 75, 72, -1, 70, 72, 75, -1, -1, -1]
bass = [48, 51, 46, 43]
t = 0; k = 0
while t < T - 1.2:
    n = mel[k % len(mel)]
    if n > 0: add(pluck(note(n), .4, .07), t)
    if k % 4 == 0: add(pluck(note(bass[(k // 8) % 4]), 1.0, .11), t)
    if k % 2 == 1: add(noise(.05, .02, 60), t)
    k += 1; t += beat / 2
for tw in [1.0, 9.4, 16.0]: add(noise(.6, .12, 5) * np.linspace(1, .2, int(.6 * SR)), tw)   # tiếng vụt chạy qua
for tc in [4.2, 9.2, 12.4, 16.0, 20.2]: add(sweep(900, 300, .18, .1, 8), tc)                 # chuyển cảnh
for i, n in enumerate([84, 88, 91, 96]): add(pluck(note(n), .5, .1), 12.7 + i * .08)        # khoe điện thoại
add(sweep(700, 180, .9, .2, 2), 18.5); add(sweep(500, 120, 1.0, .2, 2), 20.4)               # hoảng hốt
fe = int((T - 1.2) * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

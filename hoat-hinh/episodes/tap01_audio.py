# Nhạc nền + hiệu ứng âm thanh cho Tập 1 (tự tạo bằng numpy, không dùng nhạc có bản quyền)
import numpy as np, wave, os
SR = 44100; T = 120.0; N = int(SR * T)
out = np.zeros(N)
rng = np.random.default_rng(5)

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

# ---- nhạc nền vui tươi (Đô trưởng ngũ cung), 118 bpm ----
beat = 60 / 118
mel = [72,76,79,76, 74,72,74,76, 72,76,79,81, 79,76,74,-1,
       76,79,81,79, 76,74,72,74, 76,74,72,69, 72,-1,72,-1]
bass = [48, 53, 55, 48]
def music(t0, t1, vol):
    k = 0; t = t0
    while t < t1 - .01:
        m = mel[k % len(mel)]
        if m > 0: add(pluck(note(m), .4, .08 * vol), t)
        if k % 4 == 0: add(pluck(note(bass[(k // 8) % 4]), .9, .12 * vol), t)
        if k % 2 == 1: add(noise(.04, .02 * vol, 90), t)
        k += 1; t += beat / 2
music(0, 6.4, 1.1)
music(6.4, 62.2, .8)
music(70.2, 80.4, .8)
music(93.0, 104.3, .9)
music(112.0, 119.0, 1.1)
# đoạn suy nghĩ: tích tắc
for i, t in enumerate(np.arange(66.4, 69.8, .5)):
    add(noise(.03, .18, 200) + sweep(1800 if i % 2 else 1400, 1800 if i % 2 else 1400, .03, .1, 100), t)
# đoạn hồi hộp trước khi Thỏ hiện ra (80.4–93): nhạc chậm, nhẹ
for i, t in enumerate(np.arange(80.4, 93, beat)):
    add(pluck(note([60, 63, 67, 63][i % 4]), .6, .05), t)

# ---- hiệu ứng ----
# tiêu đề
for i, n in enumerate([72, 76, 79, 84]): add(bell(note(n), .7, .12), .4 + i * .12)
# bước chân Gấu
for a, b in [(6, 10.5), (25.5, 29.5), (51.5, 55.4), (75, 79.8), (96.5, 98.6)]:
    for t in np.arange(a, b, .32): add(sweep(110, 70, .09, .28, 30), t)
# hái táo: vút lên + rơi vào giỏ + đếm
for i, p in enumerate([12.2, 13.6, 15.0, 16.4, 17.8]):
    add(sweep(500, 1200, .18, .12, 8), p)
    add(sweep(300, 180, .12, .18, 25), p + .55); add(noise(.06, .05, 60), p + .55)
    add(bell(note(76 + [0, 2, 4, 7, 9][i]), .6, .14), p - .05)
# bụi cây xào xạc
for t in [29.4, 37.4, 42.1, 48.4]: add(noise(.35, .08, 6), t)
add(noise(1.0, .1, 2), 79.8)
# Thỏ nhảy: boing
for a, b in [(33.2, 35.2), (35.5, 37.5), (44.4, 46.2), (46.5, 48.5), (96.5, 99)]:
    for t in np.arange(a, b, 1 / 2.2): add(sweep(250, 700, .22, .1, 10), t)
# Thỏ lấy táo: pop + số trong giỏ giảm
for t in [35.3, 46.3]:
    add(sweep(900, 400, .1, .15, 20), t)
    add(bell(note(67), .5, .1), t + .1)
# Gấu đếm 1,2,3
for i, t in enumerate([56.9, 57.5, 58.1]): add(bell(note(76 + 2 * i), .5, .12), t)
# Gấu ngạc nhiên
add(sweep(400, 900, .25, .15, 6), 59.0); add(sweep(400, 900, .25, .15, 6), 59.35)
# đáp án đúng: tada
for i, n in enumerate([72, 76, 79]): add(bell(note(n), 1.0, .14), 70.2 + i * .1)
add(bell(note(84), 1.4, .16), 70.5)
# vết táo cắn
for i in range(5): add(sweep(700, 900, .06, .08, 30), 74.6 + i * .25)
# Thỏ bật ra khỏi bụi
add(sweep(200, 1000, .35, .2, 5), 80.7)
# Thỏ buồn: kèn trầm đi xuống
for i, n in enumerate([62, 61, 60]): add(sweep(note(n), note(n) * .97, .45, .12, 3), 88.6 + i * .45)
add(sweep(note(59), note(57), 1.0, .12, 2), 89.95)
# làm lành, ăn chung: lấp lánh
for i in range(8): add(bell(note(84 + [0, 4, 7, 12][i % 4]), .5, .07), 99.3 + i * .12)
for t in [101.6, 102.3, 103.0]: add(noise(.08, .08, 40), t)   # tiếng nhai
# bài học
for i, n in enumerate([72, 79, 84]): add(bell(note(n), 1.2, .13), 104.4 + i * .15)
# kết
for i, n in enumerate([72, 76, 79, 84, 79, 84]): add(bell(note(n), .6, .12), 117.2 + i * .14)

fe = int(118.5 * SR); out[fe:] *= np.linspace(1, 0, N - fe)
out = out / np.max(np.abs(out)) * .85
d = (np.repeat(out[:, None], 2, 1) * 32767).astype(np.int16)
w = wave.open(os.environ.get('BED_OUT', 'bed.wav'), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')

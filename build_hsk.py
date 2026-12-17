# Dựng video HSK dọc 1080x1920 có giọng đọc tiếng Trung + tiếng Việt.
# Dùng: python build_hsk.py lessons/2026-12-15/hsk1-bai01.json [...]   -> out/<file>.mp4
import json, os, sys, glob, subprocess, wave, asyncio, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
CREAM, RED, DARK, YEL, GRN, WHITE, GREY = '#FFF4E6', '#D62828', '#1E1E24', '#FFC828', '#2A9D4B', '#FFFFFF', '#7A7068'
ZH_VOICE = dict(voice='zh-CN-XiaoxiaoNeural', rate='-15%')
ZH_VOICE_SENT = dict(voice='zh-CN-XiaoxiaoNeural', rate='-8%')
VI_VOICE = dict(voice='vi-VN-HoaiMyNeural', rate='+0%')
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- fonts ----------------
def _cjk(weight):
    order = {'Black': ['Black', 'Bold', 'Regular'], 'Bold': ['Bold', 'Medium', 'Regular']}[weight]
    for p in [f'/usr/share/fonts/opentype/noto/NotoSansCJK-{w}.ttc' for w in order]:
        if os.path.exists(p):
            for i in range(10):
                try:
                    f = ImageFont.truetype(p, 40, index=i)
                    if 'SC' in ' '.join(f.getname()): return p, i
                except Exception: break
            return p, 0
    raise SystemExit('Thiếu font Noto Sans CJK (apt install fonts-noto-cjk)')
CJK_BLACK, CJK_BOLD = _cjk('Black'), _cjk('Bold')
LAT = os.path.join(HERE, 'fonts', 'Montserrat[wght].ttf')
_cache = {}
def F(kind, size):
    k = (kind, size)
    if k not in _cache:
        if kind == 'zh': _cache[k] = ImageFont.truetype(CJK_BLACK[0], size, index=CJK_BLACK[1])
        elif kind == 'py': _cache[k] = ImageFont.truetype(CJK_BOLD[0], size, index=CJK_BOLD[1])
        else:
            f = ImageFont.truetype(LAT, size)
            try: f.set_variation_by_axes([800 if kind == 'vib' else 600])
            except Exception: pass
            _cache[k] = f
    return _cache[k]

def is_cjk(ch): return '⺀' <= ch <= '鿿' or '豈' <= ch <= '﫿' or '＀' <= ch <= '￯' or '　' <= ch <= '〿'
def runs(text, latkind):
    out = []
    for ch in text:
        k = 'zh' if is_cjk(ch) else latkind
        if out and out[-1][0] == k: out[-1][1] += ch
        else: out.append([k, ch])
    return out
def text_w(d, text, kind, size):
    return sum(d.textlength(s, font=F(k if k != 'zh' else 'zh', size)) for k, s in runs(text, kind))
def wrap(d, text, kind, size, maxw):
    words = text.split(' ') if kind != 'zh' else list(text)
    lines, cur = [], ''
    sep = '' if kind == 'zh' else ' '
    for w_ in words:
        t = (cur + sep + w_) if cur else w_
        if text_w(d, t, kind, size) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines
def draw_text(d, cx, y, text, kind, size, fill, maxw=940, lh=1.25, stroke=0, sfill=None):
    """Căn giữa tại cx, trả về y kế tiếp. Tự xuống dòng; tách đoạn chữ Hán / Latin."""
    while True:
        lines = wrap(d, text, kind, size, maxw)
        if len(lines) <= 3 or size < 30: break
        size = int(size * 0.9)
    for ln in lines:
        x = cx - text_w(d, ln, kind, size) / 2
        for k, s in runs(ln, kind):
            f = F(k, size)
            d.text((x, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)
            x += d.textlength(s, font=f)
        y += int(size * lh)
    return y

def rrect(d, box, r, fill, outline=None, width=0): d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def base(lesson, idx=None, total=None):
    im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im)
    # chấm trang trí
    for i in range(14):
        x, y = (i * 263) % W, (i * 517) % H
        d.ellipse((x - 70, y - 70, x + 70, y + 70), fill='#FBE7CF')
    # băng trên
    d.rectangle((0, 0, W, 170), fill=RED)
    draw_text(d, W / 2, 48, f"HSK {lesson['level']} · BÀI {lesson['lesson']}", 'vib', 64, WHITE)
    # băng dưới
    d.rectangle((0, H - 150, W, H), fill=DARK)
    draw_text(d, W / 2, H - 112, 'Follow để học mỗi ngày', 'vib', 46, YEL)
    if idx is not None:
        bw = 760; x0 = (W - bw) / 2; y0 = H - 215
        rrect(d, (x0, y0, x0 + bw, y0 + 22), 11, '#EAD8C0')
        rrect(d, (x0, y0, x0 + bw * idx / total, y0 + 22), 11, RED)
    return im, d

# ---------------- scenes ----------------
def scene_intro(L):
    im, d = base(L)
    y = 420
    rrect(d, (140, y, W - 140, y + 110), 55, YEL)
    draw_text(d, W / 2, y + 22, L.get('badge', f"{len(L['words'])} từ · 1 phút"), 'vib', 54, DARK)
    y = draw_text(d, W / 2, 640, L['topic_zh'], 'zh', 190, RED)
    y = draw_text(d, W / 2, y + 10, L['topic_vi'], 'vib', 92, DARK)
    draw_text(d, W / 2, y + 60, L['hook'], 'vi', 58, GREY, maxw=880)
    return im

def scene_word(L, i, w):
    im, d = base(L, i + 0.5, len(L['words']))
    draw_text(d, W / 2, 230, f"{i + 1}/{len(L['words'])}", 'vib', 54, GREY)
    rrect(d, (90, 340, W - 90, 1330), 60, WHITE, outline='#F0D9BD', width=6)
    size = 330 if len(w['hanzi']) <= 2 else (250 if len(w['hanzi']) == 3 else 190)
    y = draw_text(d, W / 2, 500, w['hanzi'], 'zh', size, DARK, maxw=860, lh=1.15)
    y = draw_text(d, W / 2, y + 40, w['pinyin'], 'py', 100, RED)
    y = draw_text(d, W / 2, y + 50, w['vi'], 'vib', 84, DARK, maxw=820)
    if w.get('tip'):
        rrect(d, (120, 1400, W - 120, 1660), 40, '#FFF0C2')
        draw_text(d, W / 2, 1430, '💡 Mẹo nhớ'.replace('💡 ', ''), 'vib', 44, RED)
        draw_text(d, W / 2, 1500, w['tip'], 'vi', 46, DARK, maxw=780)
    return im

def scene_example(L, i, w):
    im, d = base(L, i + 1, len(L['words']))
    draw_text(d, W / 2, 230, f"{i + 1}/{len(L['words'])} · Ví dụ", 'vib', 54, GREY)
    rrect(d, (90, 340, W - 90, 560), 50, WHITE, outline='#F0D9BD', width=6)
    draw_text(d, W / 2, 380, f"{w['hanzi']}  =  {w['vi']}", 'vib', 72, DARK, maxw=820)
    rrect(d, (90, 640, W - 90, 1340), 60, DARK)
    n = len(w['ex_hanzi'])
    zs = 112 if n <= 7 else max(64, int(820 / n)) if n <= 13 else 80
    ys = 780 if n <= 13 else 720
    y = draw_text(d, W / 2, ys, w['ex_hanzi'], 'zh', zs, YEL, maxw=840, lh=1.3)
    y = draw_text(d, W / 2, y + 30, w['ex_pinyin'], 'py', 56, '#FFB4A8', maxw=820)
    draw_text(d, W / 2, y + 50, w['ex_vi'], 'vi', 56, WHITE, maxw=820)
    return im

def scene_review(L):
    im, d = base(L, len(L['words']), len(L['words']))
    draw_text(d, W / 2, 240, 'Ôn nhanh!', 'vib', 90, RED)
    n = len(L['words']); top = 420; rowh = min(220, int(1250 / n))
    for i, w in enumerate(L['words']):
        y = top + i * rowh
        rrect(d, (90, y, W - 90, y + rowh - 30), 40, WHITE, outline='#F0D9BD', width=5)
        hz = w['hanzi']; s = 120 if len(hz) <= 2 else 90
        d.text((150, y + (rowh - 30) / 2), hz, font=F('zh', s), fill=RED, anchor='lm')
        hw = d.textlength(hz, font=F('zh', s))
        x = max(150 + hw + 50, 470)
        d.text((x, y + (rowh - 30) / 2 - 34), w['pinyin'], font=F('py', 48), fill=GREY, anchor='lm')
        vi = w['vi']
        while d.textlength(vi, font=F('vib', 52)) > W - 120 - x and len(vi) > 4: vi = vi[:-2]
        d.text((x, y + (rowh - 30) / 2 + 34), vi if vi == w['vi'] else vi.rstrip() + '…', font=F('vib', 52), fill=DARK, anchor='lm')
    return im

def scene_quiz(L):
    im, d = base(L)
    q = L['quiz']
    rrect(d, (180, 330, W - 180, 450), 60, YEL)
    draw_text(d, W / 2, 355, 'QUIZ', 'vib', 70, DARK)
    y = draw_text(d, W / 2, 540, q['hanzi'], 'zh', 200, RED, maxw=880)
    y = draw_text(d, W / 2, y + 10, q.get('question_vi', 'nghĩa là gì?'), 'vib', 70, DARK, maxw=880)
    y += 50
    for j, opt in enumerate(q['options']):
        rrect(d, (140, y, W - 140, y + 140), 45, WHITE, outline=DARK, width=5)
        d.text((200, y + 70), 'ABC'[j], font=F('vib', 70), fill=RED, anchor='lm')
        d.text((300, y + 70), opt, font=F('vib', 60), fill=DARK, anchor='lm')
        y += 175
    draw_text(d, W / 2, y + 40, 'Comment đáp án nhé!', 'vib', 64, RED)
    return im

# ---------------- audio ----------------
def tts(text, kind, out):
    if os.environ.get('HSK_FAKE_TTS'):  # chỉ để thử máy, không dùng thật
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'sine=f=300:d={max(.5, len(text) * .08):.2f}', out], check=True); return 'fake'
    v = ZH_VOICE if kind == 'zh' else ZH_VOICE_SENT if kind == 'zhs' else VI_VOICE
    import time
    for attempt in range(5):
        try:
            import edge_tts
            asyncio.run(edge_tts.Communicate(text, v['voice'], rate=v['rate']).save(out))
            if os.path.getsize(out) > 1000: return 'edge'
        except Exception as e:
            print(f'edge-tts lỗi (lần {attempt + 1}):', str(e)[:120], flush=True)
        time.sleep(2 + attempt * 3)
    if True:
        print('CHUYỂN SANG gTTS cho:', text, flush=True)
        from gtts import gTTS
        gTTS(text, lang='zh-CN' if kind in ('zh', 'zhs') else 'vi', slow=(kind == 'zh')).save(out); return 'gtts'

def read_audio(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).astype(float)
    idx = np.where(np.abs(a) > 0.01)[0]
    a = a[idx[0]:idx[-1] + 1] if len(idx) else a
    return a / max(1e-6, np.max(np.abs(a))) * 0.9

def silence(s): return np.zeros(int(s * SR))

def music(dur):
    t_beat = 60 / 100; mel = [72, 74, 76, 79, 81, 79, 76, 74, 72, 76, 79, 76, 74, 72, 69, 72]
    out = np.zeros(int(round(dur * SR)) + 1); k = 0; t = 0.0
    while t < dur:
        f = 440 * 2 ** ((mel[k % len(mel)] - 69) / 12)
        x = np.arange(int(0.5 * SR)) / SR
        s = np.exp(-x * 6) * (np.sin(2 * np.pi * f * x) + .3 * np.sin(4 * np.pi * f * x)) * 0.05
        if k % 2 == 0:
            fb = 440 * 2 ** (([48, 55, 52, 55][(k // 2) % 4] - 69) / 12)
            s = s + np.exp(-x * 3) * np.sin(2 * np.pi * fb * x) * 0.06
        i = int(t * SR); j = min(len(out), i + len(s)); out[i:j] += s[:j - i]
        k += 1; t += t_beat / 2
    return out

# ---------------- build ----------------
def build(path):
    L = json.load(open(path, encoding='utf-8'))
    name = os.path.splitext(os.path.basename(path))[0]
    work = os.path.join('build', name); os.makedirs(work, exist_ok=True); os.makedirs('out', exist_ok=True)
    n_tts = [0]
    def say(text, kind):
        n_tts[0] += 1; f = os.path.join(work, f'a{n_tts[0]}.mp3'); tts(text, kind, f); return read_audio(f)

    scenes = []  # (image, audio ndarray, min_duration)
    intro_say = L.get('intro_say') or f"HSK {L['level']}, bài {L['lesson']}: {L['topic_vi']}. {L['hook']}"
    scenes.append((scene_intro(L), np.concatenate([silence(.3), say(intro_say, 'vi')]), 3.0))
    for i, w in enumerate(L['words']):
        z = say(w['hanzi'], 'zh')
        a = np.concatenate([silence(.3), z, silence(.5), z, silence(.4), say(w['vi'], 'vi')])
        scenes.append((scene_word(L, i, w), a, 3.5))
        a = np.concatenate([silence(.3), say(w['ex_hanzi'], 'zhs'), silence(.45), say(w['ex_vi'], 'vi')])
        scenes.append((scene_example(L, i, w), a, 3.5))
    a = [silence(.4)]
    for w in L['words']: a += [say(w['hanzi'], 'zh'), silence(.5)]
    scenes.append((scene_review(L), np.concatenate(a), 3.0))
    q = L['quiz']
    scenes.append((scene_quiz(L), np.concatenate([silence(.3), say(q.get('say_vi', 'Câu hỏi nhanh! Bạn chọn đáp án nào? Comment cho mình biết nhé!'), 'vi')]), 4.0))

    durs = [max(m, len(a) / SR + 0.7) for _, a, m in scenes]
    total = sum(durs)
    # video: mỗi cảnh 1 file, cùng thông số, rồi nối
    lst = []
    for k, ((im, _, _), dur) in enumerate(zip(scenes, durs)):
        png = os.path.join(work, f's{k:02d}.png'); im.save(png)
        mp4 = os.path.join(work, f's{k:02d}.mp4'); tmp = mp4 + '.tmp.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', png, '-vf',
                        f'format=yuv420p,loop=-1:1,trim=duration={dur:.3f},fade=t=in:st=0:d=0.18',
                        '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], check=True)
        os.replace(tmp, mp4); lst.append(f"file '{os.path.abspath(mp4)}'")
    open(os.path.join(work, 'list.txt'), 'w').write('\n'.join(lst))
    silent = os.path.join(work, 'video.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(work, 'list.txt'), '-c', 'copy', silent], check=True)
    # audio
    N = int(total * SR) + SR; vox = np.zeros(N); t = 0.0
    for (_, a, _), dur in zip(scenes, durs):
        i = int(t * SR); vox[i:i + len(a)] += a; t += dur
    env = np.where(np.convolve(np.abs(vox) > 0.02, np.ones(int(.3 * SR)), 'same') > 0, 0.35, 1.0)
    mix = vox * 0.95 + music(N / SR)[:N] * env
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.9
    wav = os.path.join(work, 'mix.wav')
    wf = wave.open(wav, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((mix * 32767).astype(np.int16).tobytes()); wf.close()
    out = os.path.join('out', L.get('file', name) + '.mp4'); tmp = out + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    print(f'XONG: {out}  ({total:.1f}s, {n_tts[0]} câu đọc)', flush=True)
    return out

if __name__ == '__main__':
    files = sys.argv[1:]
    if not files:
        raise SystemExit('Cần đường dẫn file bài học .json')
    for f in files: build(f)

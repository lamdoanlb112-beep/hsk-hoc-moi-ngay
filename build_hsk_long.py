# Dựng video bài học HSK DÀI khổ ngang 1920x1080 (5–8 phút) có giọng đọc Trung + Việt.
# Dùng: python build_hsk_long.py lessons/<ngày>/hsklong-hskX-baiYY.json  -> out/<file>.mp4
# Cấu trúc: mở đầu → từng từ (thẻ từ + ví dụ) → hội thoại luyện nghe → ôn tập → 3 câu quiz (có đếm ngược + đáp án) → kết.
import json, os, sys, subprocess, wave, asyncio, time
import numpy as np
from PIL import Image, ImageDraw
import build_hsk as B

W, H, FPS, SR = 1920, 1080, 30, 44100
CREAM, RED, DARK, YEL, GRN, WHITE, GREY = '#FFF4E6', '#D62828', '#1E1E24', '#FFC828', '#2A9D4B', '#FFFFFF', '#7A7068'
V = {
    'zh': ('zh-CN-XiaoxiaoNeural', '-15%'), 'zhs': ('zh-CN-XiaoxiaoNeural', '-8%'),
    'zhB': ('zh-CN-YunxiNeural', '-8%'), 'vi': ('vi-VN-HoaiMyNeural', '+0%'), 'viB': ('vi-VN-NamMinhNeural', '+0%'),
}

def tts(text, kind, out):
    if os.environ.get('HSK_FAKE_TTS'):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'sine=f=300:d={max(.5, len(text) * .07):.2f}', out], check=True); return
    voice, rate = V[kind]
    for attempt in range(5):
        try:
            import edge_tts
            asyncio.run(edge_tts.Communicate(text, voice, rate=rate).save(out))
            if os.path.getsize(out) > 1000: return
        except Exception as e:
            print(f'edge-tts lỗi (lần {attempt + 1}):', str(e)[:120], flush=True)
        time.sleep(2 + attempt * 3)
    print('CHUYỂN SANG gTTS cho:', text, flush=True)
    from gtts import gTTS
    gTTS(text, lang='vi' if kind.startswith('vi') else 'zh-CN').save(out)

# ---------- vẽ ----------
def base(L, section='', prog=None):
    im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im)
    for i in range(12):
        x, y = (i * 397) % W, (i * 263) % H
        d.ellipse((x - 80, y - 80, x + 80, y + 80), fill='#FBE7CF')
    d.rectangle((0, 0, W, 100), fill=RED)
    d.text((40, 50), f"HSK {L['level']} · BÀI {L['lesson']}", font=B.F('vib', 44), fill=WHITE, anchor='lm')
    d.text((W / 2, 50), L['topic_vi'], font=B.F('vib', 40), fill=YEL, anchor='mm')
    d.text((W - 40, 50), section, font=B.F('vib', 36), fill=WHITE, anchor='rm')
    d.rectangle((0, H - 70, W, H), fill=DARK)
    d.text((W / 2, H - 35), 'Mê Tiếng Trung – Đăng ký kênh để học mỗi ngày', font=B.F('vib', 32), fill=YEL, anchor='mm')
    if prog is not None:
        bw = 1400; x0 = (W - bw) / 2; y0 = H - 100
        d.rounded_rectangle((x0, y0, x0 + bw, y0 + 14), 7, fill='#EAD8C0')
        d.rounded_rectangle((x0, y0, x0 + bw * prog, y0 + 14), 7, fill=RED)
    return im, d

def scene_intro(L):
    im, d = base(L, 'BÀI HỌC ĐẦY ĐỦ'); n = len(L['words'])
    d.rounded_rectangle((W / 2 - 330, 160, W / 2 + 330, 240), 40, fill=YEL)
    d.text((W / 2, 200), L.get('badge', f'{n} từ mới · hội thoại · quiz'), font=B.F('vib', 40), fill=DARK, anchor='mm')
    y = B.draw_text(d, W / 2, 280, L['topic_zh'], 'zh', 200, RED, maxw=1600)
    y = B.draw_text(d, W / 2, y + 10, L['topic_vi'], 'vib', 84, DARK, maxw=1600)
    B.draw_text(d, W / 2, y + 40, L['hook'], 'vi', 50, GREY, maxw=1500)
    return im

def scene_overview(L):
    im, d = base(L, 'HÔM NAY HỌC')
    d.text((W / 2, 170), 'Hôm nay bạn sẽ học', font=B.F('vib', 60), fill=RED, anchor='mm')
    ws = L['words']; cols = 2 if len(ws) > 5 else 1; rows = (len(ws) + cols - 1) // cols
    cw = 760 if cols == 2 else 1000; x0 = (W - cols * cw - (cols - 1) * 40) / 2; rh = min(130, int(700 / rows))
    for k, w in enumerate(ws):
        c, r = k // rows, k % rows; x = x0 + c * (cw + 40); y = 240 + r * rh
        d.rounded_rectangle((x, y, x + cw, y + rh - 20), 30, fill=WHITE, outline='#F0D9BD', width=4)
        cy = y + (rh - 20) / 2
        d.text((x + 40, cy), f'{k + 1}', font=B.F('vib', 40), fill=GREY, anchor='lm')
        d.text((x + 100, cy), w['hanzi'], font=B.F('zh', 64), fill=RED, anchor='lm')
        vi = w['vi']
        while d.textlength(vi, font=B.F('vib', 42)) > cw - 400 and len(vi) > 4: vi = vi[:-2]
        d.text((x + cw - 40, cy), vi if vi == w['vi'] else vi.rstrip() + '…', font=B.F('vib', 42), fill=DARK, anchor='rm')
    return im

def scene_word(L, i, w):
    n = len(L['words']); im, d = base(L, f'TỪ {i + 1}/{n}', (i + 0.5) / n)
    d.rounded_rectangle((100, 150, 900, 900), 50, fill=WHITE, outline='#F0D9BD', width=6)
    hz = w['hanzi']; size = 300 if len(hz) <= 2 else (220 if len(hz) == 3 else 160)
    y = B.draw_text(d, 500, 280 if len(hz) <= 2 else 330, hz, 'zh', size, DARK, maxw=740, lh=1.15)
    B.draw_text(d, 500, y + 40, w['pinyin'], 'py', 84, RED, maxw=740)
    y = B.draw_text(d, 1400, 230, 'Nghĩa', 'vib', 40, GREY)
    y = B.draw_text(d, 1400, y + 10, w['vi'], 'vib', 80, DARK, maxw=850)
    if w.get('hanviet'):
        y = B.draw_text(d, 1400, y + 20, 'Hán Việt: ' + w['hanviet'], 'vi', 44, GREY, maxw=850)
    if w.get('tip'):
        d.rounded_rectangle((990, y + 50, 1810, y + 330), 40, fill='#FFF0C2')
        yy = B.draw_text(d, 1400, y + 80, 'Mẹo nhớ', 'vib', 42, RED)
        B.draw_text(d, 1400, yy + 10, w['tip'], 'vi', 44, DARK, maxw=740)
    return im

def scene_example(L, i, w):
    n = len(L['words']); im, d = base(L, f'TỪ {i + 1}/{n} · VÍ DỤ', (i + 1) / n)
    d.rounded_rectangle((460, 140, W - 460, 250), 50, fill=WHITE, outline='#F0D9BD', width=5)
    B.draw_text(d, W / 2, 165, f"{w['hanzi']}  ·  {w['pinyin']}  =  {w['vi']}", 'vib', 52, DARK, maxw=960)
    d.rounded_rectangle((140, 300, W - 140, 890), 56, fill=DARK)
    nz = len(w['ex_hanzi']); zs = 120 if nz <= 10 else max(70, int(1500 / nz))
    y = B.draw_text(d, W / 2, 380, w['ex_hanzi'], 'zh', zs, YEL, maxw=1520, lh=1.3)
    y = B.draw_text(d, W / 2, y + 30, w['ex_pinyin'], 'py', 52, '#FFB4A8', maxw=1500)
    B.draw_text(d, W / 2, y + 40, w['ex_vi'], 'vi', 56, WHITE, maxw=1500)
    return im

def scene_dialogue_title(L):
    im, d = base(L, 'LUYỆN NGHE')
    d.rounded_rectangle((W / 2 - 300, 260, W / 2 + 300, 350), 45, fill=YEL)
    d.text((W / 2, 305), 'Luyện nghe hội thoại', font=B.F('vib', 48), fill=DARK, anchor='mm')
    B.draw_text(d, W / 2, 430, L.get('dialogue_title_zh', '对话'), 'zh', 140, RED, maxw=1600)
    B.draw_text(d, W / 2, 660, L.get('dialogue_title_vi', 'Nghe và đoán nghĩa trước khi xem phụ đề nhé!'), 'vib', 54, DARK, maxw=1500)
    return im

def zh_lines(d, y, text, maxw, big=96):
    """1 dòng nếu vừa, không thì 2 dòng cân nhau, cắt sau dấu câu gần giữa (không để dấu câu đứng đầu dòng)."""
    n = len(text)
    if n * 80 <= maxw:
        return B.draw_text(d, W / 2, y, text, 'zh', min(big, int(maxw / n)), DARK, maxw=maxw + 400, lh=1.3)
    mid = n / 2; cut = None
    for k, ch in enumerate(text):
        if ch in '，。？！、；：…' and 0 < k + 1 < n and (cut is None or abs(k + 1 - mid) < abs(cut - mid)): cut = k + 1
    if cut is None or abs(cut - mid) > n * 0.3: cut = int(round(mid))
    while cut < n and text[cut] in '，。？！、；：…”）': cut += 1
    lines = [text[:cut], text[cut:]] if cut < n else [text]
    zs = min(84, int(maxw / max(len(l) for l in lines)))
    for l in lines:
        y = B.draw_text(d, W / 2, y, l, 'zh', zs, DARK, maxw=maxw + 400, lh=1.3)
    return y

def scene_dline(L, k, ln):
    im, d = base(L, f"HỘI THOẠI {k + 1}/{len(L['dialogue'])}")
    A = ln['who'] == 'A'; col = '#FF7A90' if A else '#5AB4FF'
    names = {'A': ('小美', 'Tiểu Mỹ'), 'B': ('阿明', 'A Minh')}
    for who, cx in (('A', 210), ('B', W - 210)):
        on = who == ln['who']; c = ('#FF7A90' if who == 'A' else '#5AB4FF') if on else '#D8CFC4'
        d.ellipse((cx - 110, 390, cx + 110, 610), fill=c)
        d.text((cx, 495), names[who][0], font=B.F('zh', 72), fill=WHITE, anchor='mm')
        d.text((cx, 650), names[who][1], font=B.F('vib', 36), fill=DARK if on else GREY, anchor='mm')
    d.rounded_rectangle((400, 170, W - 400, 900), 50, fill=WHITE, outline=col, width=8)
    y = zh_lines(d, 290, ln['zh'], 1040)
    y = B.draw_text(d, W / 2, y + 25, ln['pinyin'], 'py', 46, RED, maxw=1040)
    d.line((700, y + 25, W - 700, y + 25), fill='#E8DCCB', width=3)
    B.draw_text(d, W / 2, y + 55, ln['vi'], 'vib', 50, DARK, maxw=1040)
    return im

def scene_review(L, hi=None):
    im, d = base(L, 'ÔN TẬP')
    d.text((W / 2, 160), 'Ôn nhanh – đọc to theo nhé!', font=B.F('vib', 56), fill=RED, anchor='mm')
    ws = L['words']; cols = 2 if len(ws) > 5 else 1; rows = (len(ws) + cols - 1) // cols
    cw = 820 if cols == 2 else 1100; x0 = (W - cols * cw - (cols - 1) * 40) / 2; rh = min(140, int(720 / rows))
    for k, w in enumerate(ws):
        c, r = k // rows, k % rows; x = x0 + c * (cw + 40); y = 220 + r * rh; on = k == hi
        d.rounded_rectangle((x, y, x + cw, y + rh - 20), 30, fill=RED if on else WHITE, outline='#F0D9BD', width=4)
        cy = y + (rh - 20) / 2
        d.text((x + 40, cy), w['hanzi'], font=B.F('zh', 66), fill=WHITE if on else RED, anchor='lm')
        hw = d.textlength(w['hanzi'], font=B.F('zh', 66)); px = max(x + 40 + hw + 40, x + 260)
        d.text((px, cy - 22), w['pinyin'], font=B.F('py', 36), fill=YEL if on else GREY, anchor='lm')
        vi = w['vi']
        while d.textlength(vi, font=B.F('vib', 38)) > x + cw - 30 - px and len(vi) > 4: vi = vi[:-2]
        d.text((px, cy + 24), vi if vi == w['vi'] else vi.rstrip() + '…', font=B.F('vib', 38), fill=WHITE if on else DARK, anchor='lm')
    return im

def scene_quiz(L, j, q, reveal):
    im, d = base(L, f"QUIZ {j + 1}/{len(L['quiz'])}")
    d.rounded_rectangle((W / 2 - 140, 140, W / 2 + 140, 220), 40, fill=YEL)
    d.text((W / 2, 180), f'QUIZ {j + 1}', font=B.F('vib', 46), fill=DARK, anchor='mm')
    y = B.draw_text(d, W / 2, 240, q['hanzi'], 'zh', 130 if len(q['hanzi']) <= 4 else 96, RED, maxw=1600)
    y = B.draw_text(d, W / 2, y + 12, q.get('question_vi', 'nghĩa là gì?'), 'vib', 50, DARK, maxw=1500)
    ow = 1100; x0 = (W - ow) / 2; y += 30
    for k, opt in enumerate(q['options']):
        ok = reveal and k == q['answer']
        d.rounded_rectangle((x0, y, x0 + ow, y + 100), 34, fill=GRN if ok else WHITE, outline=GRN if ok else DARK, width=5)
        d.text((x0 + 50, y + 50), 'ABC'[k], font=B.F('vib', 54), fill=WHITE if ok else RED, anchor='lm')
        d.text((x0 + 130, y + 50), opt, font=B.F('vib', 46), fill=WHITE if ok else DARK, anchor='lm')
        y += 120
    y -= 150
    if not reveal:
        d.text((W / 2, y + 205), 'Dừng video 3 giây và chọn đáp án!', font=B.F('vib', 46), fill=GREY, anchor='mm')
    else:
        d.text((W / 2, y + 205), f"Đáp án: {'ABC'[q['answer']]}. {q['options'][q['answer']]}", font=B.F('vib', 52), fill=GRN, anchor='mm')
    return im

def scene_outro(L):
    im, d = base(L, 'HẸN GẶP LẠI')
    B.draw_text(d, W / 2, 230, '你学会了吗？', 'zh', 130, RED, maxw=1600)
    B.draw_text(d, W / 2, 430, L.get('outro_question_vi', 'Bạn nhớ được bao nhiêu từ? Comment số từ bạn nhớ nhé!'), 'vib', 58, DARK, maxw=1500)
    d.rounded_rectangle((W / 2 - 420, 640, W / 2 + 420, 740), 50, fill=RED)
    d.text((W / 2, 690), 'Đăng ký kênh để học bài tiếp theo', font=B.F('vib', 46), fill=WHITE, anchor='mm')
    return im

# ---------- dựng ----------
def build(path):
    L = json.load(open(path, encoding='utf-8'))
    name = os.path.splitext(os.path.basename(path))[0]
    work = os.path.join('build', name); os.makedirs(work, exist_ok=True); os.makedirs('out', exist_ok=True)
    cnt = [0]
    def say(text, kind):
        cnt[0] += 1; f = os.path.join(work, f'a{cnt[0]}.mp3'); tts(text, kind, f); return B.read_audio(f)
    sil = B.silence
    S = []  # (ảnh, âm thanh, thời lượng tối thiểu)
    intro = L.get('intro_say') or f"HSK {L['level']}, bài {L['lesson']}: {L['topic_vi']}. {L['hook']}"
    S.append((scene_intro(L), np.concatenate([sil(.4), say(intro, 'vi')]), 4.0))
    S.append((scene_overview(L), np.concatenate([sil(.3), say(f"Hôm nay chúng ta học {len(L['words'])} từ mới, một đoạn hội thoại và làm quiz cuối bài. Bắt đầu nhé!", 'vi')]), 4.0))
    for i, w in enumerate(L['words']):
        z = say(w['hanzi'], 'zh')
        a = [sil(.3), z, sil(.6), z, sil(.5), say(w['vi'], 'vi')]
        if w.get('tip'): a += [sil(.4), say(w['tip'], 'vi')]
        a += [sil(.6), z]
        S.append((scene_word(L, i, w), np.concatenate(a), 4.0))
        a = [sil(.3), say(w['ex_hanzi'], 'zhs'), sil(.5), say(w['ex_vi'], 'vi'), sil(.6), say(w['ex_hanzi'], 'zhs')]
        S.append((scene_example(L, i, w), np.concatenate(a), 4.0))
    if L.get('dialogue'):
        S.append((scene_dialogue_title(L), np.concatenate([sil(.3), say(L.get('dialogue_say_vi', 'Bây giờ cùng nghe một đoạn hội thoại dùng các từ vừa học nhé!'), 'vi')]), 3.5))
        for k, ln in enumerate(L['dialogue']):
            zk, vk = ('zhs', 'vi') if ln['who'] == 'A' else ('zhB', 'viB')
            a = np.concatenate([sil(.3), say(ln['zh'], zk), sil(.5), say(ln['vi'], vk)])
            S.append((scene_dline(L, k, ln), a, 3.0))
    S.append((scene_review(L), np.concatenate([sil(.3), say('Ôn tập nhanh. Đọc to theo mình nhé!', 'vi')]), 2.5))
    for k, w in enumerate(L['words']):
        S.append((scene_review(L, k), np.concatenate([sil(.2), say(w['hanzi'], 'zh'), sil(1.4)]), 2.2))
    for j, q in enumerate(L.get('quiz', [])):
        S.append((scene_quiz(L, j, q, False), np.concatenate([sil(.3), say(q.get('say_vi', f"Câu {j + 1}. {q['hanzi']} nghĩa là gì?"), 'vi'), sil(3.2)]), 5.0))
        S.append((scene_quiz(L, j, q, True), np.concatenate([sil(.2), say(f"Đáp án là {q['options'][q['answer']]}.", 'vi')]), 2.8))
    S.append((scene_outro(L), np.concatenate([sil(.3), say(L.get('outro_say_vi', 'Bài học hôm nay đến đây là hết. Bạn nhớ được bao nhiêu từ? Comment cho mình biết và đăng ký kênh để học bài tiếp theo nhé!'), 'vi')]), 5.0))

    durs = [max(m, len(a) / SR + 0.5) for _, a, m in S]
    total = sum(durs); lst = []
    for k, ((im, _, _), dur) in enumerate(zip(S, durs)):
        png = os.path.join(work, f's{k:03d}.png'); im.save(png)
        mp4 = os.path.join(work, f's{k:03d}.mp4'); tmp = mp4 + '.tmp.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', png, '-vf',
                        f'format=yuv420p,loop=-1:1,trim=duration={dur:.3f},fade=t=in:st=0:d=0.15',
                        '-c:v', 'libx264', '-crf', '22', '-preset', 'veryfast', '-tune', 'stillimage', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], check=True)
        os.replace(tmp, mp4); lst.append(f"file '{os.path.abspath(mp4)}'")
    open(os.path.join(work, 'list.txt'), 'w').write('\n'.join(lst))
    silent = os.path.join(work, 'video.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(work, 'list.txt'), '-c', 'copy', silent], check=True)
    N = int(total * SR) + SR; vox = np.zeros(N); t = 0.0
    for (_, a, _), dur in zip(S, durs):
        i = int(t * SR); vox[i:i + len(a)] += a; t += dur
    env = np.where(np.convolve(np.abs(vox) > 0.02, np.ones(int(.4 * SR)), 'same') > 0, 0.25, 0.8)
    mix = vox * 0.95 + B.music(N / SR)[:N] * env * 0.8
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.9
    wav = os.path.join(work, 'mix.wav')
    wf = wave.open(wav, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((mix * 32767).astype(np.int16).tobytes()); wf.close()
    out = os.path.join('out', L.get('file', name) + '.mp4'); tmp = out + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    print(f'XONG: {out}  ({total:.1f}s, {cnt[0]} câu đọc)', flush=True)
    return out

if __name__ == '__main__':
    if len(sys.argv) < 2: raise SystemExit('Cần file bài học dài .json')
    for f in sys.argv[1:]: build(f)

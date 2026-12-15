# Dựng video Shorts HỌC TIẾNG ANH dọc 1080x1920, giọng đọc tiếng Anh + tiếng Việt.
# Dùng: python build_en.py lessons-en/<ngày>/en-bai01.json  -> out/<file>.mp4
# Bài: {"lesson", "file", "topic_en", "topic_vi", "badge", "hook", "words":[{"en","ipa","vi","tip","ex_en","ex_vi"}], "quiz":{"en","question_vi","options","say_vi"}, "caption"}
import json, os, sys, subprocess, wave, asyncio, time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import build_hsk as B

W, H, FPS, SR = 1080, 1920, 30, 44100
BG, BLUE, NAVY, YEL, CORAL, WHITE, GREY, LIGHT = '#F1F6FF', '#1F5EFF', '#0E1B3D', '#FFC83D', '#FF6B5A', '#FFFFFF', '#6B7489', '#DCE7FF'
VOICES = {'en': ('en-US-AriaNeural', '-12%'), 'ens': ('en-US-AriaNeural', '-5%'), 'vi': ('vi-VN-HoaiMyNeural', '+0%')}
HERE = os.path.dirname(os.path.abspath(__file__))
_ipa = {}
def IPA(size):
    if size not in _ipa:
        for p in [os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
            if os.path.exists(p): _ipa[size] = ImageFont.truetype(p, size); break
        else: _ipa[size] = B.F('vib', size)
    return _ipa[size]

def T(d, y, text, size, fill, bold=True, maxw=920, lh=1.22):
    return B.draw_text(d, W / 2, y, text, 'vib' if bold else 'vi', size, fill, maxw=maxw, lh=lh)

def tts(text, kind, out):
    if os.environ.get('HSK_FAKE_TTS'):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'sine=f=300:d={max(.5, len(text) * .06):.2f}', out], check=True); return
    voice, rate = VOICES[kind]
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
    gTTS(text, lang='vi' if kind == 'vi' else 'en').save(out)

def base(L, idx=None, total=None):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    for i in range(12):
        x, y = (i * 311) % W, (i * 547) % H
        d.rounded_rectangle((x - 70, y - 70, x + 70, y + 70), 36, fill='#E4EDFF')
    d.rectangle((0, 0, W, 170), fill=BLUE)
    T(d, 50, f"ENGLISH · BÀI {L['lesson']}", 64, WHITE)
    d.rectangle((0, H - 150, W, H), fill=NAVY)
    T(d, H - 112, 'Follow để học mỗi ngày', 46, YEL)
    if idx is not None:
        bw = 760; x0 = (W - bw) / 2; y0 = H - 215
        B.rrect(d, (x0, y0, x0 + bw, y0 + 22), 11, LIGHT)
        B.rrect(d, (x0, y0, x0 + bw * idx / total, y0 + 22), 11, BLUE)
    return im, d

def scene_intro(L):
    im, d = base(L)
    B.rrect(d, (160, 420, W - 160, 530), 55, YEL)
    T(d, 442, L.get('badge', f"{len(L['words'])} từ · 1 phút"), 54, NAVY)
    y = T(d, 640, L['topic_en'], 130, BLUE, maxw=960, lh=1.1)
    y = T(d, y + 20, L['topic_vi'], 84, NAVY)
    T(d, y + 60, L['hook'], 56, GREY, bold=False, maxw=880)
    return im

def scene_word(L, i, w):
    n = len(L['words']); im, d = base(L, i + 0.5, n)
    T(d, 230, f"{i + 1}/{n}", 54, GREY)
    B.rrect(d, (90, 340, W - 90, 1330), 60, WHITE, outline='#D3E0FF', width=6)
    size = 180 if len(w['en']) <= 7 else (140 if len(w['en']) <= 11 else 104)
    y = T(d, 520, w['en'], size, NAVY, maxw=860, lh=1.1)
    if w.get('ipa'):
        f = IPA(64); tw = d.textlength(w['ipa'], font=f)
        d.text(((W - tw) / 2, y + 30), w['ipa'], font=f, fill=CORAL); y += 30 + 64 * 1.3
    T(d, y + 50, w['vi'], 84, BLUE, maxw=820)
    if w.get('tip'):
        B.rrect(d, (120, 1400, W - 120, 1660), 40, '#FFF3CC')
        T(d, 1430, 'Mẹo nhớ', 44, CORAL)
        T(d, 1500, w['tip'], 46, NAVY, bold=False, maxw=780)
    return im

def scene_example(L, i, w):
    n = len(L['words']); im, d = base(L, i + 1, n)
    T(d, 230, f"{i + 1}/{n} · Ví dụ", 54, GREY)
    B.rrect(d, (90, 340, W - 90, 560), 50, WHITE, outline='#D3E0FF', width=6)
    T(d, 385, f"{w['en']}  =  {w['vi']}", 66, NAVY, maxw=820)
    B.rrect(d, (90, 640, W - 90, 1340), 60, NAVY)
    n2 = len(w['ex_en']); zs = 92 if n2 <= 22 else (76 if n2 <= 36 else 64)
    y = T(d, 760, w['ex_en'], zs, YEL, maxw=840, lh=1.25)
    T(d, y + 50, w['ex_vi'], 58, WHITE, bold=False, maxw=820)
    return im

def scene_review(L):
    n = len(L['words']); im, d = base(L, n, n)
    T(d, 240, 'Ôn nhanh!', 90, BLUE)
    top = 420; rowh = min(220, int(1250 / n))
    for i, w in enumerate(L['words']):
        y = top + i * rowh
        B.rrect(d, (90, y, W - 90, y + rowh - 30), 40, WHITE, outline='#D3E0FF', width=5)
        cy = y + (rowh - 30) / 2
        d.text((140, cy - 30), w['en'], font=B.F('vib', 60), fill=BLUE, anchor='lm')
        d.text((140, cy + 38), w['vi'], font=B.F('vi', 46), fill=NAVY, anchor='lm')
    return im

def scene_quiz(L):
    im, d = base(L); q = L['quiz']
    B.rrect(d, (180, 330, W - 180, 450), 60, YEL)
    T(d, 355, 'QUIZ', 70, NAVY)
    y = T(d, 540, q['en'], 120 if len(q['en']) <= 10 else 84, BLUE, maxw=900)
    y = T(d, y + 10, q.get('question_vi', 'nghĩa là gì?'), 66, NAVY, maxw=880) + 50
    for j, opt in enumerate(q['options']):
        B.rrect(d, (140, y, W - 140, y + 140), 45, WHITE, outline=NAVY, width=5)
        d.text((200, y + 70), 'ABC'[j], font=B.F('vib', 70), fill=CORAL, anchor='lm')
        d.text((300, y + 70), opt, font=B.F('vib', 56), fill=NAVY, anchor='lm')
        y += 175
    T(d, y + 40, 'Comment đáp án nhé!', 64, CORAL)
    return im

def build(path):
    L = json.load(open(path, encoding='utf-8'))
    name = os.path.splitext(os.path.basename(path))[0]
    work = os.path.join('build', name); os.makedirs(work, exist_ok=True); os.makedirs('out', exist_ok=True)
    cnt = [0]
    def say(text, kind):
        cnt[0] += 1; f = os.path.join(work, f'a{cnt[0]}.mp3'); tts(text, kind, f); return B.read_audio(f)
    sil = B.silence; S = []
    S.append((scene_intro(L), np.concatenate([sil(.3), say(L.get('intro_say') or f"Bài {L['lesson']}: {L['topic_vi']}. {L['hook']}", 'vi')]), 3.0))
    for i, w in enumerate(L['words']):
        z = say(w['en'], 'en')
        S.append((scene_word(L, i, w), np.concatenate([sil(.3), z, sil(.5), z, sil(.4), say(w['vi'], 'vi')]), 3.5))
        S.append((scene_example(L, i, w), np.concatenate([sil(.3), say(w['ex_en'], 'ens'), sil(.45), say(w['ex_vi'], 'vi')]), 3.5))
    a = [sil(.4)]
    for w in L['words']: a += [say(w['en'], 'en'), sil(.5)]
    S.append((scene_review(L), np.concatenate(a), 3.0))
    q = L['quiz']
    S.append((scene_quiz(L), np.concatenate([sil(.3), say(q.get('say_vi', 'Câu hỏi nhanh! Bạn chọn đáp án nào? Comment cho mình biết nhé!'), 'vi')]), 4.0))
    durs = [max(m, len(a) / SR + 0.7) for _, a, m in S]; total = sum(durs); lst = []
    for k, ((im, _, _), dur) in enumerate(zip(S, durs)):
        png = os.path.join(work, f's{k:02d}.png'); im.save(png)
        mp4 = os.path.join(work, f's{k:02d}.mp4'); tmp = mp4 + '.tmp.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', png, '-vf',
                        f'format=yuv420p,loop=-1:1,trim=duration={dur:.3f},fade=t=in:st=0:d=0.18',
                        '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], check=True)
        os.replace(tmp, mp4); lst.append(f"file '{os.path.abspath(mp4)}'")
    open(os.path.join(work, 'list.txt'), 'w').write('\n'.join(lst))
    silent = os.path.join(work, 'video.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(work, 'list.txt'), '-c', 'copy', silent], check=True)
    N = int(total * SR) + SR; vox = np.zeros(N); t = 0.0
    for (_, a, _), dur in zip(S, durs):
        i = int(t * SR); vox[i:i + len(a)] += a; t += dur
    env = np.where(np.convolve(np.abs(vox) > 0.02, np.ones(int(.3 * SR)), 'same') > 0, 0.35, 1.0)
    mix = vox * 0.95 + B.music(N / SR)[:N] * env
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.9
    wav = os.path.join(work, 'mix.wav')
    wf = wave.open(wav, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((mix * 32767).astype(np.int16).tobytes()); wf.close()
    out = os.path.join('out', L.get('file', name) + '.mp4'); tmp = out + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    print(f'XONG: {out}  ({total:.1f}s, {cnt[0]} câu đọc)', flush=True)
    return out

if __name__ == '__main__':
    if len(sys.argv) < 2: raise SystemExit('Cần file bài .json')
    for f in sys.argv[1:]: build(f)

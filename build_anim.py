# Dựng video bài học có NHÂN VẬT HOẠT HÌNH (yêu cầu người dùng 17/12/2026: video dạy tiếng Trung/Anh
# bắt buộc dùng hình ảnh động vật hoạt hình).
#  - Mèo Mướp (mèo cam, góc trái): cô giáo, nói phần tiếng Việt.
#  - Chuột Tí (chuột xám, góc phải): đọc tiếng Trung / tiếng Anh.
#  Nhân vật nhép miệng theo giọng đọc, chớp mắt, nhún nhảy; cảnh mới trượt vào từ bên phải.
# Dùng: python build_anim.py lessons/<ngày>/hsk1-baiXX.json | lessons-en/<ngày>/en-baiXX.json  -> out/<file>.mp4
import json, os, sys, subprocess, wave, math
import numpy as np
from PIL import Image
import build_hsk as B
import dongvat

W, H, FPS, SR = 1080, 1920, 30, 44100
SPR = 300                       # cỡ nhân vật (px chiều rộng)
FOOT = H - 150                  # mép trên băng chân trang
SPEAKER = {'vi': 'meo', 'zh': 'chuot', 'zhs': 'chuot', 'en': 'chuot', 'ens': 'chuot'}

def lesson_kind(L):
    return 'zh' if 'hanzi' in L['words'][0] else 'en'

def build(path):
    L = json.load(open(path, encoding='utf-8'))
    kind = lesson_kind(L)
    if kind == 'zh':
        M = B; tts = B.tts; key, ex = 'hanzi', 'ex_hanzi'; big, sent = 'zh', 'zhs'
        intro = L.get('intro_say') or f"HSK {L['level']}, bài {L['lesson']}: {L['topic_vi']}. {L['hook']}"
    else:
        import build_en as M
        tts = M.tts; key, ex = 'en', 'ex_en'; big, sent = 'en', 'ens'
        intro = L.get('intro_say') or f"Bài {L['lesson']}: {L['topic_vi']}. {L['hook']}"
    name = os.path.splitext(os.path.basename(path))[0]
    work = os.path.join('build', name); os.makedirs(work, exist_ok=True); os.makedirs('out', exist_ok=True)
    cnt = [0]
    def say(text, k):
        cnt[0] += 1; f = os.path.join(work, f'a{cnt[0]}.mp3'); tts(text, k, f)
        return (B.read_audio(f), SPEAKER[k])
    def sil(s): return (B.silence(s), None)

    # Mỗi cảnh: (ảnh nền, [(âm thanh, người nói)], thời lượng tối thiểu, tư thế khi im lặng)
    S = [(M.scene_intro(L), [sil(.3), say(intro, 'vi')], 3.0, 'idle')]
    for i, w in enumerate(L['words']):
        z = say(w[key], big)
        S.append((M.scene_word(L, i, w), [sil(.3), z, sil(.5), z, sil(.4), say(w['vi'], 'vi')], 3.5, 'idle'))
        S.append((M.scene_example(L, i, w), [sil(.3), say(w[ex], sent), sil(.45), say(w['ex_vi'], 'vi')], 3.5, 'idle'))
    a = [sil(.4)]
    for w in L['words']: a += [say(w[key], big), sil(.5)]
    S.append((M.scene_review(L), a, 3.0, 'happy'))
    q = L['quiz']
    S.append((M.scene_quiz(L), [sil(.3), say(q.get('say_vi', 'Câu hỏi nhanh! Bạn chọn đáp án nào? Comment cho mình biết nhé!'), 'vi')], 4.0, 'happy'))

    # Âm thanh từng cảnh + dòng thời gian "ai đang nói"
    def stage(im):
        """Thu nhỏ bảng bài học lên trên, chừa 'sân khấu' phía dưới cho Mèo và Chuột đứng."""
        im = im.convert('RGB'); top, bot, stage_top = 170, FOOT, FOOT - 300
        bg = im.getpixel((6, top + 6))
        out = im.copy()
        out.paste(bg, (0, top, W, bot))
        h2 = stage_top - top - 10; k = h2 / (bot - top); w2 = int(W * k)
        board = im.crop((0, top, W, bot)).resize((w2, h2), Image.LANCZOS)
        out.paste(board, ((W - w2) // 2, top + 6))
        from PIL import ImageDraw
        d = ImageDraw.Draw(out)
        d.rounded_rectangle((-40, stage_top + 150, W + 40, bot + 80), 80, fill='#BFE3A6')
        d.rounded_rectangle((-40, stage_top + 172, W + 40, bot + 80), 80, fill='#A6D68A')
        out.paste(im.crop((0, bot, W, H)), (0, bot))  # giữ nguyên băng chân trang
        for gx in range(30, W, 90):
            d.polygon([(gx, stage_top + 176), (gx + 10, stage_top + 150), (gx + 20, stage_top + 176)], fill='#8CC870')
        return out

    scenes = []
    for im, parts, mn, rest in S:
        im = stage(im)
        audio = np.concatenate([p for p, _ in parts])
        who = np.empty(len(audio), dtype=object); i = 0
        for p, spk in parts: who[i:i + len(p)] = spk; i += len(p)
        dur = max(mn, len(audio) / SR + 0.7)
        scenes.append(dict(im=im.convert('RGB'), audio=audio, who=who, dur=dur, rest=rest))
    total = sum(s['dur'] for s in scenes)

    sp = dongvat.make_sprites(SPR)
    sh = sp['meo']['idle'].size[1]
    pos = {'meo': (150, FOOT - sh - 6), 'chuot': (W - SPR - 150, FOOT - sh - 6)}

    def pose_at(sc, char, t, gt):
        n = int(t * SR); win = int(0.06 * SR)
        a, b = max(0, n - win), min(len(sc['audio']), n + win)
        talking = False
        if b > a:
            seg = sc['audio'][a:b]; owners = sc['who'][a:b]
            mine = np.array([o == char for o in owners])
            if mine.any() and np.abs(seg[mine]).max() > 0.03: talking = True
        if talking: return ('talk' if int(gt * 9) % 2 == 0 else 'idle'), True
        phase = (gt + (0.0 if char == 'meo' else 1.3)) % 3.2
        if phase < 0.13: return 'blink', False
        return sc['rest'], False

    out = os.path.join('out', L.get('file', name) + '.mp4')
    silent = os.path.join(work, 'video.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
                           '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    gt = 0.0; prev = None
    for sc in scenes:
        nfr = int(round(sc['dur'] * FPS))
        for f in range(nfr):
            t = f / FPS
            if prev is not None and t < 0.35:                 # cảnh mới trượt vào
                k = t / 0.35; k = 1 - (1 - k) ** 3; off = int(W * (1 - k))
                fr = prev.copy(); fr.paste(sc['im'].crop((0, 0, W - off, H)), (off, 0))
            else:
                fr = sc['im'].copy()
            fr = fr.convert('RGBA')
            for char in ('meo', 'chuot'):
                p, talk = pose_at(sc, char, t, gt)
                amp = 14 if talk else 6
                bob = int(amp * abs(math.sin(2 * math.pi * (1.6 if talk else 0.8) * gt + (0 if char == 'meo' else 1.0))))
                x, y = pos[char]
                fr.alpha_composite(sp[char][p], (x, y - bob))
            ff.stdin.write(fr.convert('RGB').tobytes())
            gt += 1 / FPS
        prev = sc['im']
    ff.stdin.close()
    if ff.wait() != 0: raise SystemExit('ffmpeg lỗi khi dựng hình')

    N = int(total * SR) + SR; vox = np.zeros(N); t = 0.0
    for sc in scenes:
        i = int(round(t * SR)); vox[i:i + len(sc['audio'])] += sc['audio']; t += round(sc['dur'] * FPS) / FPS
    env = np.where(np.convolve(np.abs(vox) > 0.02, np.ones(int(.3 * SR)), 'same') > 0, 0.35, 1.0)
    mus = B.music(N / SR); mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
    mix = vox * 0.95 + mus * env
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.9
    wav = os.path.join(work, 'mix.wav')
    wf = wave.open(wav, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((mix * 32767).astype(np.int16).tobytes()); wf.close()
    tmp = out + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    print(f'XONG (hoạt hình): {out}  ({total:.1f}s, {cnt[0]} câu đọc)', flush=True)
    return out

if __name__ == '__main__':
    if len(sys.argv) < 2: raise SystemExit('Cần file bài .json')
    for f in sys.argv[1:]: build(f)

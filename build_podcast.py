# Dựng podcast tiếng Trung – Việt khổ ngang 1920x1080: chỉ có giọng đọc tiếng Trung, lời dịch tiếng Việt hiện trên màn hình (không đọc).
# Dùng: python build_podcast.py lessons/<ngày>/podcast-tapNN.json  -> out/<file>.mp4
import json, os, sys, subprocess, wave, asyncio, time, math
import numpy as np
from PIL import Image, ImageDraw
import build_hsk as B   # dùng chung font, vẽ chữ, nhạc nền

W, H, FPS, SR = 1920, 1080, 30, 44100
BG1, BG2 = '#14161F', '#1E2230'
RED, YEL, WHITE, GREY, CREAM = '#E63946', '#FFC828', '#FFFFFF', '#9AA3B5', '#FFF4E6'
HOSTS = {
    'A': dict(name_zh='小美', name_vi='Tiểu Mỹ', color='#FF7A90', zh='zh-CN-XiaoxiaoNeural', vi='vi-VN-HoaiMyNeural', zh_rate='-10%'),
    'B': dict(name_zh='阿明', name_vi='A Minh', color='#5AB4FF', zh='zh-CN-YunxiNeural', vi='vi-VN-NamMinhNeural', zh_rate='-10%'),
}
NARR_VI = 'vi-VN-HoaiMyNeural'

def tts(text, voice, rate, out):
    if os.environ.get('HSK_FAKE_TTS'):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'sine=f=300:d={max(.5, len(text) * .07):.2f}', out], check=True); return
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
    gTTS(text, lang='vi' if voice.startswith('vi') else 'zh-CN').save(out)

# ---------- vẽ ----------
def background(P):
    im = Image.new('RGB', (W, H), BG1); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip((20, 22, 31), (34, 30, 48))))
    # băng trên
    d.rectangle((0, 0, W, 110), fill='#0E1017')
    d.rounded_rectangle((40, 28, 250, 82), 27, fill=RED)
    d.text((145, 55), 'PODCAST', font=B.F('vib', 34), fill=WHITE, anchor='mm')
    d.text((280, 55), f"Tập {P['episode']} · {P['title_vi']}", font=B.F('vib', 40), fill=WHITE, anchor='lm')
    d.text((W - 40, 55), P.get('level', ''), font=B.F('vib', 34), fill=YEL, anchor='rm')
    return im

def avatar(d, cx, cy, r, host, active):
    if active:
        for k in range(3):
            d.ellipse((cx - r - 18 - k * 10, cy - r - 18 - k * 10, cx + r + 18 + k * 10, cy + r + 18 + k * 10), outline=host['color'], width=4 - k)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=host['color'] if active else '#3A4052')
    d.text((cx, cy - 6), host['name_zh'], font=B.F('zh', int(r * 0.62)), fill=WHITE if active else '#9AA3B5', anchor='mm')
    d.text((cx, cy + r + 42), host['name_vi'], font=B.F('vib', 34), fill=WHITE if active else GREY, anchor='mm')

def wave_bars(d, x0, y0, w, h, seed, color):
    n = 34
    for i in range(n):
        a = abs(math.sin(i * 0.7 + seed) * math.cos(i * 0.23 + seed * 1.7))
        bh = 10 + a * h
        x = x0 + i * (w / n)
        d.rounded_rectangle((x, y0 - bh / 2, x + w / n * 0.55, y0 + bh / 2), 5, fill=color)

def zh_block(d, y, text, maxw=980, big=92, small=62):
    n = len(text)
    if n * small <= maxw:
        zs = min(big, int(maxw / n))
        return B.draw_text(d, W / 2, y, text, 'zh', zs, '#1E1E24', maxw=maxw + 40, lh=1.3)
    # 2 dòng cân nhau, ưu tiên cắt sau dấu câu gần giữa
    mid = n / 2; cut = None
    for k, ch in enumerate(text):
        if ch in '，。？！、；：…' and 0 < k + 1 < n:
            if cut is None or abs(k + 1 - mid) < abs(cut - mid): cut = k + 1
    if cut is None or abs(cut - mid) > n * 0.3: cut = int(round(mid))
    lines = [text[:cut], text[cut:]]
    zs = min(84, int(maxw / max(len(l) for l in lines)))
    for l in lines:
        y = B.draw_text(d, W / 2, y, l, 'zh', zs, '#1E1E24', maxw=maxw + 200, lh=1.3)
    return y

def scene_line(P, base, i, ln):
    im = base.copy(); d = ImageDraw.Draw(im)
    host = HOSTS[ln['who']]
    avatar(d, 230, 430, 120, HOSTS['A'], ln['who'] == 'A')
    avatar(d, W - 230, 430, 120, HOSTS['B'], ln['who'] == 'B')
    # thẻ thoại
    d.rounded_rectangle((440, 170, W - 440, 880), 46, fill='#FFFFFF')
    d.rounded_rectangle((440, 170, W - 440, 190), 10, fill=host['color'])
    B.draw_text(d, W / 2, 222, f"{host['name_zh']} · {host['name_vi']}", 'vib', 36, host['color'])
    y = zh_block(d, 300, ln['zh'])
    y = B.draw_text(d, W / 2, y + 18, ln['pinyin'], 'py', 40, RED, maxw=960)
    d.line((640, y + 22, W - 640, y + 22), fill='#E8DCCB', width=3)
    B.draw_text(d, W / 2, y + 48, ln['vi'], 'vib', 46, '#1E1E24', maxw=960)
    wave_bars(d, 660, 960, 600, 60, i * 1.3, host['color'])
    # tiến độ
    tot = len(P['lines']); bw = 1200; x0 = (W - bw) / 2
    d.rounded_rectangle((x0, 1035, x0 + bw, 1047), 6, fill='#2E3344')
    d.rounded_rectangle((x0, 1035, x0 + bw * (i + 1) / tot, 1047), 6, fill=YEL)
    return im

def scene_title(P, base, sub):
    im = base.copy(); d = ImageDraw.Draw(im)
    avatar(d, 230, 520, 120, HOSTS['A'], True); avatar(d, W - 230, 520, 120, HOSTS['B'], True)
    d.rounded_rectangle((W / 2 - 230, 230, W / 2 + 230, 300), 35, fill=YEL)
    d.text((W / 2, 265), sub, font=B.F('vib', 38), fill='#1E1E24', anchor='mm')
    y = B.draw_text(d, W / 2, 360, P['title_zh'], 'zh', 120, WHITE, maxw=1050)
    y = B.draw_text(d, W / 2, y + 10, P['title_pinyin'], 'py', 44, '#FFB4A8', maxw=1050)
    B.draw_text(d, W / 2, y + 30, P['title_vi'], 'vib', 64, YEL, maxw=1050)
    d.text((W / 2, 990), 'Mỗi câu tiếng Trung đều có lời dịch tiếng Việt', font=B.F('vi', 36), fill=GREY, anchor='mm')
    return im

def scene_vocab(P, base, k):
    im = base.copy(); d = ImageDraw.Draw(im)
    d.text((W / 2, 190), 'Từ hay trong tập', font=B.F('vib', 64), fill=YEL, anchor='mm')
    V = P['vocab']; rowh = min(150, int(780 / len(V)))
    for j, v in enumerate(V):
        y = 270 + j * rowh; on = j == k
        d.rounded_rectangle((330, y, W - 330, y + rowh - 22), 30, fill='#FFFFFF' if on else '#262B3B')
        cy = y + (rowh - 22) / 2
        d.text((390, cy), v['hanzi'], font=B.F('zh', 74), fill=RED if on else WHITE, anchor='lm')
        hw = d.textlength(v['hanzi'], font=B.F('zh', 74))
        x = max(390 + hw + 50, 720)
        d.text((x, cy), v['pinyin'], font=B.F('py', 42), fill='#7A7068' if on else GREY, anchor='lm')
        d.text((W - 390, cy), v['vi'], font=B.F('vib', 46), fill='#1E1E24' if on else WHITE, anchor='rm')
    return im

def scene_outro(P, base):
    im = base.copy(); d = ImageDraw.Draw(im)
    avatar(d, 230, 520, 120, HOSTS['A'], True); avatar(d, W - 230, 520, 120, HOSTS['B'], True)
    y = B.draw_text(d, W / 2, 330, P.get('question_zh', '你呢？'), 'zh', 100, WHITE, maxw=1050)
    y = B.draw_text(d, W / 2, y + 20, P['outro_question_vi'], 'vib', 56, YEL, maxw=1000)
    d.rounded_rectangle((W / 2 - 380, y + 70, W / 2 + 380, y + 160), 45, fill=RED)
    d.text((W / 2, y + 115), 'Comment bằng tiếng Trung nhé!', font=B.F('vib', 42), fill=WHITE, anchor='mm')
    d.text((W / 2, 990), 'Đăng ký kênh để nghe podcast mỗi ngày', font=B.F('vib', 38), fill=GREY, anchor='mm')
    return im

# ---------- dựng ----------
def build(path):
    P = json.load(open(path, encoding='utf-8'))
    name = os.path.splitext(os.path.basename(path))[0]
    work = os.path.join('build', name); os.makedirs(work, exist_ok=True); os.makedirs('out', exist_ok=True)
    cnt = [0]
    def say(text, voice, rate='+0%'):
        cnt[0] += 1; f = os.path.join(work, f'a{cnt[0]}.mp3'); tts(text, voice, rate, f); return B.read_audio(f)
    sil = B.silence
    base = background(P)
    scenes = []
    # Chỉ dùng giọng tiếng Trung (theo yêu cầu: bỏ giọng đọc dịch tiếng Việt). Lời dịch tiếng Việt vẫn hiện trên màn hình.
    title_a = say(P['title_zh'], HOSTS['A']['zh'], '-10%') if P.get('title_zh') else sil(.1)
    scenes.append((scene_title(P, base, f"Tập {P['episode']}"), np.concatenate([sil(.6), title_a]), 4.5))
    for i, ln in enumerate(P['lines']):
        h = HOSTS[ln['who']]
        z = say(ln['zh'], h['zh'], h['zh_rate'])
        # thời gian để người xem đọc lời dịch: tối thiểu 3,2 giây, thêm theo độ dài câu tiếng Việt
        read = max(3.2, len(ln.get('vi', '')) * 0.055)
        scenes.append((scene_line(P, base, i, ln), np.concatenate([sil(.3), z, sil(.9)]), read))
    for k, v in enumerate(P['vocab']):
        z = say(v['hanzi'], HOSTS['A']['zh'], '-20%')
        scenes.append((scene_vocab(P, base, k), np.concatenate([sil(.3), z, sil(.8), z, sil(.6)]), 3.0))
    q = say(P['question_zh'], HOSTS['B']['zh'], HOSTS['B']['zh_rate']) if P.get('question_zh') else sil(.1)
    scenes.append((scene_outro(P, base), np.concatenate([sil(.4), q]), 5.0))

    durs = [max(m, len(a) / SR + 0.45) for _, a, m in scenes]
    total = sum(durs)
    lst = []
    for k, ((im, _, _), dur) in enumerate(zip(scenes, durs)):
        png = os.path.join(work, f's{k:03d}.png'); im.save(png)
        mp4 = os.path.join(work, f's{k:03d}.mp4'); tmp = mp4 + '.tmp.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', png, '-vf',
                        f'format=yuv420p,loop=-1:1,trim=duration={dur:.3f},fade=t=in:st=0:d=0.12',
                        '-c:v', 'libx264', '-crf', '21', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], check=True)
        os.replace(tmp, mp4); lst.append(f"file '{os.path.abspath(mp4)}'")
    open(os.path.join(work, 'list.txt'), 'w').write('\n'.join(lst))
    silent = os.path.join(work, 'video.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(work, 'list.txt'), '-c', 'copy', silent], check=True)
    N = int(total * SR) + SR; vox = np.zeros(N); t = 0.0
    for (_, a, _), dur in zip(scenes, durs):
        i = int(t * SR); vox[i:i + len(a)] += a; t += dur
    env = np.where(np.convolve(np.abs(vox) > 0.02, np.ones(int(.4 * SR)), 'same') > 0, 0.25, 0.8)
    mix = vox * 0.95 + B.music(N / SR)[:N] * env * 0.8
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.9
    wav = os.path.join(work, 'mix.wav')
    wf = wave.open(wav, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((mix * 32767).astype(np.int16).tobytes()); wf.close()
    out = os.path.join('out', P.get('file', name) + '.mp4'); tmp = out + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    print(f'XONG: {out}  ({total:.1f}s, {cnt[0]} câu đọc)', flush=True)
    return out

if __name__ == '__main__':
    if len(sys.argv) < 2: raise SystemExit('Cần file podcast .json')
    for f in sys.argv[1:]: build(f)

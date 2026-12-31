# Dựng podcast tiếng Trung – Việt khổ ngang 1920x1080: giọng tiếng Trung (hoặc tiếng Anh, lang=en) rồi giọng Việt đọc lời dịch.
# Dùng: python build_podcast.py lessons/<ngày>/podcast-tapNN.json  -> out/<file>.mp4
import json, os, sys, subprocess, wave, asyncio, time, math
import numpy as np
from PIL import Image, ImageDraw
import build_hsk as B   # dùng chung font, vẽ chữ, nhạc nền

W, H, FPS, SR = 1920, 1080, 30, 44100
BG1, BG2 = '#101A33', '#3B3560'
RED, YEL, WHITE, GREY, CREAM = '#B5657A', '#F6D9A0', '#FFFFFF', '#B9BEDA', '#FFF9F0'   # bảng màu đêm dịu
INK = '#2E2A45'
HOSTS = {
    'A': dict(name_zh='小美', name_vi='Tiểu Mỹ', color='#D9899B', kind='podA'),
    'B': dict(name_zh='阿明', name_vi='A Minh', color='#7FA6D6', kind='podB'),
}

HOSTS_EN = {
    'A': dict(name_zh='Mia', name_vi='Mia', color='#D9899B', kind='podEA'),
    'B': dict(name_zh='Ben', name_vi='Ben', color='#7FA6D6', kind='podEB'),
}
VIET = {'A': 'podVA', 'B': 'podVB'}   # 31/12/2026: đọc cả lời dịch bằng giọng Quỳnh Anh / Ngọc Huyền và Thiền Tâm Đức
import giong
def tts(text, kind, out): giong.speak(text, kind, out)
EN = [False]

# ---------- vẽ ----------
from PIL import ImageFont
def PF(z): return ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'DejaVuSans-Bold.ttf'), int(z * .85)) if EN[0] else B.F('py', z)
def background(P):
    """Đêm yên: trời chuyển xanh tím, trăng mờ, sao thưa, đồi xa."""
    y = np.linspace(0, 1, H)[:, None, None]; a, b, c = (np.array(v, float) for v in ((14, 22, 48), (52, 48, 96), (120, 92, 128)))
    g = np.where(y < .6, a + (b - a) * (y / .6), b + (c - b) * ((y - .6) / .4)); arr = np.broadcast_to(g, (H, W, 3)).copy()
    yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot(xx - 1610, yy - 215)
    arr += (np.exp(-(r / 260) ** 2) * 70)[..., None] * np.array([1, .93, .78])
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(12)
    for _ in range(120):
        x, yq, q = int(rng.uniform(0, W)), int(rng.uniform(0, 620)), rng.uniform(.6, 2.2); v = int(rng.uniform(120, 230))
        d.ellipse((x - q, yq - q, x + q, yq + q), fill=(v, v, min(255, v + 20)))
    big = Image.new('L', (520, 520), 0); ImageDraw.Draw(big).ellipse((60, 60, 460, 460), fill=255); im.paste((250, 238, 208), (1545, 150), big.resize((130, 130), Image.LANCZOS))
    for k, (col, base_y, amp) in enumerate((('#3A3560', 900, 60), ('#2A2850', 960, 46), ('#1C1D3C', 1010, 34))):
        d.polygon([(0, H)] + [(x, base_y + amp * math.sin(x / (330 - k * 60) + k * 1.9) + amp * .5 * math.sin(x / 170 + k)) for x in range(0, W + 20, 20)] + [(W, H)], fill=col)
    d.text((60, 60), 'Nghe để chữa lành', font=B.F('vib', 38), fill=YEL, anchor='lm')
    d.text((60, 112), f"Podcast tập {P['episode']} · {P['title_vi']}", font=B.F('vi', 32), fill=GREY, anchor='lm')
    d.text((W - 60, 60), P.get('level', ''), font=B.F('vib', 32), fill=GREY, anchor='rm')
    return im

def avatar(d, cx, cy, r, host, active):
    if active:
        for k in range(3):
            d.ellipse((cx - r - 18 - k * 10, cy - r - 18 - k * 10, cx + r + 18 + k * 10, cy + r + 18 + k * 10), outline=host['color'], width=4 - k)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=host['color'] if active else '#45436F')
    d.text((cx, cy - 6), host['name_zh'], font=B.F('zh', int(r * 0.62)), fill=WHITE if active else '#A9ABD0', anchor='mm')
    d.text((cx, cy + r + 42), host['name_vi'], font=B.F('vib', 34), fill=WHITE if active else GREY, anchor='mm')

def wave_bars(d, x0, y0, w, h, seed, color):
    n = 34
    for i in range(n):
        a = abs(math.sin(i * 0.7 + seed) * math.cos(i * 0.23 + seed * 1.7))
        bh = 10 + a * h
        x = x0 + i * (w / n)
        d.rounded_rectangle((x, y0 - bh / 2, x + w / n * 0.55, y0 + bh / 2), 5, fill=color)

def zh_block(d, y, text, maxw=980, big=92, small=62):
    if not any('\u4e00' <= c <= '\u9fff' for c in text): return B.draw_text(d, W / 2, y + 20, text, 'vib', 66 if len(text) < 60 else 56, INK, maxw=maxw, lh=1.3)
    n = len(text)
    if n * small <= maxw:
        zs = min(big, int(maxw / n))
        return B.draw_text(d, W / 2, y, text, 'zh', zs, INK, maxw=maxw + 40, lh=1.3)
    # 2 dòng cân nhau, ưu tiên cắt sau dấu câu gần giữa
    mid = n / 2; cut = None
    for k, ch in enumerate(text):
        if ch in '，。？！、；：…' and 0 < k + 1 < n:
            if cut is None or abs(k + 1 - mid) < abs(cut - mid): cut = k + 1
    if cut is None or abs(cut - mid) > n * 0.3: cut = int(round(mid))
    lines = [text[:cut], text[cut:]]
    zs = min(84, int(maxw / max(len(l) for l in lines)))
    for l in lines:
        y = B.draw_text(d, W / 2, y, l, 'zh', zs, INK, maxw=maxw + 200, lh=1.3)
    return y

def scene_line(P, base, i, ln):
    im = base.copy(); d = ImageDraw.Draw(im)
    host = HOSTS[ln['who']]
    avatar(d, 230, 430, 120, HOSTS['A'], ln['who'] == 'A')
    avatar(d, W - 230, 430, 120, HOSTS['B'], ln['who'] == 'B')
    # thẻ thoại
    d.rounded_rectangle((440, 170, W - 440, 880), 46, fill=CREAM)
    B.draw_text(d, W / 2, 222, host['name_vi'] if EN[0] else f"{host['name_zh']} · {host['name_vi']}", 'vib', 36, host['color'])
    y = zh_block(d, 300, ln['zh'])
    y = B.draw_text(d, W / 2, y + 18, ln['pinyin'], 'py', 40, RED, maxw=960)
    d.line((640, y + 22, W - 640, y + 22), fill='#E8DCCB', width=3)
    B.draw_text(d, W / 2, y + 48, ln['vi'], 'vib', 46, INK, maxw=960)
    wave_bars(d, 660, 960, 600, 60, i * 1.3, host['color'])
    # tiến độ
    tot = len(P['lines']); bw = 1200; x0 = (W - bw) / 2
    d.rounded_rectangle((x0, 1035, x0 + bw, 1047), 6, fill='#4A4878')
    d.rounded_rectangle((x0, 1035, x0 + bw * (i + 1) / tot, 1047), 6, fill=YEL)
    return im

def scene_title(P, base, sub):
    im = base.copy(); d = ImageDraw.Draw(im)
    avatar(d, 230, 520, 120, HOSTS['A'], True); avatar(d, W - 230, 520, 120, HOSTS['B'], True)
    d.rounded_rectangle((W / 2 - 230, 230, W / 2 + 230, 300), 35, fill=YEL)
    d.text((W / 2, 265), sub, font=B.F('vib', 38), fill=INK, anchor='mm')
    y = B.draw_text(d, W / 2, 360, P['title_zh'], 'zh', 120, WHITE, maxw=1050)
    y = B.draw_text(d, W / 2, y + 10, P['title_pinyin'], 'py', 44, '#E9C3CF', maxw=1050)
    B.draw_text(d, W / 2, y + 30, P['title_vi'], 'vib', 64, YEL, maxw=1050)
    d.text((W / 2, 900), 'Đeo tai nghe, thả lỏng và nghe chậm rãi nhé', font=B.F('vi', 36), fill=WHITE, anchor='mm')
    return im

def scene_vocab(P, base, k):
    im = base.copy(); d = ImageDraw.Draw(im)
    d.text((W / 2, 190), 'Từ hay trong tập', font=B.F('vib', 64), fill=YEL, anchor='mm')
    V = P['vocab']; rowh = min(150, int(780 / len(V)))
    for j, v in enumerate(V):
        y = 270 + j * rowh; on = j == k
        d.rounded_rectangle((330, y, W - 330, y + rowh - 22), 30, fill='#FFFFFF' if on else '#3B3A68')
        cy = y + (rowh - 22) / 2
        d.text((390, cy), v['hanzi'], font=B.F('zh', 74), fill=RED if on else WHITE, anchor='lm')
        hw = d.textlength(v['hanzi'], font=B.F('zh', 74))
        x = max(390 + hw + 50, 720)
        d.text((x, cy), v['pinyin'], font=PF(42), fill='#7A7068' if on else GREY, anchor='lm')
        room = W - 390 - (x + d.textlength(v['pinyin'], font=PF(42))) - 40; fs = 46
        while fs > 24 and d.textlength(v['vi'], font=B.F('vib', fs)) > room: fs -= 2
        d.text((W - 390, cy), v['vi'], font=B.F('vib', fs), fill=INK if on else WHITE, anchor='rm')
    return im

def scene_outro(P, base):
    im = base.copy(); d = ImageDraw.Draw(im)
    avatar(d, 230, 520, 120, HOSTS['A'], True); avatar(d, W - 230, 520, 120, HOSTS['B'], True)
    y = B.draw_text(d, W / 2, 330, P.get('question_zh', '你呢？'), 'zh', 100, WHITE, maxw=1050)
    y = B.draw_text(d, W / 2, y + 20, P['outro_question_vi'], 'vib', 56, YEL, maxw=1000)
    d.rounded_rectangle((W / 2 - 380, y + 70, W / 2 + 380, y + 160), 45, fill=RED)
    d.text((W / 2, y + 115), 'Comment bằng tiếng Anh nhé!' if EN[0] else 'Comment bằng tiếng Trung nhé!', font=B.F('vib', 42), fill=WHITE, anchor='mm')
    d.text((W / 2, 900), 'Chúc bạn một đêm bình yên · Đăng ký kênh để nghe mỗi ngày', font=B.F('vib', 38), fill=WHITE, anchor='mm')
    return im

# ---------- dựng ----------
def build(path):
    P = json.load(open(path, encoding='utf-8')); EN[0] = P.get('lang') == 'en'
    if EN[0]: HOSTS.update(HOSTS_EN)
    name = os.path.splitext(os.path.basename(path))[0]
    work = os.path.join('build', name); os.makedirs(work, exist_ok=True); os.makedirs('out', exist_ok=True)
    cnt = [0]
    def say(text, kind):
        cnt[0] += 1; f = os.path.join(work, f'a{cnt[0]}.mp3'); tts(text, kind, f); return B.read_audio(f)
    sil = B.silence
    base = background(P)
    scenes = []
    # Mỗi câu: giọng ngoại ngữ đọc trước, rồi giọng Việt của chính nhân vật đó đọc lời dịch.
    # Ai nói câu đầu thì người đó dẫn tập ấy (tập này nữ dẫn, tập kia nam dẫn).
    a0 = P['lines'][0]['who']; b0 = 'B' if a0 == 'A' else 'A'; A_, B_ = HOSTS[a0]['kind'], HOSTS[b0]['kind']
    title_a = np.concatenate([say(P['title_zh'], A_), sil(.8), say(P['title_vi'], VIET[a0])]) if P.get('title_zh') else sil(.1)
    scenes.append((scene_title(P, base, f"Tập {P['episode']}"), np.concatenate([sil(2.2), title_a, sil(1.2)]), 7.0))
    for i, ln in enumerate(P['lines']):
        h = HOSTS[ln['who']]
        z = say(ln['zh'], h['kind'])
        # thời gian để người xem đọc lời dịch: tối thiểu 3,2 giây, thêm theo độ dài câu tiếng Việt
        read = max(4.2, len(ln.get('vi', '')) * 0.065)
        scenes.append((scene_line(P, base, i, ln), np.concatenate([sil(.5), z, sil(.9), say(ln['vi'], VIET[ln['who']]), sil(1.2)]), read))
    for k, v in enumerate(P['vocab']):
        z = say(v['hanzi'], A_)
        scenes.append((scene_vocab(P, base, k), np.concatenate([sil(.5), z, sil(.8), say(v['vi'], VIET[a0]), sil(.8), z, sil(1.1)]), 4.2))
    q = np.concatenate([say(P['question_zh'], B_), sil(.8), say(P['outro_question_vi'], VIET[b0])]) if P.get('question_zh') else sil(.1)
    scenes.append((scene_outro(P, base), np.concatenate([sil(.8), q]), 9.0))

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
    # giọng có chút vang phòng êm; nhạc lùi lại từ từ khi có người nói
    talk = (np.abs(vox) > .02).astype(float)[::441]; k1 = np.ones(120) / 120; talk = np.minimum(1, np.convolve(talk, k1, 'same') * 2.2); talk = np.convolve(talk, k1, 'same')
    env = np.interp(np.arange(N), np.arange(len(talk)) * 441, 1 - .48 * talk)
    mus = giong.healing(total); mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
    mix = giong.room(vox, .13, 1.1) * .8 + mus * env * .42
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.8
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

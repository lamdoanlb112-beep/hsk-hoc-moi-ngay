# Dựng video bài học dạng PHIM HOẠT HÌNH (yêu cầu 19/12/2026: video dạy tiếng Trung/Anh phải sinh động, gây ấn tượng).
#  - Khuôn hình: phimhoc/template.html (canvas 1080x1920): lớp học, bảng xanh, Mèo Mướp (cô giáo, tiếng Việt)
#    và Chuột Tí (đọc tiếng Trung/Anh) nhép miệng, nhảy, chỉ bảng; chữ hiện như nét bút, pinyin tô màu theo thanh điệu,
#    emoji minh hoạ, câu ví dụ tô màu karaoke, đố vui có đồng hồ 3-2-1 và pháo giấy, màn kết kêu gọi đăng ký.
#  - Câu mở đầu (hook) hiện ngay giây đầu tiên.
# Dùng: python build_phim.py lessons/<ngày>/hsk1-baiXX.json | lessons-en/<ngày>/en-baiXX.json  -> out/<file>.mp4
import json, os, sys, subprocess, wave, base64
import numpy as np
import build_hsk as B

SR, FPS = 44100, 30
HERE = os.path.dirname(os.path.abspath(__file__))
WHO = {'vi': 'meo', 'zh': 'chuot', 'zhs': 'chuot', 'en': 'chuot', 'ens': 'chuot'}

# emoji minh hoạ khi bài không ghi sẵn trường "emoji"
EMOJI = {'xem': '👀', 'nhìn': '👀', 'nghe': '👂', 'nói': '🗣️', 'đọc': '📖', 'viết': '✍️', 'ăn': '🍚', 'uống': '🥤', 'nước': '💧',
         'trà': '🍵', 'cơm': '🍚', 'táo': '🍎', 'mèo': '🐱', 'chó': '🐶', 'sách': '📚', 'bàn': '🪑', 'ghế': '🪑', 'máy tính': '💻',
         'ti vi': '📺', 'tivi': '📺', 'phim': '🎬', 'quần áo': '👕', 'máy bay': '✈️', 'taxi': '🚕', 'tiền': '💰', 'hôm nay': '📅',
         'ngày mai': '📅', 'hôm qua': '📅', 'sáng': '🌅', 'trưa': '☀️', 'chiều': '🌇', 'tối': '🌙', 'giờ': '⏰', 'tuần': '🗓️',
         'tháng': '🗓️', 'năm': '🎆', 'thời tiết': '⛅', 'nóng': '🥵', 'lạnh': '🥶', 'vui': '😄', 'đẹp': '🌸', 'cảm ơn': '🙏',
         'tạm biệt': '👋', 'xin lỗi': '🙇', 'chào': '👋', 'bố': '👨', 'mẹ': '👩', 'con trai': '👦', 'con gái': '👧', 'bạn': '🧑‍🤝‍🧑',
         'giáo viên': '👩‍🏫', 'học sinh': '🧑‍🎓', 'bác sĩ': '👨‍⚕️', 'nhà': '🏠', 'trường': '🏫', 'bệnh viện': '🏥', 'cửa hàng': '🏪',
         'nhà hàng': '🍜', 'trung quốc': '🇨🇳', 'đi': '🚶', 'đến': '🏃', 'về': '🏠', 'mua': '🛒', 'ngồi': '🪑', 'ngủ': '😴',
         'làm việc': '💼', 'học': '📝', 'thích': '❤️', 'yêu': '💕', 'muốn': '🤩', 'biết': '💡', 'quen': '🤝', 'một': '1️⃣',
         'hai': '2️⃣', 'ba': '3️⃣', 'bốn': '4️⃣', 'năm ': '5️⃣', 'sáu': '6️⃣', 'bảy': '7️⃣', 'tám': '8️⃣', 'chín': '9️⃣', 'mười': '🔟',
         'sân bay': '🛫', 'hành lý': '🧳', 'vé': '🎫', 'điện thoại': '📱', 'mưa': '🌧️', 'nắng': '☀️', 'gió': '🌬️', 'tuyết': '❄️',
         'cố lên': '💪', 'giỏi': '🌟', 'tốt': '👍', 'to': '🐘', 'nhỏ': '🐭', 'nhiều': '📦', 'ít': '🤏', 'ai': '❓', 'gì': '❓',
         'đâu': '📍', 'mấy': '🔢', 'bao nhiêu': '🔢', 'tôi': '🙋', 'anh ấy': '👨', 'cô ấy': '👩', 'người': '🧍'}
def pick_emoji(w, topic=''):
    if w.get('emoji'): return w['emoji']
    v = (w.get('vi', '') + ' ').lower()
    best = ''
    for k, e in EMOJI.items():
        if k in v and len(k) > len(best): best = k
    return EMOJI[best] if best else '✨'

def build(path):
    L = json.load(open(path, encoding='utf-8'))
    kind = 'zh' if 'hanzi' in L['words'][0] else 'en'
    if kind == 'zh':
        tts = B.tts; big, sent, key, ex = 'zh', 'zhs', 'hanzi', 'ex_hanzi'
        intro = L.get('intro_say') or f"HSK {L['level']}, bài {L['lesson']}. {L['hook']}"
    else:
        import build_en as M
        tts = M.tts; big, sent, key, ex = 'en', 'ens', 'en', 'ex_en'
        intro = L.get('intro_say') or f"Bài {L['lesson']}. {L['hook']}"
    for w in L['words']: w['emoji'] = pick_emoji(w)
    name = os.path.splitext(os.path.basename(path))[0]
    work = os.path.abspath(os.path.join('build', 'phim-' + name)); os.makedirs(work, exist_ok=True); os.makedirs('out', exist_ok=True)

    lines, beats, clips = [], [], []
    T = [0.0]; n = [0]
    def say(text, k, gap_after=.35):
        n[0] += 1; f = os.path.join(work, f'a{n[0]}.mp3'); tts(text, k, f)
        sig = B.read_audio(f)
        idx = np.where(np.abs(sig) > .01)[0]
        if len(idx): sig = sig[idx[0]:idx[-1] + 1]
        st = T[0]; d = len(sig) / SR
        lines.append(dict(who=WHO[k], lang='vi' if k == 'vi' else 'zh' if k in ('zh', 'zhs') else 'en', text=text, start=round(st, 3), dur=round(d, 3)))
        clips.append((st, sig)); T[0] = st + d + gap_after
        return st, d
    def wait(s): T[0] += s

    # 1) mở đầu: chữ hiện ngay từ giây 0, giọng vào sau 0,3 giây
    b = dict(type='hook', start=0.0, m={}); beats.append(b); wait(.3); say(intro, 'vi', .5); wait(.3)
    # 2) từng từ: đọc 2 lần + nghĩa, rồi câu ví dụ
    for i, w in enumerate(L['words']):
        b = dict(type='word', i=i, start=round(T[0], 3), m={}); beats.append(b); wait(.45)
        b['m']['reveal'] = T[0]; say(w[key], big, .5)
        b['m']['again'] = T[0]; say(w[key], big, .45)
        b['m']['mean'] = T[0]; say(w['vi'], 'vi', .9)
        if w.get('tip'): wait(1.8)   # để kịp đọc mẹo nhớ
        b = dict(type='ex', i=i, start=round(T[0], 3), m={}); beats.append(b); wait(.45)
        st, d = say(w[ex], sent, .45); b['m']['say'] = st; b['m']['sayDur'] = d
        b['m']['vi'] = T[0]; say(w['ex_vi'], 'vi', .8)
    # 3) đố vui: câu hỏi -> đếm 3 giây -> đáp án
    q = L['quiz']; words = L['words']
    qword = next((w for w in words if w.get(key) == q.get('hanzi') or w.get(key) == q.get('en')), None)
    ans = 0
    if qword and qword['vi'] in q['options']: ans = q['options'].index(qword['vi'])
    elif 'answer' in q: ans = int(q['answer'])
    b = dict(type='quiz', start=round(T[0], 3), m={'answer': ans}); beats.append(b); wait(.5)
    qtext = q.get('hanzi') or q.get('en') or ''
    say('Đố vui! Chữ này nghĩa là gì?' if kind == 'zh' else 'Đố vui! Câu này nghĩa là gì?', 'vi', .2)
    if qtext: say(qtext, big, .3)
    b['m']['count'] = T[0]; wait(3.0)
    b['m']['reveal'] = T[0]; say('Đáp án là ' + 'ABC'[ans] + ': ' + q['options'][ans].rstrip('?!. ') + '!', 'vi', .8)
    # 4) kết
    b = dict(type='outro', start=round(T[0], 3), m={}); beats.append(b); wait(.4)
    say(q.get('say_vi') or 'Bạn thấy bài hôm nay thế nào? Comment cho mình nhé!', 'vi', .3)
    say('Nhớ đăng ký kênh để học mỗi ngày nhé!', 'vi', 1.2)
    total = round(T[0], 2)

    # ---- hình ----
    tpl = open(os.path.join(HERE, 'phimhoc', 'template.html'), encoding='utf-8').read()
    fontp = 'file://' + os.path.join(HERE, 'fonts', 'Montserrat[wght].ttf').replace('[', '%5B').replace(']', '%5D')
    data = dict(lesson=L, kind=kind, beats=beats, lines=lines, total=total)
    html = tpl.replace('/*DATA*/null', json.dumps(data, ensure_ascii=False)).replace('__FONT__', fontp)
    page = os.path.join(work, 'page.html'); open(page, 'w', encoding='utf-8').write(html)
    silent = os.path.join(work, 'video.mp4')
    render(page, silent, total, stills=os.environ.get('PHIM_STILLS'))
    if os.environ.get('PHIM_STILLS'): return

    # ---- tiếng: giọng + nhạc nền + hiệu ứng ----
    N = int((total + .5) * SR); vox = np.zeros(N)
    for st, sig in clips:
        a = int(st * SR); vox[a:a + len(sig)] += sig[:max(0, N - a)]
    fx = np.zeros(N)
    def tone(t0, f0, f1, d, amp=.25, decay=6):
        tt = np.arange(int(d * SR)) / SR; f = np.linspace(f0, f1, len(tt))
        s = amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * decay); a = int(t0 * SR)
        fx[a:a + len(s)] += s[:max(0, N - a)]
    def chime(t0, notes, amp=.16):
        for i, nn in enumerate(notes): tone(t0 + i * .09, 440 * 2 ** ((nn - 69) / 12), 440 * 2 ** ((nn - 69) / 12), .5, amp, 5)
    chime(0, [72, 76, 79, 84])
    for b in beats:
        if b['type'] in ('word', 'ex', 'quiz', 'outro'): tone(b['start'], 300, 1200, .25, .12, 9)   # vút chuyển cảnh
        if b['type'] == 'word': chime(b['m']['reveal'], [84, 88], .12); chime(b['m']['mean'], [79, 84], .1)
        if b['type'] == 'quiz':
            for k in range(3): tone(b['m']['count'] + k, 1000, 1000, .08, .2, 30)
            chime(b['m']['reveal'], [72, 76, 79, 84, 88, 91], .14)
    talkenv = np.convolve((np.abs(vox) > .02).astype(float), np.ones(int(.3 * SR)), 'same') > 0
    mus = B.music(N / SR); mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
    mix = vox * .95 + mus * np.where(talkenv, .35, .8) + fx * .5
    mix = mix / max(1e-6, np.max(np.abs(mix))) * .9
    wav = os.path.join(work, 'mix.wav')
    wf = wave.open(wav, 'wb'); wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((mix * 32767).astype(np.int16).tobytes()); wf.close()
    out = os.path.join('out', L.get('file', name) + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], check=True)
    print(f'XONG (phim bài học): {out}  ({total:.1f}s, {len(lines)} câu đọc)', flush=True)
    return out

def render(page, out, total, stills=None):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        kw = {'args': ['--no-sandbox']}
        if os.environ.get('CHROME_PATH'): kw['executable_path'] = os.environ['CHROME_PATH']
        br = p.chromium.launch(**kw); pg = br.new_page(viewport={'width': 1080, 'height': 1920})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + page); pg.evaluate('window.ready')
        if stills:
            d = os.path.dirname(out)
            for t in stills.split(','):
                u = pg.evaluate(f"draw({t});c.toDataURL('image/jpeg',.85)")
                open(os.path.join(d, f's_{t}.jpg'), 'wb').write(base64.b64decode(u.split(',')[1]))
            print('errors:', errs[:5], 'total', total); br.close(); return
        N = int(total * FPS)
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
        for i in range(N):
            u = pg.evaluate(f"draw({i / FPS});c.toDataURL('image/jpeg',.9)")
            ff.stdin.write(base64.b64decode(u.split(',')[1]))
            if i % 600 == 0: print('khung', i, '/', N, flush=True)
        ff.stdin.close(); ff.wait(); print('lỗi trang:', errs[:5], flush=True); br.close()
        if ff.returncode: raise SystemExit('ffmpeg lỗi')

if __name__ == '__main__':
    for f in sys.argv[1:]: build(f)

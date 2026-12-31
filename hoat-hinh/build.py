# Dựng phim hoạt hình thiếu nhi có lồng tiếng Việt.
# Cách dùng: python build.py episodes/ep1.json [episodes/ep2.json ...]   (không ghi gì = dựng tất cả)
# Kết quả: out/<title>.mp4
import json, os, sys, glob, subprocess, wave, asyncio
import numpy as np

SR = 44100
VOICES = {  # giọng edge-tts cho từng nhân vật
    'narr':  dict(voice='vi-VN-HoaiMyNeural',  rate='-6%',  pitch='+0Hz'),    # người dẫn chuyện: nữ, ấm
    'bear':  dict(voice='vi-VN-NamMinhNeural', rate='-8%',  pitch='-12Hz'),   # Gấu Mập: nam, trầm
    'bunny': dict(voice='vi-VN-HoaiMyNeural',  rate='+6%',  pitch='+28Hz'),   # Thỏ Bông: cao, nhí nhảnh
}
VOICES['begai'] = dict(voice='vi-VN-HoaiMyNeural', rate='+2%', pitch='+45Hz')     # bé gái
VOICES['betrai'] = dict(voice='vi-VN-HoaiMyNeural', rate='+0%', pitch='+18Hz')    # bé trai
GTTS_FALLBACK = True  # nếu edge-tts lỗi thì dùng Google TTS (một giọng cho cả hai)

def sh(*a, **k):
    print('+', ' '.join(map(str, a)), flush=True)
    subprocess.run(list(map(str, a)), check=True, **k)

def read_audio(path, ch=1):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).astype(float)
    return a.reshape(-1, ch) if ch > 1 else a

def tts(text, who, out):
    text = text.replace('...', ',').replace('…', ',').strip(', ')
    if os.environ.get('FAKE_TTS'):
        sh('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'sine=f=300:d={max(.4, len(text) * .065):.2f}', out); return 'fake'
    import time
    v = VOICES[who]
    try:  # giọng Hà Nội (25/12/2026), bảng giọng ở ../giong.py
        sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')))
        import giong
        giong.chon(TAP[0])
        return giong.hanoi(text, who, out)
    except Exception as e: print('GIỌNG HÀ NỘI LỖI, tạm dùng giọng cũ:', str(e)[:200], flush=True)
    for attempt in range(8):  # thử lại nhiều lần để giữ đúng giọng nhân vật
        try:
            import edge_tts
            asyncio.run(edge_tts.Communicate(text, v['voice'], rate=v['rate'], pitch=v['pitch']).save(out))
            if os.path.getsize(out) > 1000:
                time.sleep(1.5)
                return 'edge-tts ' + v['voice']
        except Exception as e:
            print(f'edge-tts lỗi (lần {attempt + 1}):', str(e)[:100], flush=True)
        time.sleep(4 + attempt * 4)
    if True:
        if not GTTS_FALLBACK: raise RuntimeError('edge-tts không chạy được')
        from gtts import gTTS
        gTTS(text, lang='vi').save(out)
        return 'gTTS'

def trim_silence(sig, thr=0.01):
    idx = np.where(np.abs(sig) > thr)[0]
    return sig[idx[0]:idx[-1] + 1] if len(idx) else sig

TAP = [0]
def build(ep_json):
    import re
    TAP[0] = int((re.findall(r'(\d+)', os.path.basename(ep_json)) or [0])[0])
    ep = json.load(open(ep_json, encoding='utf-8'))
    d = os.path.dirname(ep_json)
    work = os.path.join('build', os.path.splitext(os.path.basename(ep_json))[0])
    os.makedirs(work, exist_ok=True); os.makedirs('out', exist_ok=True)
    # 1) hình
    silent = os.path.join(work, 'video.mp4')
    sh(sys.executable, 'render.py', os.path.join(d, ep['html']), 'video', silent)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', silent],
                               capture_output=True, text=True).stdout)
    # 2) nhạc nền + hiệu ứng
    bed_path = os.path.join(work, 'bed.wav')
    sh(sys.executable, os.path.join(d, ep['audio']), env={**os.environ, 'BED_OUT': bed_path})
    bed = read_audio(bed_path, 2)
    N = int(dur * SR)
    bed = np.pad(bed, ((0, max(0, N - len(bed))), (0, 0)))[:N]
    # 3) giọng đọc
    vox = np.zeros(N); env = np.ones(N)
    for i, ln in enumerate(ep['lines']):
        f = os.path.join(work, f'line{i}.mp3')
        engine = tts(ln['text'], ln['who'], f)
        sig = trim_silence(read_audio(f))
        sig = sig / max(1e-6, np.max(np.abs(sig))) * 0.9
        room = ln['end'] - ln['start'] + .35  # dài hơn phụ đề thì đọc nhanh lên một chút cho vừa
        if len(sig) / SR > room:
            k2 = min(1.18, len(sig) / SR / room); f2 = f + '.nhanh.wav'
            sh('ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'atempo={k2:.3f}', f2)
            sig = trim_silence(read_audio(f2)); sig = sig / max(1e-6, np.max(np.abs(sig))) * 0.9
        a = int(ln['start'] * SR); b = min(N, a + len(sig))
        vox[a:b] += sig[:b - a]
        env[max(0, a - int(.15 * SR)):min(N, b + int(.15 * SR))] = 0.28
        L = len(sig) / SR
        warn = '  <-- DÀI HƠN PHỤ ĐỀ' if ln['start'] + L > ln['end'] else ''
        print(f"[{engine}] {ln['who']:5s} {ln['start']:5.1f}s  {L:4.2f}s  {ln['text']}{warn}", flush=True)
    k = int(.12 * SR); env = np.convolve(env, np.ones(k) / k, 'same')
    mix = bed * env[:, None] + vox[:, None] * 0.95
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.9
    wav = os.path.join(work, 'mix.wav')
    w = wave.open(wav, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
    # 4) ghép
    out = os.path.join('out', ep['title'] + '.mp4')
    sh('ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
       '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out)
    print('XONG:', out, flush=True)

if __name__ == '__main__':
    eps = sys.argv[1:]
    if not eps and os.path.exists('build.txt'):  # danh sách tập cần dựng (mỗi dòng một file .json)
        eps = [l.strip() for l in open('build.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
    if not eps: eps = sorted(glob.glob('episodes/*.json'))
    for e in eps:
        if os.path.exists(e):
            if json.load(open(e, encoding='utf-8')).get('type') == '3d':
                import build3d; build3d.build(e)   # phim 3D: xem build3d.py
            else: build(e)
        else: print('BỎ QUA (không có file):', e, flush=True)

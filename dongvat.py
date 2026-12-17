# Nhân vật hoạt hình cho video bài học: Mèo Mướp (mèo cam, cô giáo) và Chuột Tí (chuột xám, học trò).
# Vẽ bằng Pillow (siêu lấy mẫu 3x để mịn), trả về ảnh RGBA trong suốt.
# Dùng: sprites = make_sprites(size=300)  -> dict {'meo': {'idle','talk','blink','happy'}, 'chuot': {...}}
from PIL import Image, ImageDraw

SS = 3  # siêu lấy mẫu

def _canvas(w, h):
    im = Image.new('RGBA', (w * SS, h * SS), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def _e(d, cx, cy, rx, ry, fill, outline=None, width=0):
    d.ellipse([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS], fill=fill,
              outline=outline, width=width * SS)

def _poly(d, pts, fill, outline=None, width=0):
    d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill, outline=outline, width=width * SS if outline else 0)

def _line(d, pts, fill, width):
    d.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=width * SS, joint='curve')

def _arc(d, box, a0, a1, fill, width):
    d.arc([v * SS for v in box], a0, a1, fill=fill, width=width * SS)

def _done(im, size):
    w, h = im.size
    return im.resize((w // SS * size // 300, h // SS * size // 300), Image.LANCZOS)

OUT = (60, 40, 30, 255)

def _curve(p, n=60):
    """Đường cong Bézier bậc 3 qua 4 điểm điều khiển."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p
    pts = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        pts.append((u**3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t**3 * x3,
                    u**3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t**3 * y3))
    return pts

def _eyes(d, lx, rx, y, r, pose, iris=(40, 30, 25, 255)):
    if pose == 'blink' or pose == 'happy':
        for x in (lx, rx):
            _arc(d, (x - r, y - r * .6, x + r, y + r * .9), 200, 340, OUT, 5)
        return
    for x in (lx, rx):
        _e(d, x, y, r, r * 1.15, (255, 255, 255, 255), OUT, 4)
        _e(d, x + 2, y + 3, r * .62, r * .7, iris)
        _e(d, x + r * .25, y - r * .2, r * .22, r * .22, (255, 255, 255, 255))

def _mouth(d, cx, cy, pose, tongue=(240, 110, 120, 255)):
    if pose == 'talk':
        _e(d, cx, cy + 10, 17, 14, (120, 30, 40, 255), OUT, 4)
        _e(d, cx, cy + 16, 10, 6, tongue)
    elif pose == 'happy':
        box = [(cx - 20) * SS, (cy - 10) * SS, (cx + 20) * SS, (cy + 22) * SS]
        d.pieslice(box, 0, 180, fill=(120, 30, 40, 255), outline=OUT, width=4 * SS)
        _e(d, cx, cy + 14, 9, 5, tongue)
    else:
        _arc(d, (cx - 22, cy - 10, cx, cy + 8), 20, 160, OUT, 4)
        _arc(d, (cx, cy - 10, cx + 22, cy + 8), 20, 160, OUT, 4)

def cat(pose='idle', size=300):
    """Mèo Mướp: mèo cam mập mạp, khung 300x330."""
    im, d = _canvas(300, 330)
    ORG, ORG2, CRM = (255, 160, 60, 255), (230, 120, 35, 255), (255, 236, 205, 255)
    # đuôi
    tail = _curve([(225, 292), (290, 270), (290, 200), (262, 165)])
    for i, (x, y) in enumerate(tail): _e(d, x, y, 13, 13, OUT)
    for i, (x, y) in enumerate(tail): _e(d, x, y, 9, 9, ORG)
    # thân
    _e(d, 150, 262, 88, 66, ORG, OUT, 5)
    _e(d, 150, 275, 52, 44, CRM)
    _e(d, 108, 318, 26, 14, ORG, OUT, 4); _e(d, 192, 318, 26, 14, ORG, OUT, 4)
    # tai
    _poly(d, [(62, 92), (80, 18), (130, 62)], ORG, OUT, 5); _poly(d, [(78, 82), (88, 40), (116, 66)], (255, 170, 175, 255))
    _poly(d, [(238, 92), (220, 18), (170, 62)], ORG, OUT, 5); _poly(d, [(222, 82), (212, 40), (184, 66)], (255, 170, 175, 255))
    # đầu
    _e(d, 150, 128, 102, 88, ORG, OUT, 5)
    for x0 in (128, 150, 172):  # sọc
        _line(d, [(x0, 44), (x0 + (x0 - 150) * .2, 70)], ORG2, 9)
    _e(d, 150, 160, 52, 36, CRM)
    _eyes(d, 112, 188, 120, 19, pose)
    _e(d, 150, 150, 10, 7, (240, 110, 120, 255), OUT, 3)
    _mouth(d, 150, 162, pose)
    _e(d, 92, 160, 14, 8, (255, 150, 150, 160)); _e(d, 208, 160, 14, 8, (255, 150, 150, 160))
    for s in (-1, 1):  # ria
        for dy in (-6, 6):
            _line(d, [(150 + s * 48, 158 + dy), (150 + s * 92, 150 + dy * 2)], OUT, 3)
    if pose == 'happy':  # tay vẫy
        _e(d, 62, 220, 20, 26, ORG, OUT, 4); _e(d, 238, 220, 20, 26, ORG, OUT, 4)
    return _done(im, size)

def mouse(pose='idle', size=300):
    """Chuột Tí: chuột xám tai to, khung 300x330."""
    im, d = _canvas(300, 330)
    GRY, GRY2, PNK, BLY = (170, 175, 190, 255), (140, 145, 162, 255), (255, 175, 190, 255), (235, 236, 242, 255)
    tail = _curve([(80, 295), (5, 290), (10, 225), (45, 212)])
    for x, y in tail: _e(d, x, y, 6, 6, OUT)
    for x, y in tail: _e(d, x, y, 3.5, 3.5, PNK)
    _e(d, 150, 266, 72, 60, GRY, OUT, 5)
    _e(d, 150, 278, 42, 40, BLY)
    _e(d, 116, 318, 22, 12, PNK, OUT, 4); _e(d, 184, 318, 22, 12, PNK, OUT, 4)
    # tai to
    _e(d, 70, 70, 58, 58, GRY, OUT, 5); _e(d, 70, 72, 38, 38, PNK)
    _e(d, 230, 70, 58, 58, GRY, OUT, 5); _e(d, 230, 72, 38, 38, PNK)
    # đầu
    _e(d, 150, 140, 88, 80, GRY, OUT, 5)
    _e(d, 150, 172, 48, 32, BLY)
    _eyes(d, 118, 182, 130, 18, pose)
    _e(d, 150, 160, 12, 9, (230, 90, 110, 255), OUT, 3)
    _mouth(d, 150, 172, pose)
    _e(d, 96, 172, 12, 7, (255, 150, 160, 170)); _e(d, 204, 172, 12, 7, (255, 150, 160, 170))
    for s in (-1, 1):
        for dy in (-5, 5):
            _line(d, [(150 + s * 30, 166 + dy), (150 + s * 78, 160 + dy * 2)], OUT, 3)
    if pose == 'happy':
        _e(d, 80, 226, 17, 22, GRY, OUT, 4); _e(d, 220, 226, 17, 22, GRY, OUT, 4)
    _ = GRY2
    return _done(im, size)

def make_sprites(size=300):
    poses = ('idle', 'talk', 'blink', 'happy')
    return {'meo': {p: cat(p, size) for p in poses}, 'chuot': {p: mouse(p, size) for p in poses}}

if __name__ == '__main__':
    sp = make_sprites(300)
    sheet = Image.new('RGBA', (300 * 4, 330 * 2), (255, 244, 230, 255))
    for r, k in enumerate(('meo', 'chuot')):
        for c, p in enumerate(('idle', 'talk', 'blink', 'happy')):
            im = sp[k][p]; sheet.alpha_composite(im, (c * 300, r * 330))
    sheet.convert('RGB').save('dongvat_mau.png')
    print('Đã lưu dongvat_mau.png')

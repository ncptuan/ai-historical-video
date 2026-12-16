"""Kịch bản cảnh cho 2 module intro/outtro (toạ độ canvas 1080×1920, giây từ đầu module).
Mỗi mục: {k: hình|'text', t0, t1, c: 'black'|'red', ...}. Hình: path, line, curve, wave, circle, rect, hatch, burst.
Mực đen = thông tin của kênh; mực đỏ = nhấn/hành động (giống quy ước sổ tay: đen = sự kiện, đỏ = ý kiến)."""
import math

def ring(cx, cy, r, n=48, a0=0):
    return [[cx + r * math.cos(a0 + 6.2832 * i / n), cy + r * math.sin(a0 + 6.2832 * i / n)] for i in range(n + 1)]

TAGLINE = 'Đồng hồ và lịch sử hình thành|của những thương hiệu đứng sau nó'   # dòng mô tả dưới tên kênh; '|' = xuống dòng

def wrap(t):   # không có '|' thì tự ngắt đôi ở khoảng trắng gần giữa câu (câu dài hơn 28 ký tự)
    if '|' in t: return [x.strip() for x in t.split('|')][:2]
    if len(t) <= 28: return [t]
    sp = [i for i, c in enumerate(t) if c == ' ']; i = min(sp, key=lambda i: abs(i - len(t) / 2)); return [t[:i], t[i + 1:]]

def intro(name, tagline=None):
    I = []; add = I.append
    cx, cy = 540, 640
    # đồng hồ đeo tay (nhìn thẳng mặt trước): vỏ, viền, vạch giờ, dây, núm, kim
    add(dict(k='circle', t0=0.5, t1=1.5, ctr=[cx, cy], rx=215, ry=215, w=8))
    add(dict(k='circle', t0=1.4, t1=2.1, ctr=[cx, cy], rx=182, ry=182, w=5))
    for h in range(12):
        a = h * math.pi / 6 - math.pi / 2; r0, r1 = (140, 172) if h % 3 == 0 else (155, 172)
        add(dict(k='path', t0=2.1 + h * 0.07, t1=2.1 + h * 0.07 + 0.12, w=7 if h % 3 == 0 else 4.5,
                 pts=[[cx + r0 * math.cos(a), cy + r0 * math.sin(a)], [cx + r1 * math.cos(a), cy + r1 * math.sin(a)]]))
    add(dict(k='path', t0=3.0, t1=3.5, w=7, pts=[[cx - 100, cy - 205], [cx - 78, cy - 380], [cx + 78, cy - 380], [cx + 100, cy - 205]]))
    add(dict(k='path', t0=3.0, t1=3.5, w=7, pts=[[cx - 100, cy + 205], [cx - 78, cy + 380], [cx + 78, cy + 380], [cx + 100, cy + 205]]))
    add(dict(k='path', t0=3.5, t1=3.8, w=7, pts=[[cx + 213, cy - 30], [cx + 250, cy - 30], [cx + 250, cy + 30], [cx + 213, cy + 30]]))
    add(dict(k='path', t0=3.7, t1=4.0, w=9, pts=[[cx, cy], [cx + 18, cy - 105]]))      # kim phút ~12 giờ 2 phút... chỉ 10:08 kiểu quảng cáo
    add(dict(k='path', t0=3.9, t1=4.2, w=9, pts=[[cx, cy], [cx - 82, cy - 52]]))
    add(dict(k='circle', t0=4.1, t1=4.3, ctr=[cx, cy], rx=9, ry=9, w=6))
    # tên kênh + gạch đỏ dưới "Watch"
    add(dict(k='text', t0=4.3, t1=5.3, text=name + ' Watch', x=cx, y=1150, s=130, c='black', a='center'))
    add(dict(k='wave', t0=5.3, t1=5.9, c='red', w=7, **{'from': [cx - 215, 1190], 'to': [cx + 330, 1190]}))
    # tagline
    for i, line_ in enumerate(wrap(tagline or TAGLINE)):
        add(dict(k='text', t0=5.6 + i * 0.9, t1=6.6 + i * 0.9, text=line_, x=cx, y=1290 + i * 75, s=56, c='black', a='center'))
    # nhà máy → đồng hồ nhỏ (thương hiệu → sản phẩm)
    fx, fy = 330, 1610
    add(dict(k='path', t0=7.0, t1=7.9, w=6, pts=[[fx - 90, fy + 70], [fx - 90, fy - 10], [fx - 45, fy - 50], [fx - 45, fy - 10], [fx, fy - 50], [fx, fy - 10], [fx + 45, fy - 50],
                                              [fx + 45, fy + 70], [fx - 90, fy + 70]]))
    add(dict(k='path', t0=7.8, t1=8.1, w=6, pts=[[fx + 5, fy - 40], [fx + 5, fy - 120], [fx + 35, fy - 120], [fx + 35, fy - 40]]))
    add(dict(k='curve', t0=8.0, t1=8.4, w=4, c='red', pts=[[fx + 20, fy - 135], [fx + 55, fy - 165], [fx + 25, fy - 195]]))
    add(dict(k='path', t0=8.3, t1=8.9, w=6, c='red', pts=[[470, fy + 10], [620, fy + 10]]))
    add(dict(k='path', t0=8.8, t1=9.0, w=6, c='red', pts=[[595, fy - 15], [620, fy + 10], [595, fy + 35]]))
    wx = 770
    add(dict(k='circle', t0=8.9, t1=9.5, ctr=[wx, fy + 10], rx=62, ry=62, w=6))
    add(dict(k='path', t0=9.4, t1=9.8, w=5, pts=[[wx, fy + 10], [wx + 4, fy - 32]]))
    add(dict(k='path', t0=9.6, t1=9.9, w=5, pts=[[wx, fy + 10], [wx + 30, fy + 22]]))
    add(dict(k='path', t0=9.5, t1=9.9, w=5, pts=[[wx - 22, fy - 52], [wx - 18, fy - 100], [wx + 18, fy - 100], [wx + 22, fy - 52]]))
    return dict(dur=11.0, items=I, second_hand=dict(ctr=[cx, cy], r=130, t0=4.4))

def outtro(name):
    I = []; add = I.append
    cx = 540
    add(dict(k='text', t0=0.5, t1=1.9, text='Thích câu chuyện này?', x=cx, y=330, s=96, c='black', a='center'))
    # ngón cái giơ lên
    tx, ty = 540, 700
    add(dict(k='path', t0=1.9, t1=3.0, w=8, pts=[[tx - 150, ty - 10], [tx - 70, ty - 10], [tx - 20, ty - 120], [tx + 5, ty - 190], [tx + 55, ty - 180], [tx + 70, ty - 130], [tx + 40, ty - 40],
                                              [tx + 160, ty - 40], [tx + 178, ty + 10], [tx + 155, ty + 40], [tx + 170, ty + 85], [tx + 145, ty + 115], [tx + 150, ty + 150], [tx + 120, ty + 175],
                                              [tx - 30, ty + 175], [tx - 70, ty + 150], [tx - 150, ty + 145], [tx - 150, ty - 10]]))
    add(dict(k='path', t0=2.9, t1=3.2, w=6, pts=[[tx - 70, ty - 10], [tx - 70, ty + 150]]))
    add(dict(k='text', t0=3.2, t1=3.8, text='Like', x=tx, y=ty + 300, s=110, c='red', a='center'))
    add(dict(k='burst', t0=3.8, t1=4.2, c='red', w=6, ctr=[tx + 20, ty - 20], r0=250, r1=300, n=9))
    # nút Subscribe + chuông
    bx0, by0, bx1, by1 = 150, 1180, 790, 1340
    add(dict(k='text', t0=4.4, t1=5.2, text='và', x=cx, y=1090, s=64, c='black', a='center'))
    add(dict(k='rect', t0=5.1, t1=5.9, r=[bx0, by0, bx1, by1], w=7))
    add(dict(k='hatch', t0=6.0, t1=6.9, c='red', w=4, r=[bx0 + 12, by0 + 12, bx1 - 12, by1 - 12], gap=38))
    add(dict(k='text', t0=6.6, t1=7.3, text='Subscribe', x=(bx0 + bx1) / 2, y=1290, s=100, c='black', a='center', halo=1))
    # chuông
    bl = 905; bt = 1190
    add(dict(k='path', t0=7.2, t1=7.9, w=7, pts=[[bl - 55, bt + 120], [bl - 45, bt + 40], [bl - 20, bt + 5], [bl + 20, bt + 5], [bl + 45, bt + 40], [bl + 55, bt + 120], [bl - 55, bt + 120]]))
    add(dict(k='path', t0=7.8, t1=8.0, w=7, pts=[[bl - 18, bt + 140], [bl + 18, bt + 140]]))
    add(dict(k='curve', t0=8.0, t1=8.2, w=5, c='red', pts=[[bl - 75, bt + 30], [bl - 95, bt + 70], [bl - 80, bt + 110]]))
    add(dict(k='curve', t0=8.0, t1=8.2, w=5, c='red', pts=[[bl + 75, bt + 30], [bl + 95, bt + 70], [bl + 80, bt + 110]]))
    add(dict(k='text', t0=8.5, t1=9.6, text='để không lỡ câu chuyện tiếp theo', x=cx, y=1480, s=60, c='black', a='center'))
    add(dict(k='text', t0=9.7, t1=10.7, text=name + ' Watch', x=cx, y=1640, s=84, c='red', a='center', r=-0.02))
    return dict(dur=12.5, items=I, click=[3.8, 6.0], ding=[8.0])

# Bản ngắn, nhẹ (~3-4 s): không vẽ từng nét nữa; mỗi nhóm hình đã vẽ sẵn, hiện lên mềm theo thứ tự (mốc t0 của bản vẽ gốc gom thành nhóm).
GROUPS = {'intro': ([(4.3, 0.2), (5.5, 1.0), (7.0, 1.8)], 4.2),          # (t0 gốc < ngưỡng -> giây hiện); bỏ nhóm nhà máy (t0 >= 7.0)
          'outtro': ([(3.8, 0.3), (4.4, 1.9), (8.5, 2.5), (9.7, 3.3), (99, 4.05)], 6.0)}   # outtro khớp lời (voice vào 0,3 s): "ấn thích" 1,98 · "theo dõi" 2,62 · "Cảm ơn bạn" 4,0
def scene(m, name, tagline=None):
    d = intro(name, tagline) if m == 'intro' else outtro(name); g, dur = GROUPS[m]; items = []
    for it in d['items']:
        if m == 'intro' and it['t0'] >= 7.0: continue
        at = next(v for th, v in g if it['t0'] < th)
        it['t0'] = it['t1'] = at; items.append(it)
    d.update(items=items, dur=dur, appear=True, fade=1.0 if m == 'intro' else 0.5, soft=0.3 if m == 'intro' else 1.0)   # soft: hệ số âm lượng SFX
    d['click'] = [2.0, 2.65] if m == 'outtro' else []; d['ding'] = [2.9] if m == 'outtro' else []
    if d.get('second_hand'): d['second_hand']['t0'] = 0.8
    return d

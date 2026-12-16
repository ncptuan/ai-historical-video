"""Công cụ vẽ hình tay ở hai rìa khung ngang 1920×1080 (YouTube); hình của từng tập nằm ở episodes/scenario/<ID>/side_scenes.py. Phần giữa (x 656–1264) là video dọc, nên chỉ vẽ ở
trái (x 60–600) và phải (x 1320–1860). Mực đen = sự kiện/số liệu; mực đỏ = nhấn. Chữ chỉ nhắc lại điều chương đã nói (không thêm dữ kiện).
Mỗi hình vẽ lần lượt (draw-on) trong ~14 s đầu chương rồi đứng yên. File tập dùng: `from side_lib import S, bar, ring`, định nghĩa ch1..chN (mỗi hàm trả `s.I`) và `SCENES = {'01': ch1, ...}`."""
import math

def ring(cx, cy, r, n=48, a0=0):
    return [[cx + r * math.cos(a0 + 6.2832 * i / n), cy + r * math.sin(a0 + 6.2832 * i / n)] for i in range(n + 1)]

class S:
    def __init__(s): s.I = []; s.t = 0.8
    def p(s, pts, d=0.4, c='black', w=7, k='path'): s.I.append(dict(k=k, t0=s.t, t1=s.t + d, pts=pts, c=c, w=w)); s.t += d
    def circ(s, cx, cy, r, d=0.7, c='black', w=7): s.I.append(dict(k='circle', t0=s.t, t1=s.t + d, ctr=[cx, cy], rx=r, ry=r, c=c, w=w)); s.t += d
    def rect(s, x0, y0, x1, y1, d=0.6, c='black', w=7): s.I.append(dict(k='rect', t0=s.t, t1=s.t + d, r=[x0, y0, x1, y1], c=c, w=w)); s.t += d
    def hatch(s, x0, y0, x1, y1, gap=22, d=0.8, c='red', w=4): s.I.append(dict(k='hatch', t0=s.t, t1=s.t + d, r=[x0, y0, x1, y1], gap=gap, c=c, w=w)); s.t += d
    def text(s, x, y, txt, size=56, c='black', a='center', d=0.7, r=0): s.I.append(dict(k='text', t0=s.t, t1=s.t + d, text=txt, x=x, y=y, s=size, c=c, a=a, r=r)); s.t += d
    def gap(s, d=0.5): s.t += d

def bar(s, x, base, w, h, c='black'):   # cột có nét tô chéo nhẹ
    s.rect(x, base - h, x + w, base, d=0.5, c=c); 

K = 0.66   # thu nhỏ hình quanh tâm mỗi rìa (trái x=330, phải x=1590; y=540) để phần giữa nổi bật
def shrink(I, k=K):
    def X(x, z): return z + (x - z) * k
    def Y(y): return 540 + (y - 540) * k
    out = []
    for it in I:
        it = dict(it); ref = it['x'] if it['k'] == 'text' else (it['ctr'][0] if 'ctr' in it else (it['r'][0] + it['r'][2]) / 2 if 'r' in it else (it['from'][0] if 'from' in it else it['pts'][0][0]))
        z = 330 if ref < 960 else 1590
        if it['k'] == 'text': it['x'], it['y'], it['s'] = X(it['x'], z), Y(it['y']), round(it['s'] * k)
        else:
            it['w'] = max(4.5, it.get('w', 6.5) * (k + 0.2))
            if 'ctr' in it: it['ctr'] = [X(it['ctr'][0], z), Y(it['ctr'][1])]; it['rx'] *= k; it['ry'] = it.get('ry', it['rx'] / k) * k
            if 'r' in it: x0, y0, x1, y1 = it['r']; it['r'] = [X(x0, z), Y(y0), X(x1, z), Y(y1)]
            if 'gap' in it: it['gap'] = max(10, it['gap'] * k)
            if 'pts' in it: it['pts'] = [[X(a, z), Y(b)] for a, b in it['pts']]
            if 'from' in it: it['from'] = [X(it['from'][0], z), Y(it['from'][1])]; it['to'] = [X(it['to'][0], z), Y(it['to'][1])]
        out.append(it)
    return out

def scene(builder):
    """builder() trả danh sách item; trả về dữ liệu cảnh (đã thu nhỏ) cho side.html."""
    I = shrink(builder())
    return dict(items=I, dur=round(max([i['t1'] for i in I] or [0]) + 1.5, 2), fade=0.5)

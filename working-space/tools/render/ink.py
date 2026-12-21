"""Thư viện nét vẽ độc lập trên giấy (`ink`) cho chapters.json. Dùng chung mọi tập.
Mỗi tập có một file `doodles.py` trong thư mục chương, khai báo nội dung bằng thư viện này:

    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../tools/render'))
    from ink import Ink
    ink = Ink(os.path.dirname(os.path.abspath(__file__)))
    g = ink.group('gA', '01-3', h=270)          # mảng giấy trống, dưới mọi thứ đang nằm trên bàn
    g.text('01-3', 0.7, 'chữ viết tay', 0, -45, 60)            # (câu, giây từ đầu câu, chữ, x, y, cỡ, màu='black'|'red')
    g.shape('01-3', 2.5, 'wave', 0.6, 'red', **{'from': [-250, 90], 'to': [250, 90]})
    g.clear_at('01-4')                           # nhóm rời bàn đầu câu 01-4
    ink.cam(['01-3'])                            # camera 'ink' khung theo nhóm; frame=[id…] để khung cả ảnh
    ink.save()

Toạ độ trong nhóm: gốc ở tâm nhóm (rộng w=960, cao h), y xuống dưới.

HÌNH (g.shape(line, giây, tên, thời_lượng, màu, **tham_số)):
  Cũ:  line(from,to), arrow(from,to), curve(pts=[a,ctrl,b]), wave(from,to), circle(ctr,rx,ry), rect(r=[x0,y0,x1,y1]),
       cross(r), path(pts), watch(ctr,r), bank(ctr,sc).
  Mới (2026-12-21, chủ kênh muốn vẽ nhiều và đa dạng hơn; ctr là tâm, sc là tỉ lệ, mặc định 1, cao khoảng 100-180 px):
       person(ctr,sc)         người que (nhân vật: giám đốc, thợ, khách, thanh tra)
       factory(ctr,sc)        nhà máy: mái răng cưa, ống khói, khói, cửa sổ
       house(ctr,sc)          nhà / trụ sở nhỏ
       coin(ctr,r)            đồng xu (không ký hiệu tiền tệ, để khỏi sai nghĩa); stack(ctr,r,n) chồng xu
       document(ctr,sc)       tờ văn bản có góc gấp và dòng chữ giả (hợp đồng, quyết định, thông cáo)
       gear(ctr,r,n)          bánh răng (cơ chế, sản xuất, bộ máy)
       question(ctr,sc)       dấu hỏi (câu hỏi gửi người xem, nghi vấn)
       check(ctr,sc)          dấu tích
       magnifier(ctr,r)       kính lúp (điều tra, soi kỹ)
       clock(ctr,r,hour,min)  đồng hồ tròn 12 vạch, đặt giờ bằng hour/min (mốc thời gian, thời hạn)
       timeline(from,to,ticks) trục thời gian có mũi tên và vạch mốc (ticks = tỉ lệ 0..1); chữ mốc thêm bằng g.text
       scales(ctr,sc,tilt)    cái cân; tilt (độ, dương = phải nặng hơn) để so hai bên
       star(ctr,r)            ngôi sao nhấn mạnh
       bolt(ctr,sc)           tia chớp (cú sốc, khủng hoảng)
       brace(from,to,bulge)   ngoặc nhọn dọc gộp nhiều ý

HÀM TIỆN (đều dựa trên text/shape, API cũ không đổi):
  g.icon(line, giây, 'person', (x, y), sc=1, dur=0.9, c='black')   vẽ một hình mới tại (x, y); coin/stack/gear/clock/magnifier/star dùng r=
  g.node(line, giây, 'Swatch', x, y, w=250, h=110, c='black')      ô chữ nhật có chữ ở giữa (sơ đồ khối)
  g.link(line, giây, (x0, y0), (x1, y1), c='black', dur=0.5)       mũi tên nối hai ô, hai hình
  g.timeline(line, giây, y, x0, x1, [(tỉ_lệ, 'nhãn', giây_lệch), ...])   trục thời gian kèm nhãn từng mốc

MẬT ĐỘ (luật R6.1, 2026-12-21): mỗi chương phải có nhiều nét vẽ, không chỉ khoanh trên ảnh. Tối thiểu: (a) 3-4 giây đầu chương
có thứ để nhìn (hình, chữ, ảnh), không giấy trắng; (b) mọi câu >5 giây nằm trên giấy trống có ít nhất một nét; (c) khoảng 1 hình vẽ
(người, vật, sơ đồ) trên 3-4 câu kể; (d) quan hệ (ai làm gì với ai) vẽ bằng ô + mũi tên thay vì chỉ nói. Số và năm trên hình phải có trong claim; hình không dựa số liệu ghi 'hình phác'.
Chữ không được đè lên ảnh evidence; hình vẽ đặt ở mảng giấy trống của nhóm.

Mốc giây lấy từ words.json (start của từ khoá trừ ~0.1 s). Chạy lại được: xoá nét cũ (đánh dấu ink) rồi vẽ lại.
retime.py / apply_alignment.py không biết `ink`: chạy lại doodles.py sau chúng."""
import json, os

class Group:
    def __init__(s, ink, gid, line, h, w):
        s.ink, s.id, s.h, s.w = ink, gid, h, w
        start = ink.L[line]['audio']['start']; s.items = []
        ink.L[line].setdefault('ink', []).append({'id': gid, 'start': start, 'w': w, 'h': h, 'items': s.items})
    def _add(s, line, off, dur, it):
        t0 = s.ink.L[line]['audio']['start'] + off
        it.update(t0=round(t0, 2), t1=round(t0 + dur, 2)); s.items.append(it)
        s.ink.L[s.ink.line_at(t0)]['sfx'].append({'sound': 'pen', 'at': round(t0, 2), 'dur': round(dur, 2), 'ink': True})
    def text(s, line, off, txt, x, y, size=56, c='black', a='center', dur=None, r=0):
        s._add(line, off, dur or max(0.5, 0.07 * len(txt)), {'k': 'text', 'text': txt, 'x': x, 'y': y, 's': size, 'c': c, 'a': a, 'r': r})
    def shape(s, line, off, k, dur=0.7, c='black', **kw):
        s._add(line, off, dur, {'k': k, 'c': c, **kw})
    # ---- hàm tiện (2026-12-21): hình vẽ, ô chữ, mũi tên, trục thời gian
    def icon(s, line, off, kind, at, dur=0.9, c='black', **kw):
        """vẽ một hình (person, factory, house, document, question, check, bolt, scales dùng sc=; coin, stack, gear, clock, magnifier, star dùng r=)"""
        s.shape(line, off, kind, dur, c, ctr=list(at), **kw)
    def node(s, line, off, label, x, y, w=250, h=110, c='black', size=46):
        """ô chữ nhật (sơ đồ khối) có chữ ở giữa; chữ viết sau khi khung vẽ xong"""
        s.shape(line, off, 'rect', 0.6, c, r=[x - w / 2, y - h / 2, x + w / 2, y + h / 2])
        s.text(line, off + 0.55, label, x, y + size * 0.3, size, c)
    def link(s, line, off, a, b, c='black', dur=0.5):
        """mũi tên nối hai ô hoặc hai hình"""
        s.shape(line, off, 'arrow', dur, c, **{'from': list(a), 'to': list(b)})
    def timeline(s, line, off, y, x0, x1, marks, c='black', size=40, step=0.5):
        """trục thời gian ngang tại y; marks = [(tỉ_lệ 0..1, 'nhãn', giây_lệch_từ_off), ...]; nhãn viết dưới vạch mốc (không đè ảnh)"""
        s.shape(line, off, 'timeline', 0.8, c, **{'from': [x0, y], 'to': [x1, y], 'ticks': [m[0] for m in marks]})
        for i, m in enumerate(marks):
            s.text(line, off + (m[2] if len(m) > 2 else 0.8 + i * step), m[1], x0 + (x1 - x0) * m[0], y + 52, size, c)
    def clear_at(s, line, off=0.0):
        s.ink.L[line]['clear'].append({'evidence': s.id, 'at': round(s.ink.L[line]['audio']['start'] + off, 2), 'how': 'fade', 'ink': True})

class Ink:
    def __init__(s, section):
        s.file = os.path.join(section, 'chapters.json'); s.d = json.load(open(s.file))
        s.ch = s.d['chapters'][0]; s.L = {l['id']: l for l in s.ch['lines']}; s.order = [l['id'] for l in s.ch['lines']]
        for l in s.ch['lines']:
            l.pop('ink', None); l.pop('frame', None)
            l['sfx'] = [x for x in l['sfx'] if not x.get('ink')]
            l['clear'] = [c for c in l['clear'] if not c.get('ink')]
            l['flags'] = [f for f in l['flags'] if not f.startswith('nét vẽ:')]
        s.groups = []
    def line_at(s, t):
        k = s.order[0]
        for i in s.order:
            if s.L[i]['audio']['start'] <= t + 1e-6: k = i
        return k
    def group(s, gid, line, h, w=960):
        s.groups.append((gid, line)); return Group(s, gid, line, h, w)
    def clear_pic(s, line, ev):   # ảnh rời bàn (fade) đầu câu
        s.L[line]['clear'].append({'evidence': ev, 'at': s.L[line]['audio']['start'], 'how': 'fade', 'ink': True})
    def cam(s, lines, mode='ink', frame=None):
        for i in lines:
            s.L[i]['camera'] = mode
            if frame: s.L[i]['frame'] = frame
    def save(s):
        for gid, ln in s.groups: s.L[ln]['flags'].append(f'nét vẽ: nhóm {gid} (mực độc lập trên giấy)')
        for l in s.ch['lines']: l['sfx'].sort(key=lambda x: x['at'])
        json.dump(s.d, open(s.file, 'w'), ensure_ascii=False, indent=1)
        print('ok', len(s.groups), 'nhóm,', sum(len(g['items']) for l in s.ch['lines'] for g in l.get('ink', [])), 'nét')

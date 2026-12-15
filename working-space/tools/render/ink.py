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
Hình: line, arrow, curve(pts=[a,ctrl,b]), wave, circle(ctr,rx,ry), rect(r=[x0,y0,x1,y1]), cross(r), path(pts), watch(ctr,r), bank(ctr,sc).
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

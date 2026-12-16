#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy cho chương 05 của PS-01 (thư viện: tools/render/ink.py). Chạy lại được.
Đen = dẫn truyện; đỏ = ý kiến / câu hỏi / nhắc của mình. `off` = giây từ đầu câu (words.json).
Chạy SAU retime.py, apply_alignment.py, boxes.py; rồi build_part.py <section> --all"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
import json
_f = os.path.join(HERE, 'chapters.json'); _d = json.load(open(_f))
for _l in _d['chapters'][0]['lines']:           # một số câu thiếu khoá rỗng
    for _k in ('clear', 'sfx', 'flags', 'lands', 'marks'): _l.setdefault(_k, [])
json.dump(_d, open(_f, 'w'), ensure_ascii=False, indent=1)
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam

# 05-3..6: "cắt mạnh", 1.600 → 284, chưa đầy 1/5
g = G('gCut', '05-3', h=420)
g.text('05-3', 0.0, 'CẮT', 0, -110, 130, dur=0.5)
g.shape('05-3', 0.3, 'wave', 0.4, **{'from': [-190, -30], 'to': [190, -30]})
g.shape('05-4', 0.0, 'wave', 0.35, **{'from': [-170, -5], 'to': [170, -10]})
g.text('05-5', 0.1, '1.600', -260, 100, 80, dur=0.6)
g.shape('05-5', 1.0, 'arrow', 0.45, **{'from': [-120, 100], 'to': [30, 100]})
g.text('05-5', 1.62, '284', 190, 100, 80, dur=0.6)
g.text('05-6', 0.95, '< 1/5', 0, 195, 74, dur=0.6)
g.clear_at('05-7')

# 05-12..14: ETA bán máy; dồn làm máy về một chỗ = doanh thu thật (đỏ = ý của mình)
g = G('gHub', '05-12', h=560)
g.text('05-12', 0.0, 'ETA', -300, -150, 84, dur=0.4)
g.text('05-12', 0.34, 'bán máy', -50, -225, 44, dur=0.5)
g.shape('05-12', 0.5, 'arrow', 0.8, **{'from': [-170, -150], 'to': [100, -150]})
g.text('05-12', 1.5, 'hãng khác', 290, -150, 56, dur=0.5)
g.text('05-14', 1.1, 'dồn làm máy về một chỗ', 0, -10, 50, 'red', dur=1.3)
g.shape('05-14', 2.4, 'arrow', 0.4, 'red', **{'from': [0, 30], 'to': [0, 100]})
g.text('05-14', 3.0, 'doanh thu thật', 0, 175, 64, 'red', dur=0.9)
g.shape('05-14', 3.85, 'wave', 0.4, 'red', **{'from': [-230, 215], 'to': [230, 215]})
g.clear_at('05-15')
cam(['05-14'])

# 05-16: hai nguồn, hai năm
g = G('gYear', '05-16', h=300)
g.text('05-16', 2.9, 'trang hãng', -250, -110, 40, dur=0.5)
g.text('05-16', 3.98, '1985', -250, -20, 90, dur=0.5)
g.text('05-16', 4.55, '≠', 0, -20, 90, dur=0.3)
g.text('05-16', 4.6, 'laudatio 1996', 210, -110, 40, dur=0.5)
g.text('05-16', 5.02, '1986', 210, -20, 90, dur=0.5)
g.clear_at('05-17')

# 05-17..18: Hayek ký cắt mẫu? (đỏ)
g = G('gHayek', '05-17', h=420)
g.text('05-17', 0.3, 'Hayek ký cắt mẫu?', 0, -70, 66, 'red', dur=1.5)
g.text('05-18', 0.45, 'chưa có nguồn nào nói vậy', 0, 90, 50, 'red', dur=1.4)
g.shape('05-18', 1.9, 'wave', 0.5, 'red', **{'from': [-330, 128], 'to': [330, 128]})
g.clear_at('05-19')

# 05-19..21: cái gì kéo Omega có lãi?
g = G('gWhy', '05-19', h=560)
g.text('05-19', 0.9, 'vì sao có lãi?', 0, -225, 60, 'red', dur=1.1)
g.text('05-20', 1.1, 'giảm số mẫu', -250, -125, 54, dur=0.8)
g.text('05-20', 2.6, '+ hợp lý hoá', -250, -50, 50, dur=0.8)
g.shape('05-20', 3.2, 'arrow', 0.4, **{'from': [-30, -85], 'to': [110, -85]})
g.text('05-20', 3.5, 'có lãi', 260, -85, 64, dur=0.45)
g.text('05-21', 0.2, 'nghiêng về: cắt mẫu', 0, 75, 54, 'red', dur=1.2)
g.shape('05-21', 1.5, 'wave', 0.4, 'red', **{'from': [-290, 105], 'to': [290, 105]})
g.text('05-21', 2.1, 'Swatch cứu ngành?', 0, 195, 54, 'red', dur=1.0)
g.clear_at('05-22')

# 05-22: rào đón (đỏ); 05-23: Tissot · Longines chưa có số (nhóm riêng nhỏ, camera "out" để thấy cả ảnh lẫn chữ)
g = G('gLimit', '05-22', h=420)
g.text('05-22', 0.5, '1 hãng · 1 nguồn', 0, -140, 62, 'red', dur=1.2)
g.text('05-22', 5.1, 'chưa phải bằng chứng', 0, -30, 52, 'red', dur=1.2)
g.text('05-22', 6.3, 'cùng năm ≠ vì cắt', 0, 80, 56, 'red', dur=1.2)
g.clear_at('05-23')
g = G('gLimit2', '05-23', h=240)
g.text('05-23', 0.9, 'Tissot · Longines:', 0, -40, 54, 'red', dur=1.0)
g.text('05-23', 2.8, 'chưa có số', 0, 55, 62, 'red', dur=0.7)
g.clear_at('05-24')
cam(['05-23'], 'out')

# 05-24..25: bài học (đỏ)
g = G('gLesson', '05-24', h=520)
g.text('05-24', 2.3, 'cắt bớt', 0, -150, 84, 'red', dur=0.6)
g.text('05-24', 2.9, 'có thể quan trọng hơn tưởng', 0, -60, 46, 'red', dur=1.4)
g.text('05-25', 1.9, 'trước món mới', -250, 100, 56, 'red', dur=0.9)
g.shape('05-25', 3.1, 'arrow', 0.4, 'red', **{'from': [-70, 100], 'to': [60, 100]})
g.text('05-25', 3.6, 'bỏ món cũ nào?', 240, 100, 56, 'red', dur=0.9)
g.shape('05-25', 4.4, 'rect', 0.7, 'red', r=[-460, 20, 460, 185])
g.clear_at('05-26')

# 05-26..27: câu hỏi cho người xem (đỏ)
g = G('gYou', '05-26', h=480)
g.text('05-26', 0.55, '?', 0, -110, 150, 'red', dur=0.4)
g.text('05-27', 1.1, 'món nào giữ', 0, 50, 66, 'red', dur=0.9)
g.text('05-27', 2.3, 'chỉ vì đã quen?', 0, 150, 66, 'red', dur=0.8)
g.shape('05-27', 2.9, 'wave', 0.35, 'red', **{'from': [-260, 190], 'to': [260, 190]})
cam(['05-26', '05-27'])
ink.save()

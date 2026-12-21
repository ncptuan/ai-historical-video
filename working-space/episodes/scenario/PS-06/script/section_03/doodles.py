#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy cho chương 03 của PS-06 (thư viện: tools/render/ink.py). Chạy lại được.
Mực đen = dẫn truyện; mực đỏ = ý kiến / câu hỏi của mình. `off` = giây từ đầu câu (words.json).
Chạy SAU retime.py/apply_alignment.py. Không dùng ký tự ✗ → ≠ (font không có)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
import json
# Ink() xoá `frame` của mọi câu; giữ lại frame của kế hoạch cho các câu không do cam() đặt.
_old = {l['id']: l.get('frame') for l in json.load(open(os.path.join(HERE, 'chapters.json')))['chapters'][0]['lines']}
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam

# 03-1: câu hỏi mở chương (bàn trống)
g = G('i03_001', '03-1', h=300)
g.icon('03-1', 0.1, 'person', (-400, 0), dur=0.8, sc=0.9)
g.icon('03-1', 1.5, 'question', (400, 0), dur=0.8, c='red', sc=1.0)
g.text('03-1', 0.3, 'Swatch có quyền', 0, -70, 64, 'red')
g.text('03-1', 0.9, 'ngừng bán?', 0, 25, 96, 'red')
g.shape('03-1', 2.1, 'wave', 0.6, 'red', **{'from': [-230, 85], 'to': [230, 80]})
g.clear_at('03-2')
cam(['03-1'], 'ink', ['i03_001'])

# 03-11: Swatch cân nhắc kiện (dưới e39, e48)
g = G('i03_011', '03-11', h=260)
g.text('03-11', 0.2, 'Swatch: cân nhắc', 0, -50, 54)
g.text('03-11', 1.0, 'kiện đòi bồi thường', 0, 35, 62)
g.icon('03-11', 1.0, 'document', (410, 0), dur=0.8, sc=0.6)
g.shape('03-11', 1.9, 'wave', 0.5, 'black', **{'from': [-260, 80], 'to': [260, 76]})
g.clear_at('03-12')
cam(['03-11'], 'ink', ['e48', 'i03_011'])

# 03-12: ngày quyết định cuối (dưới e12)
g = G('i03_012', '03-12', h=330)
g.shape('03-12', 0.2, 'timeline', 0.8, 'black', **{'from': [-330, -125], 'to': [330, -125], 'ticks': [0.8]})
g.text('03-12', 0.5, '13.7.2020', 200, -55, 70)
g.text('03-12', 3.1, 'COMCO: quyết định cuối', 0, 55, 54)
g.shape('03-12', 4.2, 'wave', 0.4, 'black', **{'from': [-300, 100], 'to': [300, 96]})
g.clear_at('03-13')
cam(['03-12'], 'ink', ['e12', 'i03_012'])

# 03-16: câu trả lời gộp (dưới e40)
g = G('i03_016', '03-16', h=330)
g.text('03-16', 0.4, 'gộp các quyết định của COMCO:', 0, -105, 46)
g.text('03-16', 4.5, 'không tự do ngừng bán', 0, -20, 58)
g.text('03-16', 6.7, 'nhưng cuối cùng: được', 0, 80, 64)
g.icon('03-16', 4.3, 'scales', (400, -20), dur=1.0, sc=0.8, tilt=0)
g.shape('03-16', 7.2, 'wave', 0.6, 'black', **{'from': [-320, 125], 'to': [320, 120]})
g.clear_at('03-17')
cam(['03-16'], 'ink', ['e40', 'i03_016'])

# 03-21: câu hỏi chuyển đoạn (dưới e02, e39@2)
g = G('i03_021', '03-21', h=240)
g.text('03-21', 0.2, 'hai bên đo cái gì?', 0, 0, 78, 'red')
g.icon('03-21', 0.3, 'magnifier', (410, 0), dur=0.9, r=40)
g.shape('03-21', 1.1, 'wave', 0.5, 'red', **{'from': [-290, 55], 'to': [290, 50]})
g.clear_at('03-22')
cam(['03-21'], 'ink', ['e39@2', 'i03_021'])

# 03-27: câu hỏi của mình (bàn trống)
g = G('i03_027', '03-27', h=300)
g.text('03-27', 0.4, 'theo mình:', 0, -75, 60, 'red')
g.text('03-27', 1.1, 'quyền ngừng bán?', 0, 20, 76, 'red')
g.icon('03-27', 0.2, 'scales', (410, -10), dur=1.0, c='red', sc=0.6)
g.shape('03-27', 2.3, 'wave', 0.4, 'red', **{'from': [-330, 80], 'to': [330, 76]})
g.clear_at('03-28')
cam(['03-27'], 'ink', ['i03_027'])

# 03-30: giới hạn kết luận (bàn trống)
g = G('i03_030', '03-30', h=420)
g.text('03-30', 0.8, '1 vụ', -290, -110, 70, 'red')
g.text('03-30', 1.6, '1 hãng', 0, -110, 70, 'red')
g.text('03-30', 2.5, '1 cơ quan', 290, -110, 70, 'red')
g.text('03-30', 3.7, 'không phải luật chung', 0, 50, 70, 'red')
g.shape('03-30', 4.7, 'wave', 0.5, 'red', **{'from': [-360, 100], 'to': [360, 96]})
g.clear_at('03-31')
cam(['03-30'], 'ink', ['i03_030'])

# 03-36: chưa thấy gì mới về Nivarox (dưới e22)
g = G('i03_036', '03-36', h=300)
g.text('03-36', 0.9, 'đến 12.2022:', 0, -80, 62, 'red')
g.text('03-36', 2.6, 'chưa thấy gì mới', 0, 10, 70, 'red')
g.icon('03-36', 0.9, 'magnifier', (400, 0), dur=0.9, r=45)
g.text('03-36', 4.8, 'về Nivarox', 0, 100, 62, 'red')
g.clear_at('03-37')
cam(['03-36'], 'ink', ['e22', 'i03_036'])

# 03-37: câu hỏi kết chương (dưới e22)
g = G('i03_037', '03-37', h=260)
g.text('03-37', 0.4, 'chi tiết nhỏ quyết định', 0, -75, 52, 'red')
g.text('03-37', 3.8, 'ai trả lời?', 0, 30, 90, 'red')
g.icon('03-37', 0.3, 'gear', (-410, -60), dur=0.8, c='red', r=40)
g.icon('03-37', 3.9, 'question', (400, 40), dur=0.7, c='red', sc=0.7)
cam(['03-37'], 'ink', ['e22', 'i03_037'])

for _i, _f in _old.items():
    if _f and 'frame' not in L[_i]: L[_i]['frame'] = _f
ink.save()

#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy cho chương 02 của PS-01 (thư viện: tools/render/ink.py). Chạy lại được.
Dẫn truyện = mực đen; ý kiến/câu hỏi gửi người xem/lời rào đón = mực đỏ. Mốc `off` = giây từ đầu câu (words.json).
Chạy SAU retime.py/apply_alignment.py, rồi: build_part.py <section> --all"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam

# =============== 02-5..02-9: một tờ giấy viết song song tiếng Việt (ảnh e54 là tiếng Đức, không khoanh nữa) ===============
g = G('gMount', '02-5', h=560)
g.text('02-5', 0.0, 'Eiger ?', -230, -215, 56, dur=0.5)
g.text('02-5', 0.25, 'Jungfrau ?', 200, -215, 56, dur=0.6)
g.text('02-5', 0.8, 'chi tiết: mình không có', 0, -135, 46, 'red', dur=0.85)
g.text('02-6', 0.0, 'Mönch = thầy tu', 0, -40, 60, dur=1.3)
g.text('02-7', 0.0, 'khẩu hiệu: tất cả dưới', 0, 45, 50, dur=1.4)
g.text('02-7', 1.4, 'một chiếc áo thầy tu', 0, 105, 50, dur=1.3)
g.text('02-8', 0.0, 'Mönch = hợp nhất', 0, 190, 54, dur=1.2)
g.text('02-8', 1.3, 'Omega + Longines → một', 0, 250, 50, dur=1.7)
g.shape('02-9', 0.2, 'rect', 0.9, r=[-330, 285, 330, 375])
g.text('02-9', 0.2, 'ngân hàng chọn Mönch', 0, 330, 56, dur=1.5)
g.clear_at('02-10')
cam(['02-5', '02-6', '02-7', '02-8', '02-9'])

# =============== 02-11: "Ý ấy có trước hay sau cuộc họp thì chưa rõ." (2,43 s) ===============
g = G('gHayek', '02-11', h=360)
g.shape('02-11', 0.0, 'line', 0.4, **{'from': [-400, 0], 'to': [400, 0]})
g.shape('02-11', 0.1, 'line', 0.15, **{'from': [-120, -18], 'to': [-120, 18]})
g.text('02-11', 0.15, 'họp 1/1983', -120, -60, 44, dur=0.45)
g.text('02-11', 0.55, 'ý của Hayek: trước ? sau ?', 0, 80, 46, 'red', dur=1.1)
g.text('02-11', 1.75, 'chưa rõ', 0, 160, 60, 'red', dur=0.6)
g.clear_at('02-12')
cam(['02-11'])

# =============== 02-14: nợ → cổ phần (6,43 s) ===============
g = G('gDebt', '02-14', h=320)
g.text('02-14', 1.1, 'nợ → cổ phần', 0, -40, 56, dur=1.0)
g.text('02-14', 4.2, 'ngân hàng = chủ một phần', 0, 80, 50, dur=1.7)
g.clear_at('02-15')
cam(['02-14'], 'ink', ['e28', 'gDebt'])

# =============== 02-21..23: câu hỏi công bằng gửi người xem (đỏ) ===============
g = G('gFair', '02-21', h=640)
g.text('02-21', 0.0, 'xoá 90% vốn cổ đông cũ', 0, -230, 56, dur=1.7)
g.shape('02-21', 1.9, 'arrow', 0.6, **{'from': [0, -185], 'to': [0, -110]})
g.text('02-21', 3.2, 'cứu cả ngành', 0, -50, 56, dur=0.9)
g.text('02-21', 4.3, 'công bằng?', 0, 70, 96, 'red', dur=0.95)
g.text('02-22', 0.0, 'ngân hàng: nợ → vốn', -230, 190, 38, dur=1.3)
g.text('02-22', 1.75, 'cổ đông cũ: mất', 230, 190, 38, dur=1.2)
g.text('02-23', 0.0, 'bạn nghĩ sao?', 0, 275, 64, 'red', dur=0.8)
g.clear_at('02-24')
cam(['02-21', '02-22', '02-23'])

# =============== 02-24: hai khung nhập một (đỏ: quy ước gọi tên của người kể) ===============
g = G('gOne', '02-24', h=440)
g.shape('02-24', 0.0, 'rect', 0.4, r=[-380, -120, -120, -20])
g.text('02-24', 0.0, 'Longines', -250, -70, 42, dur=0.4)
g.shape('02-24', 0.2, 'rect', 0.4, r=[120, -120, 380, -20])
g.text('02-24', 0.2, 'Omega', 250, -70, 42, dur=0.4)
g.shape('02-24', 0.7, 'arrow', 0.4, **{'from': [-250, -10], 'to': [-60, 70], 'amp': 0})
g.shape('02-24', 0.8, 'arrow', 0.4, **{'from': [250, -10], 'to': [60, 70], 'amp': 0})
g.shape('02-24', 1.0, 'rect', 0.5, 'red', r=[-290, 90, 290, 190])
g.text('02-24', 1.1, 'tập đoàn hợp nhất', 0, 140, 46, 'red', dur=1.0)
g.clear_at('02-25')
cam(['02-24'])

# =============== 02-25..26: câu treo sang chương 3 (đỏ: câu hỏi gửi người xem) ===============
g = G('gWho', '02-25', h=420)
g.text('02-25', 0.0, 'Swatch', 0, -60, 130, dur=0.95)
g.text('02-26', 0.0, 'ai làm ra?', -190, 90, 66, 'red', dur=0.8)
g.text('02-26', 1.3, 'ai nhận công?', 190, 90, 66, 'red', dur=0.85)
cam(['02-25', '02-26'])

ink.save()

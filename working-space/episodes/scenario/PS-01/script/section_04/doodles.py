#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy cho chương 04 của PS-01 (thư viện: tools/render/ink.py). Chạy lại được.
Mực đen = dẫn truyện; mực đỏ = ý kiến / câu hỏi gửi người xem / lời rào đón. Mốc giây = từ đầu câu (words.json).
Chữ giấy chỉ là từ khoá và quan hệ; số duy nhất là 16 (c24), '100 đồng' ghi 'ví dụ' bằng mực đỏ.
Chạy SAU retime.py/apply_alignment.py, rồi: build_part.py <section> --all"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam

# 04-1: câu hỏi mở đầu (đỏ, gửi người xem, không số)
g = G('gQ', '04-1', h=340)
g.text('04-1', 1.0, 'hàng nhựa', 0, -90, 96, 'red', dur=0.9)
g.shape('04-1', 2.0, 'arrow', 0.4, 'red', **{'from': [0, -30], 'to': [0, 40]})
g.text('04-1', 2.45, '? % doanh thu', 0, 130, 90, 'red', dur=1.3)
g.clear_at('04-2')
cam(['04-1'])

# 04-2: lời hãng (rào đón đỏ)
g = G('gSpark', '04-2', h=340)
g.text('04-2', 0.7, 'theo hãng', 0, -100, 60, 'red', dur=0.6)
g.text('04-2', 1.4, 'tia lửa của ngành', 0, 10, 86, dur=1.2)
g.clear_at('04-3')
cam(['04-2'])

# 04-3: Donzé
g = G('gDonze', '04-3', h=340)
g.text('04-3', 0.4, 'sử gia Thụy Sĩ', 0, -90, 66, dur=0.9)
g.text('04-3', 1.3, 'Pierre-Yves Donzé', 0, 30, 84, dur=1.4)
g.clear_at('04-4')
cam(['04-3'])

# 04-5: gọi tắt
g = G('gDef', '04-5', h=240)
g.text('04-5', 0.6, '= hàng đồng hồ nhựa', 0, 0, 70, dur=1.5)
g.clear_at('04-6')
cam(['04-5'])

# 04-8: số này của cả hàng nhựa, không phải riêng Swatch
g = G('gCaveat', '04-8', h=440)
g.text('04-8', 0.9, 'cả hàng nhựa', 0, -100, 88, dur=1.0)
g.text('04-8', 2.2, '≠', 0, 10, 96, dur=0.4)
g.text('04-8', 3.0, 'riêng Swatch', 0, 130, 88, 'red', dur=0.8)
g.clear_at('04-9')
cam(['04-8'])

# 04-17: ví dụ 100 đồng -> 16 đồng
g = G('gHundred', '04-17', h=640)
g.text('04-17', 0.2, 'ví dụ cho dễ hình dung', 0, -230, 56, 'red', dur=1.1)
g.text('04-17', 1.4, 'cứ 100 đồng', 0, -90, 92, dur=0.8)
g.shape('04-17', 2.9, 'arrow', 0.4, **{'from': [0, -20], 'to': [0, 50]})
g.text('04-17', 3.55, '≈ 16 đồng', 0, 150, 100, dur=0.9)
g.clear_at('04-18')
cam(['04-17'])

# 04-20: ý kiến của mình (đỏ)
g = G('gOpinion', '04-20', h=440)
g.text('04-20', 0.1, 'theo mình', 0, -190, 54, 'red', dur=0.5)
g.text('04-20', 1.9, 'không nhỏ', 0, -60, 96, 'red', dur=0.7)
g.text('04-20', 3.0, 'không phải phần lớn', 0, 80, 84, 'red', dur=1.1)
g.clear_at('04-21')
cam(['04-20'])

# 04-21..23: hai cột số liệu / kết luận
g = G('gSplit', '04-21', h=560)
g.text('04-21', 0.2, 'Swatch cứu ngành?', 0, -210, 80, 'red', dur=1.1)
g.shape('04-22', 0.0, 'line', 0.4, **{'from': [0, -130], 'to': [0, 230]})
g.text('04-22', 0.15, 'số liệu', -230, -60, 72, dur=0.5)
g.shape('04-22', 0.75, 'arrow', 0.3, **{'from': [-230, -10], 'to': [-230, 55]})
g.text('04-22', 1.1, 'Donzé', -230, 140, 84, dur=0.55)
g.text('04-23', 0.1, 'kết luận', 230, -60, 72, 'red', dur=0.55)
g.shape('04-23', 0.7, 'arrow', 0.3, 'red', **{'from': [230, -10], 'to': [230, 55]})
g.text('04-23', 1.0, 'mình', 230, 140, 84, 'red', dur=0.4)
g.clear_at('04-24')
cam(['04-21', '04-22', '04-23'])

# 04-24..25: kết luận của mình
g = G('gConc', '04-24', h=560)
g.text('04-24', 0.1, 'theo mình', 0, -210, 54, 'red', dur=0.5)
g.text('04-24', 1.6, 'nghi ngờ', 0, -110, 92, 'red', dur=0.55)
g.text('04-24', 2.15, 'Swatch cứu ngành', 0, -10, 76, 'red', dur=1.1)
g.text('04-25', 1.05, '≠ vô nghĩa', 0, 120, 100, 'red', dur=0.8)
g.clear_at('04-26')
cam(['04-24', '04-25'])

# 04-26: câu treo
g = G('gRest', '04-26', h=400)
g.text('04-26', 0.45, 'Swatch = một phần', 0, -140, 72, 'red', dur=1.2)
g.text('04-26', 1.9, 'phần còn lại', 0, -20, 90, 'red', dur=0.9)
g.text('04-26', 2.8, '= ?', 0, 120, 130, 'red', dur=0.4)
g.clear_at('04-27')
cam(['04-26'])

ink.save()

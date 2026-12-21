#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy cho PS-06 chương 02 (thư viện: tools/render/ink.py). Chạy lại được.
Đen = dẫn truyện; đỏ = ý kiến/nhắc/câu hỏi của mình. `off` = giây từ đầu câu (words.json).
Chạy SAU retime.py/apply_alignment.py. Ink() xoá `frame` cũ nên khung của các câu không có mực được đặt lại ở cuối."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam

# 02-1: câu hỏi mở chương, bàn trống
g = G('gOpen', '02-1', h=520)
g.icon('02-1', 0.1, 'person', (-230, -140), dur=0.7, sc=0.9)
g.icon('02-1', 0.8, 'person', (230, -140), dur=0.7, sc=0.9)
g.text('02-1', 0.6, 'ai thắng?', 0, 30, 96, 'red')
g.text('02-1', 1.6, 'hãng cắt', -230, 150, 56)
g.text('02-1', 2.3, 'hãng bị cắt', 200, 150, 56)
g.shape('02-1', 1.9, 'wave', 0.5, 'black', **{'from': [-330, 185], 'to': [-130, 185]})
g.clear_at('02-2')
cam(['02-1'], 'ink', ['gOpen'])

# 02-3: nhắc ba tên (mực đỏ = nhắc người mới nghe); ảnh e63 minh hoạ nhỏ nằm trên
g = G('gCast', '02-3', h=470)
g.icon('02-3', 0.4, 'factory', (-410, -150), dur=0.9, sc=0.7)
g.text('02-3', 0.7, 'Swatch, bộ máy ETA', 0, -150, 48, 'red')
g.icon('02-3', 3.7, 'house', (-410, 0), dur=0.8, sc=0.7)
g.text('02-3', 4.0, 'COMCO = cơ quan cạnh tranh', 0, 0, 48, 'red')
g.icon('02-3', 7.0, 'gear', (-410, 150), dur=0.8, r=40)
g.text('02-3', 7.3, 'Sellita = đối thủ của ETA', 0, 150, 48, 'red')
g.clear_at('02-4')
cam(['02-3'], 'ink', ['e63', 'gCast'])

# 02-10: ETA và Sellita đổi chỗ
g = G('gSwap', '02-10', h=330)
g.text('02-10', 0.3, 'ETA', -250, -80, 80)
g.text('02-10', 1.7, 'Sellita', 250, -80, 80)
g.shape('02-10', 2.8, 'arrow', 0.6, **{'from': [-120, -20], 'to': [120, 50]})
g.shape('02-10', 3.3, 'arrow', 0.6, **{'from': [120, -20], 'to': [-120, 50]})
g.text('02-10', 3.7, 'đổi chỗ', 0, 130, 56)
g.clear_at('02-11')
cam(['02-10'], 'ink', ['e64', 'gSwap'])

# 02-16: lời rào đón của mình (đỏ)
g = G('gCause', '02-16', h=420)
g.shape('02-16', 0.2, 'timeline', 0.8, 'black', **{'from': [-330, -165], 'to': [330, -165], 'ticks': [0.3, 0.7]})
g.text('02-16', 0.9, 'hai việc cùng lúc', 0, -80, 70, 'red')
g.text('02-16', 3.0, 'chưa chắc là nguyên nhân', 0, 50, 56, 'red')
g.shape('02-16', 4.6, 'wave', 0.6, 'red', **{'from': [-300, 85], 'to': [300, 85]})
g.clear_at('02-17')
cam(['02-16'], 'ink', ['gCause'])

# 02-21: đơn ít đi, dây chuyền vẫn giữ (dưới e31 + e64)
g = G('gCost', '02-21', h=300)
g.text('02-21', 0.7, 'đơn ít đi', -240, -60, 60)
g.shape('02-21', 1.6, 'arrow', 0.5, **{'from': [-240, -20], 'to': [-240, 60]})
g.text('02-21', 2.5, 'dây chuyền vẫn giữ', 200, -60, 56)
g.icon('02-21', 3.0, 'stack', (200, 70), dur=0.8, r=28, n=4)
g.text('02-21', 3.7, 'hình phác', 200, 135, 36, 'red')
g.clear_at('02-22')
cam(['02-21'], 'ink', ['e31', 'e64@2', 'gCost'])

# 02-23..25: câu hỏi và hai phía
g = G('gSides', '02-23', h=560)
g.icon('02-23', 0.3, 'scales', (390, -170), dur=1.0, sc=0.8, tilt=0)
g.text('02-23', 0.3, 'COMCO từ chối sửa', 0, -210, 56)
g.text('02-23', 1.7, 'đúng hay sai?', 0, -130, 80, 'red')
g.text('02-24', 0.3, 'Swatch', -230, -10, 60)
g.text('02-24', 1.5, 'gánh chi phí', -230, 60, 48)
g.text('02-24', 2.2, 'giữ máy chạy', -230, 115, 48)
g.text('02-25', 0.3, 'hãng khác', 230, -10, 60)
g.text('02-25', 1.5, 'nguồn riêng', 230, 60, 48)
g.text('02-25', 2.5, 'chưa vững', 230, 115, 48)
g.shape('02-25', 0.1, 'line', 0.4, **{'from': [0, -20], 'to': [0, 150]})
g.clear_at('02-26')
cam(['02-23', '02-24', '02-25'], 'ink', ['gSides'])

# 02-27..29: ý kiến của mình (đỏ) dưới ảnh e44@2
g = G('gMine', '02-27', h=480)
g.text('02-27', 0.9, 'phần của Swatch', 0, -170, 64, 'red')
g.icon('02-27', 1.0, 'check', (340, -170), dur=0.8, c='red', sc=0.8)
g.text('02-28', 0.9, 'chi phí giữ năng lực: có thật', 0, -60, 52, 'red')
g.text('02-29', 0.9, 'chỉ có lời hãng', 0, 50, 54, 'red')
g.text('02-29', 3.0, 'chưa đo được', 0, 125, 54, 'red')
g.clear_at('02-30')
cam(['02-27', '02-28', '02-29'], 'ink', ['e44@2', 'gMine'])

# 02-31: câu hỏi mở sang chương sau; phải kết thúc trước khi hết giọng + TAIL
g = G('gNext', '02-31', h=330)
g.text('02-31', 1.5, 'ngừng bán thật?', 0, -60, 76, 'red')
g.text('02-31', 2.9, 'cuộc chơi ra sao?', 0, 60, 56, 'red')
g.icon('02-31', 0.2, 'clock', (-400, 0), dur=0.9, r=50, hour=12, min=0)
g.icon('02-31', 3.2, 'question', (400, 0), dur=0.8, c='red', sc=0.8)
cam(['02-31'], 'ink', ['e34', 'gNext'])

# khung cũ của các câu không có mực (Ink() đã xoá)
FR = {'02-2': ['e17', 'e18'], '02-4': ['e20'], '02-5': ['e20'], '02-6': ['e20'], '02-7': ['e36'], '02-8': ['e55'],
      '02-9': ['e36'], '02-11': ['e10'], '02-12': ['e16'], '02-13': ['e16'], '02-14': ['e16'], '02-15': ['e16', 'e10'],
      '02-17': ['e72'], '02-18': ['e44'], '02-19': ['e43'], '02-20': ['e31'], '02-22': ['e31'], '02-26': ['e44@2'], '02-30': ['e34']}
for k, v in FR.items(): L[k]['frame'] = v
# e64 hạ xuống lần hai ở 02-21 dưới tên e64@2: lệnh dọn ở 02-22 phải gọi đúng tên đó
for c in L['02-22']['clear']:
    if c['evidence'] == 'e64': c['evidence'] = 'e64@2'
ink.save()

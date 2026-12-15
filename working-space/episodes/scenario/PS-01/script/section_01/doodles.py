#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy cho chương 01 của PS-01 (thư viện: tools/render/ink.py). Chạy lại được.
Dẫn truyện = mực đen; ý kiến/nhắc của mình = mực đỏ. Mốc `off` = giây từ đầu câu (words.json).
Chạy SAU retime.py/apply_alignment.py, rồi: build_part.py <section> --all"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
ink = Ink(HERE); L = ink.L
G = ink.group; clear_pic = ink.clear_pic; cam = ink.cam

# =============== 01-16/17: hai chiếc Omega (nhỏ lại, đứng cạnh nhau) + vì sao đây là "câu trả lời quen thuộc" ===============
for ld in L['01-16']['lands']:
    if ld['evidence'] == 'e43': ld.update(w=288, dx=-250)
    if ld['evidence'] == 'e44': ld.update(w=432, dx=190, same_row=True)
g = G('gQuartz', '01-16', h=500)
g.text('01-16', 0.2, 'câu trả lời quen thuộc:', 0, -60, 44)
g.text('01-16', 1.2, 'quartz', 0, 55, 100)
g.text('01-16', 2.2, 'chạy pin · của Nhật', 0, 130, 50)
g.text('01-16', 5.5, 'quartz', -250, -190, 58)
g.text('01-16', 5.95, 'cơ', 190, -190, 58)
g.shape('01-17', 0.5, 'wave', 0.6, 'black', **{'from': [-150, 20], 'to': [150, 12]})   # gạch ngang chữ quartz
g.text('01-17', 0.35, 'Donzé:', -330, 235, 58, a='left')
g.text('01-17', 1.7, '“huyền thoại”', -140, 235, 70, a='left')
g.clear_at('01-18')
cam(['01-16', '01-17'], 'ink', ['e43', 'e44', 'gQuartz'])
for ev in ('e43', 'e44'): clear_pic('01-18', ev)

# =============== 01-18..20: thang thời gian 1960 → 1985, quartz đầu tiên 1969, 1979 quartz vượt cơ ===============
X = lambda y: -440 + (y - 1960) * 35.2
g = G('gTime', '01-18', h=780)
g.text('01-18', 0.6, 'lùi về cuối những năm 60', 0, -340, 46)
g.shape('01-18', 1.9, 'arrow', 0.9, **{'from': [400, -300], 'to': [-120, -300]})
g.shape('01-18', 2.4, 'line', 1.0, **{'from': [-455, 40], 'to': [455, 40]})
g.shape('01-18', 3.0, 'line', 0.2, **{'from': [X(1960), 22], 'to': [X(1960), 58]})
g.text('01-18', 3.2, '1960', X(1960) + 20, 108, 46)
g.shape('01-19', 0.1, 'line', 0.2, **{'from': [X(1969), 22], 'to': [X(1969), 58]})
g.text('01-19', 0.2, '1969', X(1969), 108, 46)
g.shape('01-19', 0.7, 'watch', 1.2, ctr=[X(1969), 215], r=50)
g.shape('01-19', 1.9, 'circle', 0.6, ctr=[X(1969), 40], rx=26, ry=26)
g.text('01-19', 1.8, 'Seiko · quartz đầu tiên', X(1969) + 20, 345, 44)
g.text('01-19', 2.9, '(hình phác)', X(1969), 380, 30)
g.shape('01-20', 0.4, 'line', 0.2, **{'from': [X(1979), 22], 'to': [X(1979), 58]})
g.text('01-20', 0.5, '1979', X(1979), 108, 46)
g.shape('01-20', 1.8, 'curve', 1.3, pts=[[X(1969), -30], [309, -30], [420, -230]])   # quartz đi lên
g.shape('01-20', 2.0, 'curve', 1.3, pts=[[X(1969), -230], [309, -230], [420, -40]])  # cơ đi xuống
g.text('01-20', 2.1, 'quartz', 345, -250, 46)
g.text('01-20', 2.6, 'cơ', 380, -2, 46)
g.shape('01-20', 3.0, 'circle', 0.7, ctr=[229, -135], rx=34, ry=34)
g.text('01-20', 3.3, 'quartz vượt cơ', 229, 165, 46)
g.text('01-20', 4.7, 'Thụy Sĩ đã khủng hoảng sâu', 229, 235, 40)
g.text('01-20', 0.3, '(hình phác, không theo số liệu)', -470, -258, 28, a='left')
g.clear_at('01-21')
cam(['01-18', '01-19', '01-20'])
for l in ('01-18', '01-19', '01-20', '01-21', '01-22'): L[l]['desk'] = ['e24', 'e26']

# =============== 01-21..23: quartz làm nặng thêm, gốc ở cách làm; 01-22 lời rào đón (đỏ) ===============
g = G('gRoot', '01-21', h=680)
g.text('01-21', 0.15, 'khủng hoảng', 0, -200, 78)
g.shape('01-21', 0.5, 'circle', 0.8, ctr=[0, -215], rx=235, ry=62)
g.text('01-21', 0.6, 'quartz', -300, 40, 64)
g.shape('01-21', 1.0, 'arrow', 0.7, **{'from': [-300, -10], 'to': [-175, -148]})
g.text('01-21', 1.5, 'nặng thêm', -125, -30, 40, a='left')
g.text('01-21', 2.4, '≠ gốc', -300, 112, 54)
g.text('01-22', 0.9, 'còn tranh cãi', 0, 255, 50, 'red')
g.text('01-22', 2.3, 'đây là lập luận của một sử gia', 0, 168, 54, 'red')
g.shape('01-22', 3.9, 'wave', 0.5, 'red', **{'from': [-345, 188], 'to': [345, 188]})
g.shape('01-23', 0.1, 'arrow', 0.8, **{'from': [250, 20], 'to': [140, -148]})
g.text('01-23', 0.0, 'gốc', 235, -62, 46, a='left')
g.text('01-23', 1.3, 'cách làm', 250, 85, 64)
g.clear_at('01-24')
cam(['01-21', '01-22', '01-23'])
L['01-23']['clear'] = [c for c in L['01-23']['clear'] if c['evidence'] not in ('e43', 'e44')]

# =============== 01-24: nhiều hãng độc lập, hãng nào cũng làm mọi phân khúc ===============
g = G('gFirms', '01-24', h=540)
for i, nm in enumerate('ABCD'):
    g.text('01-24', 0.3 + 0.28 * i, f'hãng {nm}', -450, -120 + 85 * i, 46, a='left', dur=0.4)
for i in range(4):
    g.shape('01-24', 1.8 + 0.3 * i, 'arrow', 0.45, **{'from': [-220, -135 + 85 * i], 'to': [440, -135 + 85 * i], 'amp': 2})
for i, w in enumerate(['rẻ', 'vừa', 'sang']):
    g.text('01-24', 3.1 + 0.3 * i, w, [-110, 110, 330][i], -205, 46, dur=0.35)
g.text('01-24', 3.6, 'mọi phân khúc', 0, 250, 50)
g.clear_at('01-25')
cam(['01-24'])

# =============== 01-26..28: con số 1.600 mẫu (đỏ: nhắc người xem) ===============
g = G('gSku', '01-26', h=520)
g.text('01-26', 0.9, '1.600', 0, -110, 140, 'red')
g.shape('01-26', 1.5, 'wave', 0.5, 'red', **{'from': [-190, -50], 'to': [190, -50]})
g.text('01-27', 0.4, '= số mẫu của riêng Omega', 0, 40, 52)
g.text('01-27', 2.2, '≠ số chiếc bán ra', 0, 125, 58)
g.text('01-28', 0.0, 'sẽ quay lại', 0, 225, 56, 'red')
g.shape('01-28', 0.5, 'curve', 0.7, 'red', pts=[[-235, 205], [-380, 60], [-250, -80]])
g.shape('01-28', 1.15, 'arrow', 0.3, 'red', **{'from': [-300, -20], 'to': [-250, -85], 'amp': 0})
g.clear_at('01-29')
cam(['01-26', '01-27', '01-28'])

# =============== 01-29: ngân hàng bơm tiền vào hai nhóm và muốn rút ===============
g = G('gBank', '01-29', h=700)
g.shape('01-29', 0.9, 'bank', 0.9, ctr=[0, -230], sc=0.9)
g.text('01-29', 1.0, 'ngân hàng', 0, -85, 48)
g.shape('01-29', 1.7, 'rect', 0.5, r=[-450, 120, -60, 210])
g.text('01-29', 1.9, 'nhóm Omega', -255, 178, 42, dur=0.5)
g.shape('01-29', 2.0, 'rect', 0.5, r=[60, 120, 450, 210])
g.text('01-29', 2.2, 'nhóm Longines', 255, 178, 42, dur=0.5)
g.shape('01-29', 1.9, 'arrow', 0.6, **{'from': [-70, -55], 'to': [-240, 105]})
g.shape('01-29', 2.3, 'arrow', 0.6, **{'from': [70, -55], 'to': [240, 105]})
g.text('01-29', 1.8, 'bơm tiền', 0, 40, 44)
g.shape('01-29', 3.3, 'curve', 0.6, pts=[[-430, 112], [-480, -95], [-170, -95]])
g.shape('01-29', 3.35, 'curve', 0.6, pts=[[430, 112], [480, -95], [170, -95]])
g.shape('01-29', 3.8, 'arrow', 0.25, **{'from': [-215, -95], 'to': [-150, -95], 'amp': 0})
g.shape('01-29', 3.85, 'arrow', 0.25, **{'from': [215, -95], 'to': [150, -95], 'amp': 0})
g.text('01-29', 3.3, 'muốn rút', 0, 290, 56)
g.clear_at('01-30')
cam(['01-29'])

# =============== 01-33..34: bản phân tích chưa rõ; nhớ tên Hayek (đỏ) ===============
g = G('gHayek', '01-33', h=460)
g.text('01-33', 0.0, 'Hayek Engineering', 0, -70, 60)
g.shape('01-33', 0.3, 'rect', 0.7, r=[-290, -125, 290, -30])
g.text('01-33', 0.9, 'bản phân tích', -90, 70, 52)
g.text('01-33', 1.5, '= ?', 190, 82, 90)
g.text('01-34', 0.4, 'nhớ cái tên này', 0, -165, 48, 'red')
g.shape('01-34', 1.0, 'wave', 0.6, 'red', **{'from': [-280, -12], 'to': [280, -12]})
g.clear_at('01-35')
cam(['01-33', '01-34'])

# =============== 01-35..38: đặt mình vào chỗ ngân hàng (đỏ = câu hỏi của mình gửi người xem) ===============
g = G('gYou', '01-35', h=900)
g.text('01-35', 0.3, 'bạn', -330, -255, 80, 'red')
g.shape('01-35', 0.75, 'arrow', 0.5, 'red', **{'from': [-250, -270], 'to': [-150, -270]})
g.shape('01-35', 0.9, 'bank', 0.9, ctr=[0, -270], sc=1.1)
g.text('01-35', 1.5, 'ngân hàng', 0, -125, 52)
g.shape('01-36', 0.0, 'rect', 0.5, r=[-450, 10, -60, 100])
g.text('01-36', 0.1, 'nhóm Omega', -255, 70, 42, dur=0.5)
g.shape('01-36', 0.3, 'rect', 0.5, r=[60, 10, 450, 100])
g.text('01-36', 0.4, 'nhóm Longines', 255, 70, 42, dur=0.5)
g.shape('01-36', 0.9, 'arrow', 0.4, **{'from': [-255, 125], 'to': [-255, 245]})
g.shape('01-36', 1.0, 'arrow', 0.4, **{'from': [255, 125], 'to': [255, 245]})
g.shape('01-37', 0.0, 'arrow', 0.5, **{'from': [-60, -95], 'to': [-225, 0]})
g.shape('01-37', 0.35, 'arrow', 0.5, **{'from': [60, -95], 'to': [225, 0]})
g.text('01-37', 0.2, 'nợ', 0, -30, 52)
g.text('01-38', 0.0, 'cứu', -230, 380, 84, 'red')
g.shape('01-38', 0.3, 'circle', 0.5, 'red', ctr=[-230, 355], rx=105, ry=62)
g.text('01-38', 0.9, 'hay', 0, 380, 46, 'red', dur=0.3)
g.text('01-38', 1.15, 'chìm', 235, 380, 84, 'red')
g.shape('01-38', 1.5, 'wave', 0.3, 'red', **{'from': [130, 410], 'to': [345, 410]})
g.clear_at('01-39')
cam(['01-35', '01-36', '01-37', '01-38'])
L['01-35']['clear'].append({'evidence': 'gHayek', 'at': L['01-35']['audio']['start'], 'how': 'fade', 'ink': True})

# =============== 01-40..41: ba phương án, chưa biết cái nào ===============
g = G('gThree', '01-40', h=440)
for i, x in enumerate([-270, 0, 270]):
    g.shape('01-40', 0.5 + 0.3 * i, 'circle', 0.4, ctr=[x, -40], rx=85, ry=85)
    g.text('01-40', 0.7 + 0.3 * i, str(i + 1), x, -10, 96, dur=0.25)
g.text('01-40', 0.6, 'ba phương án', 0, 135, 48)
g.text('01-41', 0.1, 'chọn cái nào?', 0, 205, 66, 'red')
g.shape('01-41', 0.9, 'wave', 0.4, 'red', **{'from': [-250, 225], 'to': [250, 225]})
cam(['01-40', '01-41'])

ink.save()

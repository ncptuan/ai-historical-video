#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy cho chương 01 của PS-02 (thư viện: tools/render/ink.py). Chạy lại được.
Dẫn truyện = mực đen; ý kiến/nhắc/lời chỉ một người kể = mực đỏ. Mốc `T(câu, từ khoá)` = giây từ đầu câu,
lấy từ words.json (từ khoá nghe được - 0,15 s), nên tự theo khi căn lại giọng.
Font PatrickHand không có → ✗ ↔: dùng hình arrow/cross.
Chạy SAU retime.py/apply_alignment.py, rồi: build_part.py <section> --all"""
import os, sys, json, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam
W = json.load(open(os.path.join(HERE, 'words.json')))
norm = lambda t: re.sub(r'[^\w]', '', unicodedata.normalize('NFC', t.lower()))

def T(line, kw):
    """giây từ đầu câu tới từ khoá (trừ 0,15 s); không thấy từ thì lấy 30% câu"""
    a = L[line]['audio']; ws = W[os.path.basename(a['file'])]['words']; k = [norm(x) for x in kw.split()]
    for i in range(len(ws)):
        if [norm(w['w']) for w in ws[i:i + len(k)]] == k: return round(max(0.0, ws[i]['start'] - 0.15), 2)
    print('cảnh báo: không thấy từ khoá', repr(kw), 'trong', line); return round(a['dur'] * 0.3, 2)

def X(g, line, kw, x, y, x1, y1):
    """gạch chéo chữ (✗) bằng hình cross"""
    g.shape(line, T(line, kw), 'cross', 0.5, r=[x, y, x1, y1])

# ===== 01-1: mốc 1845 (e04 đang trên bàn) =====
g = G('gY45', '01-1', h=240)
g.text('01-1', T('01-1', 'nghìn'), '1845', 0, 20, 130)
g.clear_at('01-4')
cam(['01-1'], 'hold')

# ===== 01-4..5: tên hãng, nơi chốn, 1945 =====
g = G('gName', '01-4', h=260)
g.text('01-4', T('01-4', 'lang-ơ'), 'A. Lange & Söhne', 0, -35, 66)
g.text('01-4', T('01-4', 'glat-shu-tơ'), 'Glashütte · Sachsen', 0, 60, 52)
g.clear_at('01-5')
g = G('g1945', '01-5', h=230)      # sau khi e28 rơi: nằm dưới ảnh
g.text('01-5', T('01-5', 'nghìn'), '1945', 0, 30, 120)
g.clear_at('01-6')

# ===== 01-6..9: lời Walter Lange; chuyện lao động cưỡng bức chưa kiểm chứng (đỏ) =====
g = G('gWalter', '01-6', h=720)
g.text('01-6', T('01-6', 'van-tơ'), 'Walter Lange: lính bị thương, nghỉ phép', 0, -300, 44)
g.text('01-6', T('01-6', 'lời'), 'lời ông kể', 0, -225, 50, 'red')
g.text('01-7', T('01-7', 'báo'), 'báo động', 0, -120, 58)
g.shape('01-7', T('01-7', 'báo') + 0.7, 'arrow', 0.5, **{'from': [0, -80], 'to': [0, -10]})
g.text('01-7', T('01-7', 'nhà'), 'toà nhà bị phá', 0, 70, 58)
g.text('01-8', T('01-8', 'chưa'), 'chưa kiểm chứng', 0, 190, 64, 'red')
g.text('01-8', T('01-8', 'cưỡng'), 'lao động cưỡng bức (thời chiến)', 0, 265, 44)
g.text('01-9', T('01-9', 'nhắc'), 'chỉ nhắc, không kết luận', 0, 335, 50, 'red')
g.shape('01-9', T('01-9', 'nhắc') + 1.4, 'wave', 0.5, 'red', **{'from': [-300, 362], 'to': [300, 362]})
g.clear_at('01-10')

# ===== 01-10..12: 4.1948, Liên Xô tịch thu =====
g = G('gSov', '01-10', h=560)
g.text('01-10', T('01-10', 'tháng'), '4.1948', 0, -200, 100)
g.text('01-10', T('01-10', 'tịch'), 'Liên Xô tịch thu', 0, -105, 58)
g.text('01-11', T('01-11', 'mất'), 'Lange mất quyền sở hữu', 0, 0, 52)
g.shape('01-11', T('01-11', 'doanh') - 0.7, 'arrow', 0.5, **{'from': [0, 40], 'to': [0, 100]})
g.text('01-11', T('01-11', 'doanh'), 'doanh nghiệp nhà nước', 0, 165, 52)
g.text('01-12', T('01-12', 'lời'), 'lời Lange (chỉ mình ông kể)', 0, 245, 50, 'red')
g.clear_at('01-13')

# ===== 01-13..16: cha và chú, công đoàn, từ chối, mỏ uranium =====
g = G('gFam', '01-13', h=700)
g.text('01-13', T('01-13', 'cha'), 'cha + 2 chú', -300, -260, 56, a='left')
X(g, '01-13', 'không', 150, -300, 240, -215)
g.text('01-13', T('01-13', 'không') + 0.3, 'nhà máy', 260, -260, 56, a='left')
g.text('01-14', T('01-14', 'công'), 'công đoàn', 0, -120, 66)
g.text('01-15', T('01-15', 'từ'), 'từ chối', 0, -10, 70)
g.shape('01-15', T('01-15', 'từ') + 0.45, 'cross', 0.4, r=[-300, -55, -215, 30])
g.text('01-16', T('01-16', 'ở'), 'ở lại', -260, 130, 60, a='center')
g.shape('01-16', T('01-16', 'ở') + 0.55, 'arrow', 0.5, **{'from': [-170, 130], 'to': [-30, 130]})
g.text('01-16', T('01-16', 'ở') + 0.9, 'mỏ uranium', 200, 130, 60)
g.text('01-16', T('01-16', 'theo') + 1.2, 'lời ông, chỉ là nguy cơ', 0, 235, 46, 'red')
g.clear_at('01-18')

# ===== 01-18: nghiên cứu sử học về Wismut =====
g = G('gWis', '01-18', h=400)
g.text('01-18', T('01-18', 'theo'), 'theo nghiên cứu sử học', 0, -90, 56, 'red')
g.text('01-18', T('01-18', 'ép'), 'Wismut: tuyển + ép buộc', 0, 20, 52)
g.text('01-18', T('01-18', 'ép') + 1.0, '(đỉnh 1947)', 0, 110, 46)
g.clear_at('01-20')

# ===== 01-20..22: bạn là Walter Lange: ở lại hay chạy =====
g = G('gChoice', '01-20', h=560)
g.text('01-20', T('01-20', 'mất'), 'mất hãng · từ chối công đoàn · mỏ uranium?', 0, -190, 44, 'red')
g.text('01-21', T('01-21', 'ở'), 'ở lại', -230, 20, 90, 'red')
g.shape('01-21', T('01-21', 'ở') + 0.9, 'arrow', 0.4, 'red', **{'from': [-90, 5], 'to': [40, 5]})
g.shape('01-21', T('01-21', 'ở') + 1.3, 'arrow', 0.4, 'red', **{'from': [40, 45], 'to': [-90, 45]})
g.text('01-21', T('01-21', 'chạy'), 'chạy?', 230, 20, 90, 'red')
g.shape('01-22', T('01-22', 'chọn') + 0.1, 'circle', 0.7, ctr=[230, 0], rx=165, ry=80)
g.clear_at('01-23')

# ===== 01-23..25: chạy đêm 11.1948; uranium chỉ là lời ông; ý kiến của mình =====
g = G('gFlee', '01-23', h=640)
g.text('01-23', T('01-23', 'tháng'), '11.1948', 0, -250, 100)
g.text('01-23', T('01-23', 'rời'), 'Glashütte', -260, -140, 56)
g.shape('01-23', T('01-23', 'sang') - 0.2, 'arrow', 0.5, **{'from': [-110, -140], 'to': [30, -140]})
g.text('01-23', T('01-23', 'sang'), 'Tây Đức', 230, -140, 56)
g.text('01-24', T('01-24', 'nỗi'), 'uranium: chỉ lời ông,', 0, 0, 50, 'red')
g.text('01-24', T('01-24', 'nỗi') + 1.8, 'chưa có nguồn thứ hai', 0, 75, 50, 'red')
g.text('01-25', T('01-25', 'bỏ'), 'bỏ lại tất cả trong một đêm', 0, 215, 54, 'red')
g.shape('01-25', T('01-25', 'bỏ') + 2.4, 'wave', 0.5, 'red', **{'from': [-310, 245], 'to': [310, 245]})
g.clear_at('01-26')

# ===== 01-26..27: Pforzheim, cha mất =====
g = G('gPfor', '01-26', h=420)
g.text('01-26', T('01-26', 'phooc-xơ-hai-m'), 'Pforzheim', 0, -90, 90)
g.text('01-27', T('01-27', 'qua'), 'cha mất chưa đầy 1 năm sau', 0, 40, 52)
g.text('01-27', T('01-27', 'lời'), 'lời ông', 0, 125, 56, 'red')
g.clear_at('01-28')

# ===== 01-28..30: 1951, GUB, tên Lange biến khỏi mặt số =====
g = G('gGub', '01-28', h=720)
g.text('01-28', T('01-28', 'nghìn'), '1951', 0, -280, 110)
g.text('01-28', T('01-28', 'ghê-u-bê'), 'GUB', -200, -150, 90)
g.text('01-28', T('01-28', 'ép'), 'bị ép gộp', 200, -150, 56)
g.text('01-29', T('01-29', 'chính'), 'theo trang hãng Lange', 0, -30, 46, 'red')
g.text('01-29', T('01-29', 'lớn'), 'GUB: lớn nhất vùng', 0, 55, 54)
g.text('01-30', T('01-30', 'tên') + 0.0, 'Lange', -120, 190, 80)
g.shape('01-30', T('01-30', 'biến'), 'cross', 0.5, r=[-270, 140, -10, 240])
g.text('01-30', T('01-30', 'biến') + 0.5, '(mặt số)', 190, 190, 52)
g.clear_at('01-31')

# ===== 01-31: ba thứ mất trong sáu năm =====
g = G('gLost', '01-31', h=520)
for i, (kw, txt) in enumerate([('toà', 'toà nhà'), ('quyền', 'quyền sở hữu'), ('cái', 'cái tên')]):
    y = -150 + 150 * i
    g.text('01-31', T('01-31', kw), txt, -120, y, 70, a='left')
    g.shape('01-31', T('01-31', kw) + 0.6, 'cross', 0.4, r=[-420, y - 45, -330, y + 45])
g.clear_at('01-32', 0.8)

# ===== 01-32: gần bốn mươi năm im lặng sau 1951 (bàn đã dọn) =====
g = G('gForty', '01-32', h=360)
g.text('01-32', 0.0, '1951', -330, -20, 90)
g.shape('01-32', T('01-32', 'nằm') + 0.0, 'arrow', 1.6, **{'from': [-200, -20], 'to': [420, -20]})
g.text('01-32', T('01-32', 'bốn'), 'gần 40 năm', 120, 100, 64)

# ===== camera: câu vừa có nét trên ảnh vừa có mực -> khung cả ảnh lẫn nhóm mực (kẻo mực nằm ngoài khung) =====
cam(['01-6', '01-7'], 'ink', ['e32', 'gWalter']); cam(['01-8', '01-9'], 'ink', ['gWalter'])
cam(['01-10', '01-11'], 'ink', ['e33', 'gSov']); cam(['01-12'], 'ink', ['gSov'])
cam(['01-13', '01-14', '01-15', '01-16'], 'ink', ['e33', 'gFam'])
cam(['01-23'], 'ink', ['e33', 'gFlee']); cam(['01-24', '01-25'], 'ink', ['gFlee'])
cam(['01-26', '01-27'], 'ink', ['e34', 'gPfor'])
cam(['01-28'], 'ink', ['e01', 'gGub'])
cam(['01-29', '01-30'], 'ink', ['gGub', 'e02@2', 'e31', 'e30@2'])
cam(['01-31'], 'ink', ['gLost']); cam(['01-32', '01-33'], 'ink', ['gForty'])

ink.save()

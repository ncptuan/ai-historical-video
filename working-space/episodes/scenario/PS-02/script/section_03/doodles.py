#!/usr/bin/env python3
"""Nét vẽ trên giấy + box nét trên ảnh cho chương 03 của PS-02 (thư viện: tools/render/ink.py).
T(câu, từ) = giây từ đầu câu tới từ nghe được (words.json, whisper) trừ 0,15 s.
Dẫn truyện = mực đen; ý kiến/câu hỏi người xem = mực đỏ. Chạy SAU retime.py/apply_alignment.py, rồi build_part.py --all."""
import os, sys, json, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
_p = os.path.join(HERE, 'chapters.json'); _d = json.load(open(_p))
for _l in _d['chapters'][0]['lines']:
    for _k in ('lands', 'clear', 'flags', 'sfx', 'marks'): _l.setdefault(_k, [])
json.dump(_d, open(_p, 'w'), ensure_ascii=False, indent=1)
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam
W = json.load(open(os.path.join(HERE, 'words.json')))
norm = lambda t: re.sub(r'[^\w]', '', unicodedata.normalize('NFC', t.lower()))

def T(line, kw, nth=0):
    a = L[line]['audio']; ws = W[os.path.basename(a['file'])]['words']; k = norm(kw); c = 0
    for w in ws:
        if norm(w['w']).startswith(k):
            if c == nth: return round(max(0.0, w['start'] - 0.15), 2)
            c += 1
    print('cảnh báo: không thấy từ', repr(kw), 'trong', line); return round(a['dur'] * 0.3, 2)

for l in ink.ch['lines']:
    if not l.get('focus'): l['focus'] = None
    for ld in l.get('lands', []):
        if abs(ld['at'] - l['audio']['start']) < 0.05: ld['at'] = l['audio']['start']

# ===== box nét trên ảnh (đọc từ ảnh gốc) =====
BOX = {
 ('03-7', 'bằng sáng chế'): [[0.38, 0.08, 0.86, 0.40]],                                   # e38: files its first patent as early as 1992
 ('03-8', 'vài trăm'): [[0.42, 0.43, 0.66, 0.57]],                                        # e37: a few hundreds
 ('03-8', 'ba nghìn'): [[0.25, 0.53, 0.50, 0.67]],                                        # e37: a figure of 3.000
 ('03-14', 'Vodafone'): [[0.36, 0.40, 0.92, 0.66], [0.04, 0.67, 0.17, 0.93]],             # e40: acquisition of Mannesmann by Vodafone AirTouch
 ('03-14', 'quyết định bán'): [[0.69, 0.14, 0.93, 0.38], [0.04, 0.40, 0.16, 0.66]],       # e40: decided to sell the business
 ('03-16', 'tháng bảy'): [[0.04, 0.04, 0.22, 0.14]],                                      # e39: 21 JUL 2000
 ('03-16', 'chín mươi phần trăm'): [[0.04, 0.86, 0.56, 0.98]],                            # e39: and 90 per cent of A. Lange & Söhne.
 ('03-17', 'gia đình Lange'): [[0.46, 0.55, 0.84, 0.74], [0.04, 0.75, 0.67, 0.94]],       # e41: The Lange family owns the remaining 10 per cent
 ('03-18', 'hai nghìn'): [[0.225, 0.33, 0.40, 0.56]],                                      # e42: the year 2000
 ('03-18', 'mua lại'): [[0.69, 0.33, 0.96, 0.56], [0.03, 0.66, 0.55, 0.92]],              # e42: repurchase the building from the city of Glashütte
}
for l in ink.ch['lines']:
    for m in l['marks']:
        b = BOX.get((l['id'], m['keyword']))
        if b: m['box'] = b
        elif not m.get('box'): print('cảnh báo: chưa có box cho', l['id'], m['keyword'])

# ===== 03-2: câu hook =====
g = G('gHook', '03-2', h=200)
g.text('03-2', T('03-2', 'ra'), 'ra mắt: mang gì?', 0, 0, 96, 'red')
g.clear_at('03-3')

# ===== 03-9: phần đẹp (đỏ) =====
g = G('gNice', '03-9', h=420)
g.text('03-9', T('03-9', '4'), '4 năm', 0, -150, 80, 'red')
g.text('03-9', T('03-9', 'con'), '1990: 0 chiếc', 0, -50, 64, 'red')
g.text('03-9', T('03-9', '4', 1), '1994: 4 mẫu', 0, 40, 64, 'red')
g.text('03-9', T('03-9', 'phần'), 'phần đẹp', 0, 140, 90, 'red')
g.clear_at('03-10')

# ===== 03-10: câu hỏi lớn (đỏ) =====
g = G('gWho', '03-10', h=220)
g.text('03-10', T('03-10', 'thuộc'), 'hãng thuộc về ai?', 0, 0, 100, 'red')
g.clear_at('03-11', 0.0)

# ===== 03-11: đa số = ? (đỏ, dưới ảnh e19@2) =====
g = G('gMaj', '03-11', h=190)
g.text('03-11', T('03-11', 'đa'), 'đa số = ?', 0, 0, 100, 'red')
g.clear_at('03-12')

# ===== 03-12..13: Mannesmann, 2000 =====
g = G('gMan', '03-12', h=330)
g.text('03-12', T('03-12', 'nhóm'), 'nhóm Blümlein', 0, -110, 64)
g.shape('03-12', T('03-12', 'tập'), 'arrow', 0.4, **{'from': [0, -60], 'to': [0, 0]})
g.text('03-12', T('03-12', 'Ma'), 'Mannesmann', 0, 70, 90)
g.text('03-13', T('03-13', '2000'), '2000', 0, 150, 110)
g.clear_at('03-14')
cam(['03-11'], 'ink', ['e19@2', 'gMaj']); cam(['03-12', '03-13'], 'ink', ['e17', 'gMan'])

# ===== 03-21..22: mua từ ai? (đỏ) =====
g = G('gFrom', '03-21', h=200)
g.text('03-21', T('03-21', 'mua'), 'mua từ ai?', 0, 0, 100, 'red')
g.clear_at('03-22')
g = G('gGuess', '03-22', h=260)
g.text('03-22', T('03-22', 'gia'), 'gia đình?', 0, -50, 100, 'red')
g.text('03-22', T('03-22', 'chỉ'), 'chỉ là đoán', 0, 70, 64, 'red')
g.clear_at('03-23')

# ===== 03-23: tóm lại (đỏ) =====
g = G('gSum', '03-23', h=400)
g.text('03-23', T('03-23', 'tên'), 'tên: Lange', 0, -120, 76, 'red')
g.text('03-23', T('03-23', 'phần'), 'phần lớn vốn: nhóm Blümlein', 0, 0, 58, 'red')
g.text('03-23', T('03-23', 'cả'), 'cả hãng: Richemont', 0, 120, 76, 'red')
g.clear_at('03-24')

# ===== 03-24: còn của gia đình không? =====
g = G('gStill', '03-24', h=330)
g.text('03-24', T('03-24', 'còn'), 'còn của gia đình?', 0, -80, 84, 'red')
g.text('03-24', T('03-24', 'tập'), 'tập đoàn', -200, 70, 60, 'red')
g.shape('03-24', T('03-24', 'tập') + 0.5, 'arrow', 0.4, 'red', **{'from': [-80, 70], 'to': [60, 70]})
g.text('03-24', T('03-24', 'tập', 1), 'tập đoàn', 200, 70, 60, 'red')
g.clear_at('03-25')

# ===== 03-25: nghiêng về =====
g = G('gLean', '03-25', h=330)
g.text('03-25', T('03-25', 'nghiêng'), 'tên + tinh thần: của gia đình', 0, -60, 64, 'red')
g.text('03-25', T('03-25', 'quyền'), 'quyền sở hữu: không', 0, 60, 70, 'red')
g.clear_at('03-26')

# ===== 03-26: chưa biết, bạn nghiêng phía khác =====
g = G('gEnd', '03-26', h=440)
g.text('03-26', T('03-26', 'chưa'), 'chưa biết', 0, -150, 90, 'red')
g.text('03-26', T('03-26', 'giữ'), 'Walter Lange giữ bao nhiêu?', 0, -40, 56, 'red')
g.text('03-26', T('03-26', 'bạn'), 'bạn: nghiêng phía khác', 0, 90, 62, 'red')
ink.save()

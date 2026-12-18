#!/usr/bin/env python3
"""Nét vẽ độc lập trên giấy + box nét trên ảnh + refs + id ảnh rơi lần hai cho chương 02 của PS-02 (thư viện: tools/render/ink.py).
Mốc `T(câu, từ)` = giây từ đầu câu tới từ nghe được (words.json, do whisper nghe — giọng Vbee đọc tên riêng khác chữ, nên dùng từ như đã nghe) trừ 0,15 s.
Dẫn truyện = mực đen; ý kiến/nhắc/lời chỉ một người kể = mực đỏ. Font PatrickHand không có ✗ ↔ ↛: dùng hình cross/arrow hoặc chữ.
Chạy SAU retime.py/apply_alignment.py, rồi: build_part.py <section> --all. Chạy lại nhiều lần vẫn cho cùng kết quả."""
import os, sys, json, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../../tools/render'))
from ink import Ink
# ink.py cần đủ các khoá này ở mọi câu (plan chương này bỏ trống khi không có)
_p = os.path.join(HERE, 'chapters.json'); _d = json.load(open(_p))
for _l in _d['chapters'][0]['lines']:
    for _k in ('lands', 'clear', 'flags', 'sfx', 'marks'): _l.setdefault(_k, [])
json.dump(_d, open(_p, 'w'), ensure_ascii=False, indent=1)
ink = Ink(HERE); L = ink.L
G = ink.group; cam = ink.cam
W = json.load(open(os.path.join(HERE, 'words.json')))
norm = lambda t: re.sub(r'[^\w]', '', unicodedata.normalize('NFC', t.lower()))

def T(line, kw, nth=0):
    """giây từ đầu câu tới từ (khớp đầu từ, lần thứ nth) trừ 0,15 s; không thấy thì lấy 30% câu"""
    a = L[line]['audio']; ws = W[os.path.basename(a['file'])]['words']; k = norm(kw); c = 0
    for w in ws:
        if norm(w['w']).startswith(k):
            if c == nth: return round(max(0.0, w['start'] - 0.15), 2)
            c += 1
    print('cảnh báo: không thấy từ', repr(kw), 'trong', line); return round(a['dur'] * 0.3, 2)

# ===== ảnh rơi lần hai cần id riêng (R: một id một vị trí) =====
def rename(first, last, old, new):
    on = False
    for i in ink.order:
        if i == first: on = True
        if on:
            l = L[i]
            for k in ('evidence', 'desk', 'focus'):
                if k in l and l[k]: l[k] = [new if x == old else x for x in l[k]]
            for k in ('lands', 'clear'):
                for e in l.get(k, []):
                    if e.get('evidence') == old: e['evidence'] = new
            for m in l['marks']:
                if m['evidence'] == old: m['evidence'] = new
        if i == last: break
rename('02-10', '02-12', 'e22', 'e22@2')
rename('02-29', '02-34', 'e19', 'e19@2')

# ===== ảnh minh hoạ nhỏ + nguồn dưới mỗi ảnh (R6.1.8) =====
REF = {
 'e01': 'ref: R. Rössing, Deutsche Fotothek, 1952, CC BY-SA 3.0 de',
 'e06': 'ref: A. Lange & Söhne, ảnh press kit',
 'e15': 'ref: R. Thiémard, 11.1989, CC BY-SA 2.0',
 'e22': 'ref: P. Braun, phỏng vấn Blümlein 1999, trích ngắn',
 'e35': 'ref: P. Braun, phỏng vấn Blümlein 1999, trích ngắn',
 'e23': 'ref: P. Braun, phỏng vấn Blümlein 1999, trích ngắn',
 'e19': 'ref: P. Braun, phỏng vấn Blümlein 1999, trích ngắn',
 'e20': 'ref: P. Braun, phỏng vấn Blümlein 1999, trích ngắn',
 'e21': 'ref: P. Braun, phỏng vấn Blümlein 1999, trích ngắn',
 'e36': 'ref: P. Braun, phỏng vấn Blümlein 1999, trích ngắn',
 'e24': 'ref: P. Braun, phỏng vấn Blümlein 1999, trích ngắn',
 'e25': 'ref: A. Lange & Söhne, trang "is reborn", trích ngắn',
}
for l in ink.ch['lines']:
    l['refs'] = {}
    if not l.get('focus'): l['focus'] = None   # focus [] làm mờ cả bàn; None = không mờ gì
    for ld in l.get('lands', []):
        ld.pop('same_row', None)
        if abs(ld['at'] - l['audio']['start']) < 0.05: ld['at'] = l['audio']['start']   # ảnh rơi đúng đầu câu (nhóm nét cùng câu nằm dưới ảnh)
        l['refs'][ld['evidence']] = REF[ld['evidence'].split('@')[0]]

# ===== box nét trên ảnh (phân số của ảnh; đọc từ ảnh gốc, xem references/boxes.md) =====
BOX = {
 ('02-1', 'hai nghìn'): [[0.77, 0.38, 0.94, 0.64]],                                   # e22: "knapp 2000"
 ('02-5', 'Günter'): [[0.07, 0.36, 0.46, 0.85]],                                      # e06: người trái
 ('02-5', 'Walter Lange'): [[0.70, 0.42, 0.99, 0.88]],                                # e06: người phải
 ('02-10', 'hai nghìn'): [[0.77, 0.38, 0.94, 0.64]],                                  # e22@2
 ('02-12', 'gánh nặng'): [[0.26, 0.47, 0.63, 0.72]],                                  # e35: Altlasten eines unflexiblen «VEB»
 ('02-13', 'không hối tiếc'): [[0.80, 0.17, 0.97, 0.46], [0.03, 0.58, 0.71, 0.88]],   # e23: Wir bedauern / also nicht … zu haben
 ('02-19', 'bảy'): [[0.62, 0.07, 0.84, 0.27]],                                        # e19: 7. Dezember 1990
 ('02-19', 'Lange Uhren'): [[0.56, 0.30, 0.80, 0.49]],                                # e19: «Lange Uhren GmbH»
 ('02-20', 'cảm xúc'): [[0.56, 0.25, 0.70, 0.82]],                                    # e21: Gefühlen
 ('02-21', 'tinh thần tập thể'): [[0.02, 0.50, 0.23, 0.74]],                          # e36: kollektiven Geist
 ('02-23', 'nhà riêng'): [[0.20, 0.57, 0.40, 0.86]],                                  # e20: Privatanschrift
 ('02-27', 'không có đồng hồ'): [[0.04, 0.40, 0.26, 0.62]],                           # e25: have any watches
 ('02-28', 'một tầm nhìn'): [[0.58, 0.70, 0.93, 0.93]],                               # e25: We only had the vision of
 ('02-29', 'tăng vốn'): [[0.71, 0.52, 0.92, 0.73]],                                   # e19@2: Kapitalerhöhung
 ('02-29', 'đa số'): [[0.03, 0.75, 0.20, 0.95]],                                      # e19@2: mehrheitlich
 ('02-30', 'không có gì'): [[0.04, 0.70, 0.58, 0.93]],                                # e25: employees, any premises or any machinery
 ('02-35', 'một chục'): [[0.51, 0.40, 0.76, 0.66]],                                   # e24: ein gutes Dutzend
}
for l in ink.ch['lines']:
    for m in l['marks']:
        b = BOX.get((l['id'], m['keyword']))
        if b: m['box'] = b
        else: print('cảnh báo: chưa có box cho', l['id'], m['keyword'])
        if m['type'] == 'link': m['type'] = 'underline'   # 02-30: trang không có kiểu 'link'
# nét đầu của 02-19 không bắt đầu đúng lúc ảnh còn đang rơi
m = L['02-19']['marks'][0]; t = round(L['02-19']['audio']['start'] + 0.5, 2)
if m['start'] < t:
    for s in L['02-19']['sfx']:
        if s['sound'] == 'pen' and abs(s['at'] - m['start']) < 1e-6 and not s.get('ink'): s['at'] = t
    m['start'] = t

# ===== 02-1..2: Mannesmann, chưa kiểm chứng =====
g = G('gA', '02-1', h=210)
g.text('02-1', T('02-1', 'Manesman'), 'Mannesmann', 0, -50, 70)
g.text('02-1', T('02-1', 'chưa'), 'chưa kiểm chứng', 0, 50, 62, 'red')
g.clear_at('02-3')
cam(['02-1'], 'ink', ['e22', 'gA'])

# ===== 02-3..4: câu hỏi mở =====
g = G('gQ', '02-3', h=240)
g.text('02-3', T('02-3', 'đúng'), 'đúng hay sai?', 0, 0, 110, 'red')
g.clear_at('02-5')

# ===== 02-6: chỉ một nguồn (đỏ) =====
g = G('gSrc', '02-6', h=230)
g.text('02-6', T('02-6', 'chỉ'), '1 nguồn:', 0, -45, 70, 'red')
g.text('02-6', T('02-6', 'phỏng'), 'phỏng vấn cuối thập niên 90', 0, 50, 50, 'red')
g.clear_at('02-7')
cam(['02-6'], 'ink', ['e06', 'gSrc'])

# ===== 02-7: GUB, 1951 =====
g = G('gGub', '02-7', h=300)
g.text('02-7', T('02-7', 'Gale'), 'GUB', -230, -80, 100)
g.text('02-7', T('02-7', 'nhà'), 'tổng công ty nhà nước', 150, -80, 44)
g.text('02-7', T('02-7', 'gộp'), 'gộp các hãng cũ', 0, 25, 56)
g.text('02-7', T('02-7', '551'), '1951', 0, 120, 100)
g.clear_at('02-8')

# ===== 02-8: 1989 =====
g = G('gY89', '02-8', h=250)
g.text('02-8', T('02-8', 'Năm'), '1989', 0, -50, 110)
g.text('02-8', T('02-8', 'bang'), 'Blümlein ↔ lãnh đạo GUB'.replace('↔', 'và'), 0, 70, 50)
g.clear_at('02-9')

# ===== 02-9: hồi ký Lange, bất thành =====
g = G('gMem', '02-9', h=290)
g.text('02-9', T('02-9', 'Vantelang'), 'hồi ký Walter Lange', 0, -90, 56)
g.text('02-9', T('02-9', 'không'), 'hai bên: bất thành', 0, 0, 62)
g.text('02-9', T('02-9', 'mơ'), 'lãnh đạo còn mơ hồ về kinh tế thị trường', 0, 90, 38)
g.clear_at('02-10')
cam(['02-9'], 'ink', ['e15', 'gMem'])

# ===== 02-11: Blümlein từ chối =====
g = G('gNo', '02-11', h=170)
g.text('02-11', 0.0, 'Blümlein', -290, 0, 70)
g.shape('02-11', 0.35, 'cross', 0.35, r=[-80, -40, -20, 20])
g.text('02-11', 0.5, 'nhận GUB', 150, 0, 70)
g.clear_at('02-12')

# ===== 02-14..15: đúng hay sai, ý kiến của mình (đỏ) =====
g = G('gV', '02-14', h=200)
g.text('02-14', T('02-14', 'đúng'), 'đúng / sai?', 0, 0, 100, 'red')
g.clear_at('02-16')
g = G('gOp', '02-15', h=470)
g.text('02-15', 0.0, 'theo mình', 0, -190, 54, 'red')
g.text('02-15', T('02-15', 'nghiêng'), 'nghiêng về ĐÚNG', 0, -100, 84, 'red')
g.text('02-15', T('02-15', 'gánh'), 'gánh cả bộ máy GUB', 0, 20, 56, 'red')
g.shape('02-15', T('02-15', 'cái'), 'arrow', 0.4, 'red', **{'from': [0, 65], 'to': [0, 125]})
g.text('02-15', T('02-15', 'cái') + 0.4, 'tên Lange khó đứng riêng', 0, 190, 56, 'red')
g.clear_at('02-16')
cam(['02-14'], 'ink', ['e23', 'gV']); cam(['02-15'], 'ink', ['gV', 'gOp'])

# ===== 02-16..17: chỉ nghe một phía (đỏ) =====
g = G('gOne', '02-16', h=270)
g.text('02-16', T('02-16', 'chỉ'), 'chỉ nghe 1 phía', 0, -60, 70, 'red')
g.text('02-16', T('02-16', 'người'), 'người tự biện hộ cho mình', 0, 55, 54, 'red')
g.shape('02-16', T('02-16', 'chính') + 0.3, 'wave', 0.5, 'red', **{'from': [-300, 90], 'to': [300, 90]})
g.clear_at('02-17')
g = G('gFac', '02-17', h=230)
g.text('02-17', T('02-17', 'nhà'), 'công nhân nhà máy', 0, -45, 62, 'red')
g.text('02-17', T('02-17', 'chưa'), 'chưa nghe lời nào', 0, 50, 62, 'red')
g.clear_at('02-19')

# ===== 02-19: 7.12.1990 =====
g = G('gMove', '02-19', h=250)
g.text('02-19', T('02-19', 'Glass'), 'Glashütte', -260, -40, 60)
g.shape('02-19', T('02-19', 'miền') - 0.5, 'arrow', 0.45, **{'from': [-110, -40], 'to': [30, -40]})
g.text('02-19', T('02-19', 'miền'), 'miền Tây', 230, -40, 60)
g.text('02-19', T('02-19', 'đăng'), 'đăng ký lại hãng', 0, 70, 56)
g.clear_at('02-20')
cam(['02-19'], 'ink', ['e19', 'gMove'])

# ===== 02-22: cả hai ý chỉ có từ Blümlein (đỏ) =====
g = G('gSole', '02-22', h=270)
g.text('02-22', T('02-22', 'chỉ'), 'chỉ có từ Blümlein', 0, -60, 66, 'red')
g.text('02-22', T('02-22', 'chưa'), 'chưa có người thứ hai xác nhận', 0, 55, 46, 'red')
g.clear_at('02-23')
cam(['02-22'], 'ink', ['e36', 'gSole'])

# ===== 02-24..26: nhà bạn học cũ, từ số không =====
g = G('gMatch', '02-24', h=210)
g.text('02-24', T('02-24', 'Cả'), 'Lange + Blümlein', 0, -40, 66)
g.text('02-24', T('02-24', 'chi'), 'cùng kể: khớp', 0, 55, 58)
g.clear_at('02-25')
g = G('gOld', '02-25', h=290)
g.text('02-25', T('02-25', 'hãng'), 'hãng trăm năm tuổi', 0, -80, 58)
g.shape('02-25', T('02-25', 'mở'), 'arrow', 0.4, **{'from': [0, -35], 'to': [0, 25]})
g.text('02-25', T('02-25', 'nhà'), 'nhà bạn học cũ', 0, 95, 66)
g.clear_at('02-26')
g = G('gZero', '02-26', h=210)
g.text('02-26', T('02-26', 'Hãng'), 'lời hãng', 0, -55, 50, 'red')
g.text('02-26', T('02-26', 'từ'), 'từ số 0', 0, 45, 100)
g.clear_at('02-27')

# ===== 02-31..33: đa số là bao nhiêu? (đỏ) =====
g = G('gMaj', '02-31', h=220)
g.text('02-31', T('02-31', 'Đa'), 'đa số', -180, 0, 110, 'red')
g.text('02-31', T('02-31', 'bao'), '= ?', 230, 0, 110, 'red')
g.clear_at('02-33')
g = G('gNoNum', '02-32', h=210)
g.text('02-32', T('02-32', 'Mình'), 'chưa có con số', 0, -45, 62, 'red')
g.text('02-32', T('02-32', 'đáng'), 'đáng tin', 0, 50, 62, 'red')
g.shape('02-32', T('02-32', 'đáng') + 0.6, 'wave', 0.5, 'red', **{'from': [-150, 85], 'to': [150, 85]})
g.clear_at('02-33')
g = G('gRem', '02-33', h=290)
g.text('02-33', T('02-33', 'nhớ'), 'nhớ câu hỏi này', 0, -70, 66, 'red')
g.shape('02-33', T('02-33', 'quay') - 0.7, 'arrow', 0.4, 'red', **{'from': [0, -25], 'to': [0, 35]})
g.text('02-33', T('02-33', 'quay'), 'sẽ quay lại', 0, 100, 66, 'red')
g.clear_at('02-34')

# ===== 02-36..37: một chục người, chưa có đồng hồ, bao giờ có chiếc đầu tiên =====
g = G('gTen', '02-36', h=190)
g.text('02-36', T('02-36', 'Một'), 'một chục người', -235, 0, 56)
g.text('02-36', T('02-36', 'chưa'), '0 chiếc đồng hồ', 245, 0, 56)
g.shape('02-36', T('02-36', 'bán'), 'wave', 0.4, 'red', **{'from': [90, 38], 'to': [400, 38]})
g = G('gFirst', '02-37', h=190)
g.text('02-37', T('02-37', 'chiếc'), 'chiếc đầu tiên?', 0, 0, 96, 'red')

ink.save()

#!/usr/bin/env python3
"""Gán `box` cho marks của chương 05 (ước lượng bằng đếm ký tự + nhìn ảnh; chạy lại được).
Chạy SAU retime/apply_alignment, TRƯỚC build_part."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, 'chapters.json'); d = json.load(open(F))
L = {l['id']: l for l in d['chapters'][0]['lines']}
def tb(W, H, left, right, n, yc, hh):
    def f(i0, i1, y):
        x0 = left + i0 * (right - left) / n; x1 = left + i1 * (right - left) / n
        return [round(x0 / W, 3), round((yc[y] - hh) / H, 3), round(x1 / W, 3), round((yc[y] + hh) / H, 3)]
    return f
e38 = lambda n, : None
# e38 1288x223: dòng 2 = 96 ký tự, dòng 3 = 96, dòng 4 = 97, dòng 5 = 55 (không canh đều)
Y38 = [20, 62, 104, 145, 186]
l2 = tb(1288, 223, 22, 1255, 96, Y38, 17); l3 = tb(1288, 223, 22, 1255, 96, Y38, 17); l4 = tb(1288, 223, 22, 1255, 97, Y38, 17); l5 = tb(1288, 223, 22, 775, 55, Y38, 17)
Y68 = [19, 55, 91, 127]; a2 = tb(1185, 144, 22, 1160, 90, Y68, 15); a3 = tb(1185, 144, 22, 1160, 90, Y68, 15); a4 = tb(1185, 144, 22, 380, 30, Y68, 15)
Y65 = [18, 54, 90, 126, 162]; b1 = tb(1185, 180, 22, 1160, 94, Y65, 15); b2 = tb(1185, 180, 22, 1100, 98, Y65, 15); b3 = tb(1185, 180, 22, 1160, 96, Y65, 15); b5 = tb(1185, 180, 22, 1160, 97, Y65, 15)
Y66 = [20, 55, 90, 125]; c1 = tb(1185, 150, 22, 1160, 92, Y66, 15); c2 = tb(1185, 150, 22, 1160, 98, Y66, 15)
Y67 = [19, 54, 89, 124]; m3 = tb(1185, 140, 22, 1160, 96, Y67, 15); m4 = tb(1185, 140, 22, 1160, 96, Y67, 15)
Y46 = [27, 62, 95]; h2 = tb(672, 105, 24, 610, 69, Y46, 14); h3 = tb(672, 105, 24, 625, 65, Y46, 14)
Y39 = [0, 0, 0, 0, 466, 523]; z4 = tb(2268, 664, 145, 2105, 83, Y39, 28); z5 = tb(2268, 664, 145, 2105, 90, Y39, 28)
B = {
 ('05-1', 'e38'): [l2(28, 41, 1)],
 ('05-2', 'e68'): [a2(87, 90, 1), a3(0, 41, 2)],
 ('05-4', 'e38'): [l2(76, 87, 1)],
 ('05-5', 'e38'): [l2(93, 96, 1), l3(0, 7, 2)],
 ('05-7', 'e38'): [l4(82, 97, 3), l5(0, 4, 4)],
 ('05-8', 'e38'): [l5(5, 54, 4)],
 ('05-9', 'e09'): [[0.465, 0.355, 0.71, 0.41]],
 ('05-9', 'e65'): [b3(17, 75, 2)],
 ('05-10', 'e65'): [b5(7, 66, 4)],
 ('05-10', 'e66'): [c1(0, 58, 0)],
 ('05-11', 'e65'): [b1(87, 94, 0), b2(0, 9, 1)],
 ('05-11', 'e66'): [c2(0, 67, 1)],
 ('05-12', 'e07'): [[0.895, 0.155, 1.0, 0.64]],
 ('05-13', 'e67'): [m3(13, 47, 2)],
 ('05-15', 'e46'): [h2(3, 40, 1)],
 ('05-16', 'e39'): [z4(52, 83, 4), z5(0, 51, 5)],
 ('05-20', 'e38'): [l4(24, 97, 3), l5(0, 4, 4)],
 ('05-20', 'e68'): [a3(42, 90, 2), a4(0, 28, 3)],
 ('05-23', 'e10'): [[0.14, 0.14, 0.325, 0.215]],
}
B[('05-13', 'e67u')] = [m4(0, 96, 3)]
n = 0
for lid, l in L.items():
    for m in l['marks']:
        k = (lid, m['evidence'].split('@')[0])
        if k == ('05-13', 'e67') and m['type'] == 'underline': k = ('05-13', 'e67u')
        if k == ('05-15', 'e46') and m['keyword'] == 'đa số vốn': m['box'] = [h2(44, 69, 1), h3(0, 65, 2)]; n += 1; continue
        if k in B: m['box'] = B[k]; n += 1
        else: print('THIẾU box', k, m['keyword'])
# ảnh rơi lần hai (e38, e68 ở 05-19..05-22) phải có id riêng 'eNN@2' (page.html đánh dấu theo id)
def sub(v):
    if isinstance(v, str): return v + '@2' if v in ('e38', 'e68') else v
    if isinstance(v, list): return [sub(x) for x in v]
    if isinstance(v, dict): return {sub(k): sub(x) if k != 'at' else x for k, x in v.items()}
    return v
for lid in ('05-19', '05-20', '05-21', '05-22'):
    l = L[lid]
    for key in ('evidence', 'desk', 'lands', 'clear', 'focus', 'refs', 'labels'):
        if key in l and l[key] is not None: l[key] = sub(l[key])
    for m in l['marks']: m['evidence'] = sub(m['evidence'])
    for c in l.get('clear', []): c['evidence'] = sub(c['evidence'])
# nhãn chỉ ở ảnh có trong `labels` (label_for); bỏ tiền tố "eNN: " lẫn trong chữ nhãn
for l in L.values():
    if l.get('label'):
        l['label_for'] = list(l['labels']); 
        for k in l['labels']: l['labels'][k] = l['labels'][k].split(': ', 1)[-1] if l['labels'][k][:1] == 'e' and l['labels'][k][3:5] == ': ' else l['labels'][k]
        if l['label'][:1] == 'e' and l['label'][3:5] == ': ': l['label'] = l['label'][5:]
# 05-1: ô tròn "près de 1'600" lệch phải ~3 ký tự
for m in L['05-1']['marks']:
    if not m.get('_shifted'): m['box'] = [[round(b[0] - 0.03, 3), b[1], round(b[2] - 0.03, 3), b[3]] for b in m['box']]
# ảnh rơi ngay đầu câu: 'at' trùng start câu (nhóm mực cùng câu phải thấy ảnh đã nằm trên bàn)
for l in L.values():
    for ld in l['lands']:
        if 0 < ld['at'] - l['audio']['start'] < 0.1:
            for x in l['sfx']:
                if x.get('at') == ld['at']: x['at'] = l['audio']['start']
            ld['at'] = l['audio']['start']
json.dump(d, open(F, 'w'), ensure_ascii=False, indent=1); print('box cho', n, 'mark')

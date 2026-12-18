#!/usr/bin/env python3
"""So sánh hai file words.json (cùng bố cục: {tên_file_câu: {text, words: [{w, start, end}]}}), ví dụ bản Mac và bản Linux.
Dùng: python3 compare_words.py <words.a.json> <words.b.json>
In: số câu, số từ, tỉ lệ từ khớp chữ, độ lệch thời điểm (giây) của các từ khớp, và các câu lệch nhiều nhất.
Thoát mã 0 luôn (chỉ báo cáo)."""
import sys, json, re, unicodedata, difflib, statistics as st

norm = lambda t: re.sub(r'[^\w]', '', unicodedata.normalize('NFC', t.lower()))
a = json.load(open(sys.argv[1], encoding='utf-8'))
b = json.load(open(sys.argv[2], encoding='utf-8'))
keys = sorted(set(a) & set(b))
print(f'câu: A={len(a)} B={len(b)} chung={len(keys)}; chỉ có ở A={len(set(a) - set(b))}, chỉ có ở B={len(set(b) - set(a))}')
nA = nB = matched = 0
ds, de, per = [], [], []
for k in keys:
    wa = [w for w in a[k]['words'] if norm(w['w'])]
    wb = [w for w in b[k]['words'] if norm(w['w'])]
    nA += len(wa); nB += len(wb)
    sm = difflib.SequenceMatcher(None, [norm(w['w']) for w in wa], [norm(w['w']) for w in wb], autojunk=False)
    m = 0; sd = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for x in range(i2 - i1):
                p, q = wa[i1 + x], wb[j1 + x]
                ds.append(abs(p['start'] - q['start'])); de.append(abs(p['end'] - q['end'])); sd.append(ds[-1]); m += 1
    matched += m
    per.append((k, len(wa), len(wb), m, max(sd) if sd else 0.0))
tot = max(nA, nB) or 1
print(f'từ: A={nA} B={nB}; khớp chữ {matched} ({100 * matched / tot:.1f}% của {tot})')
if ds:
    q = lambda v, p: sorted(v)[min(len(v) - 1, int(p * len(v)))]
    print(f'lệch thời điểm bắt đầu (giây), trên {len(ds)} từ khớp: trung bình {st.mean(ds):.3f}; trung vị {st.median(ds):.3f}; p95 {q(ds, .95):.3f}; lớn nhất {max(ds):.3f}')
    print(f'lệch thời điểm kết thúc (giây): trung bình {st.mean(de):.3f}; p95 {q(de, .95):.3f}; lớn nhất {max(de):.3f}')
bad = sorted(per, key=lambda r: (r[3] / max(r[1], r[2], 1), -r[4]))[:5]
print('5 câu lệch nhiều nhất (câu, số từ A, số từ B, số từ khớp, lệch thời điểm lớn nhất):')
for r in bad: print('  ', r[0], r[1], r[2], r[3], f'{r[4]:.3f}')

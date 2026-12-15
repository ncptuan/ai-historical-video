#!/usr/bin/env python3
"""Áp thời điểm căn từ (words.json từ transcribe_words.py) vào chapters.json.
- Đồng bộ `vi` của từng câu với script.vi.txt (nguồn của audio).
- Thời điểm nét mực = thời điểm từ khoá đầu tiên (whisper) - PAD; sfx 'pen' đi theo nét.
Từ whisper viết khác chữ (số, tên riêng) thì nội suy giữa hai từ khớp gần nhất; báo 'interp' để người xem biết.
Dùng: python3 apply_alignment.py <section_dir>"""
import sys, os, re, json, difflib, importlib.util, unicodedata
PAD = 0.3
sec = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('rv', os.path.join(here, '..', 'voice', 'render_voice.py'))
rv = importlib.util.module_from_spec(spec); spec.loader.exec_module(rv)
sents = rv.split_sentences(rv.parse_paragraphs(open(os.path.join(sec, 'script.vi.txt'), encoding='utf-8').read()))
d = json.load(open(os.path.join(sec, 'chapters.json')))
words = json.load(open(os.path.join(sec, 'words.json')))
L = d['chapters'][0]['lines']
assert len(sents) == len(L)
norm = lambda t: re.sub(r'[^\w]', '', unicodedata.normalize('NFC', t.lower()))
r2 = lambda x: round(x + 1e-9, 2)
report = []
for i, l in enumerate(L):
    l['vi'] = sents[i].strip()
    if not l['marks']: continue
    s = l['audio']['start']; D = l['audio']['dur']
    toks = l['vi'].split()
    wh = words[os.path.basename(l['audio']['file'])]['words']
    a = [norm(t) for t in toks]; b = [norm(w['w']) for w in wh]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    t_of = {}   # script token idx -> whisper start
    guess = {}  # từ nghe khác chữ: chia đều theo các từ whisper cùng khối 'replace'
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1): t_of[i1 + k] = wh[j1 + k]['start']
        elif tag == 'replace':
            for k in range(i1, i2): guess[k] = wh[min(j2 - 1, j1 + (k - i1) * (j2 - j1) // (i2 - i1))]['start']
    def tok_time(k):
        if k in t_of: return t_of[k], 'exact'
        if k in guess: return guess[k], 'heard-differently'
        lo = max((j for j in t_of if j < k), default=None); hi = min((j for j in t_of if j > k), default=None)
        t0 = t_of[lo] if lo is not None else 0.0
        t1 = t_of[hi] if hi is not None else D
        j0 = lo if lo is not None else -1; j1 = hi if hi is not None else len(toks)
        return t0 + (t1 - t0) * (k - j0) / (j1 - j0), 'interp'
    newmk = {}
    for m in l['marks']:
        kw = m['keyword'].split()
        pos = None
        for k in range(len(toks)):
            if [norm(x) for x in toks[k:k + len(kw)]] == [norm(x) for x in kw]: pos = k; break
        if pos is None:
            report.append((l['id'], m['keyword'], 'KHÔNG THẤY TỪ KHOÁ trong vi')); continue
        t, how = tok_time(pos)
        ke = r2(s + t); ms = r2(max(s, ke - PAD))
        report.append((l['id'], m['keyword'], how, round(t, 2), 'cũ', m['start'], 'mới', ms))
        newmk[m['start']] = ms
        m['keyword_est'] = ke; m['start'] = ms; m['timing'] = 'aligned' if how == 'exact' else 'aligned-approx'
    for e in l['sfx']:
        if e['sound'] == 'pen' and e['at'] in newmk: e['at'] = newmk[e['at']]
    l['flags'] = [('căn từ ASR (mlx-whisper)' if f == 'ước lượng thời điểm' else f) for f in l['flags']]
    if not any('căn từ' in f for f in l['flags']): l['flags'].append('căn từ ASR (mlx-whisper)')
d['chapters'][0]['timing_note'] = ("Thời điểm câu tính từ độ dài thật của voice-parts (ffprobe) + gap 0,522 s. "
    f"Thời điểm nét mực căn bằng mlx-whisper (word timestamps, từng câu), nét bắt đầu {PAD} s trước từ khoá; "
    "'aligned-approx' = whisper nghe từ khoá khác chữ (số, tên riêng) nên lấy theo từ whisper ở cùng vị trí.")
json.dump(d, open(os.path.join(sec, 'chapters.json'), 'w'), ensure_ascii=False, indent=2); open(os.path.join(sec, 'chapters.json'), 'a').write('\n')
for r in report: print(*r)

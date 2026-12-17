#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""Tính lại thời điểm trong chapters.json theo độ dài thật của voice-parts/s_*.mp3 (ffprobe) + gap.mp3.
Cập nhật: audio.start/dur của từng câu, start/dur của đoạn, est_seconds, và dịch lands/clear/sfx theo đầu câu.
Thời điểm nét mực chỉ được ước lượng lại (vị trí chữ khoá trong câu); căn từ thật làm bằng tools/align/.
Nếu có voice-parts/timing.json (voice gen một lượt, tools/align/align_longtake.py) thì lấy start/dur câu từ đó, không cộng gap.
Chạy lại nhiều lần vẫn cho cùng kết quả. Dùng: retime.py <section_dir>"""
import sys, os, json, subprocess
sec = os.path.abspath(sys.argv[1])
path = os.path.join(sec, 'chapters.json'); d = json.load(open(path))
c = d['chapters'][0]; L = c['lines']
r2 = lambda x: round(x + 1e-9, 2)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(sec, f)]))
tf = os.path.join(sec, 'voice-parts', 'timing.json'); TM = json.load(open(tf))['sentences'] if os.path.exists(tf) else None
if TM: assert len(TM) == len(L), f'timing.json {len(TM)} câu, chapters.json {len(L)} câu'
gap = 0.0 if TM else dur('voice-parts/gap.mp3'); t = 0.0; moved = []
for i, l in enumerate(L):
    a = l['audio']; D = TM[i]['dur'] if TM else dur(a['file']); old = a['start']; ns = r2(TM[i]['start'] if TM else t); delta = ns - old
    newmk = {}
    for m in l['marks']:
        i = l['vi'].lower().find(m['keyword'].lower()); i = max(i, 0)
        ke = r2(ns + D * i / len(l['vi'])); newmk[m['start']] = r2(max(ns, ke - 0.5)); m['keyword_est'] = ke; m['start'] = newmk[m['start']]
    for k in ('lands', 'clear'):
        for e in l.get(k, []):
            if 'at' in e: e['at'] = r2(e['at'] + delta)
    for s in l['sfx']:
        s['at'] = newmk[s['at']] if s['sound'] == 'pen' and s['at'] in newmk else r2(s['at'] + delta)
    if abs(a['dur'] - D) > 0.005 or abs(delta) > 0.005: moved.append((l['id'], a['dur'], r2(D)))
    a['start'] = ns; a['dur'] = r2(D); a.pop('stale', None); t += D + gap
by = {l['id']: l['audio'] for l in L}
for s in c['segments']:
    x, y = by[s['from']], by[s['to']]; s['start'] = x['start']; s['dur'] = r2(y['start'] + y['dur'] - x['start'])
c['est_seconds'] = r2(L[-1]['audio']['start'] + L[-1]['audio']['dur'])
json.dump(d, open(path, 'w'), ensure_ascii=False, indent=2); open(path, 'a').write('\n')
total = dur('voice.mp3')
print(f"{len(moved)} câu đổi thời lượng/vị trí; tổng {c['est_seconds']} s so với voice.mp3 {total:.2f} s (lệch {abs(total - c['est_seconds']):.2f})")
for m in moved: print('  ', *m)
if abs(total - c['est_seconds']) > 0.1: print('CẢNH BÁO: lệch > 0,1 s: voice.mp3 có thể không phải ghép từ voice-parts hiện tại')

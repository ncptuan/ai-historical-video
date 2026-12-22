#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# ///
"""Kiểm gói đăng của một tập: đủ file, độ dài title và description, kích thước thumbnail, mốc chương, ảnh thumbnail có trong evidence.
In một JSON {ok, problems[]}; thoát 1 khi có vấn đề."""
import argparse, glob, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import paths, sections, die

ap = argparse.ArgumentParser(description=__doc__); ap.add_argument('episode'); a = ap.parse_args()
p = paths(a.episode); out = p['out']; bad = []; n = len(sections(a.episode))
def read(f):
    return open(f, encoding='utf-8').read().strip() if os.path.exists(f) else (bad.append(f'thiếu {os.path.relpath(f, p["ws"])}') or '')
def size(f):
    if not os.path.exists(f): bad.append(f'thiếu {os.path.relpath(f, p["ws"])}'); return None
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True)
    return tuple(map(int, r.stdout.strip().rstrip(',').split(',')[:2])) if r.stdout.strip() else None
def title(f, where):
    t = read(f)
    if t and not 30 <= len(t) <= 50: bad.append(f'{where}: title {len(t)} ký tự (cần 30–50)')
    return t
title(os.path.join(out, 'long', 'title.txt'), 'long')
d = read(os.path.join(out, 'long', 'description.txt'))
if d:
    if not 3000 <= len(d) <= 4000: bad.append(f'long: description {len(d)} ký tự (cần 3000–4000)')
    marks = re.findall(r'^(\d+):(\d{2}) ', d, re.M)
    if len(marks) != n: bad.append(f'long: description có {len(marks)} mốc chương, tập có {n} chương')
    if not marks or marks[0] != ('0', '00'): bad.append('long: mốc đầu phải là 0:00')
if size(os.path.join(out, 'long', 'thumbnail.jpg')) not in (None, (1280, 720)): bad.append('long: thumbnail phải 1280×720')
for i in range(1, n + 1):
    c = os.path.join(out, 'short', f'chuong_{i:02d}'); t = title(os.path.join(c, 'title.txt'), f'chương {i}')
    cap = read(os.path.join(c, 'caption.txt'))
    if t and cap and not cap.startswith(t): bad.append(f'chương {i}: caption phải bắt đầu bằng title')
    if size(os.path.join(c, 'thumbnail.jpg')) not in (None, (1080, 1920)): bad.append(f'chương {i}: thumbnail phải 1080×1920')
tj = os.path.join(out, 'thumbnails.json')
if os.path.exists(tj):
    for k, s in json.load(open(tj, encoding='utf-8')).items():
        for l in s['layers']:
            if l['k'] == 'card' and not glob.glob(os.path.join(p['evidence'], l['file'].split('-')[0].split('.')[0] + '-*')): bad.append(f"thumbnail {k}: ảnh {l['file']} không có trong evidence")
else: bad.append('thiếu thumbnails.json')
print(json.dumps(dict(ok=not bad, problems=bad), ensure_ascii=False, indent=1)); sys.exit(1 if bad else 0)

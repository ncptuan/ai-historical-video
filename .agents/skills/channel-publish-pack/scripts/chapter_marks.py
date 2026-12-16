#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# ///
"""In mốc thời gian từng chương của một tập, đo từ video.mp4 thật: intro (nếu có) rồi các chương nối liền.
Chương 1 gán 0:00 (YouTube bắt đầu chương từ 0:00). Thiếu video.mp4 của chương nào thì dừng, không đoán."""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import paths, sections, duration, chapter_names, die

ap = argparse.ArgumentParser(description=__doc__); ap.add_argument('episode'); ap.add_argument('--no-intro', action='store_true', help='không cộng độ dài intro')
a = ap.parse_args(); p = paths(a.episode); names = chapter_names(a.episode)
intro = 0.0 if a.no_intro or not os.path.exists(p['intro']) else duration(p['intro'])
t = intro; out = []
for i, s in enumerate(sections(a.episode), 1):
    v = os.path.join(p['script'], s, 'video.mp4')
    if not os.path.exists(v): die(f'thiếu video.mp4 của {s}: {v}')
    d = duration(v); start = 0.0 if i == 1 else t; sec = int(round(start))
    out.append(dict(chapter=i, name=names.get(i, ''), start=round(start, 1), mark=f'{sec // 60}:{sec % 60:02d}', duration=round(d, 1))); t += d
print(json.dumps(dict(episode=a.episode, intro=round(intro, 1), total_without_outro=round(t, 1), chapters=out), ensure_ascii=False, indent=1))

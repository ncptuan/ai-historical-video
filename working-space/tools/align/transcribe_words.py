#!/usr/bin/env python3
"""Căn từ: chạy mlx-whisper trên từng voice-parts/s_*.mp3, ghi words.json (thời điểm từng từ, tính từ đầu câu).
Dùng: ~/.venvs/align/bin/python transcribe_words.py <section_dir> [--model REPO]"""
import sys, json, glob, os
import mlx_whisper
sec = sys.argv[1]
model = sys.argv[sys.argv.index('--model') + 1] if '--model' in sys.argv else 'mlx-community/whisper-large-v3-turbo'
out = {}
for f in sorted(glob.glob(os.path.join(sec, 'voice-parts', 's_*.mp3'))):
    r = mlx_whisper.transcribe(f, path_or_hf_repo=model, language='vi', word_timestamps=True, condition_on_previous_text=False)
    words = [{'w': w['word'].strip(), 'start': round(w['start'], 3), 'end': round(w['end'], 3)} for s in r['segments'] for w in s['words']]
    out[os.path.basename(f)] = {'text': r['text'].strip(), 'words': words}
    print(os.path.basename(f), r['text'].strip()[:70], flush=True)
json.dump(out, open(os.path.join(sec, 'words.json'), 'w'), ensure_ascii=False, indent=1)

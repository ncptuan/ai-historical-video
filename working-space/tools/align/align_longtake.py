#!/usr/bin/env python3
"""Voice gen một lượt (ElevenLabs cả chương) -> cùng bố cục voice-parts/ như flow từng câu.
Chạy whisper (whisper_backend.py: mlx-whisper trên Mac, faster-whisper trên Linux) trên file dài, khớp từ với script.vi.txt (đã respell theo pronounce.json), rồi:
  - voice.mp3        = file dài + SPEECH_FILTER (giữ nguyên nhịp nghỉ tự nhiên, không ghép)
  - voice-parts/s_NNN.mp3 = lát cắt từng câu (liền nhau, không hở: hết câu này là đầu câu sau)
  - voice-parts/timing.json = start/dur từng câu trên trục thời gian voice.mp3 (retime.py đọc file này)
  - words.json       = thời điểm từng từ tính từ đầu câu (giống transcribe_words.py)
Câu sát nhau: điểm cắt = giữa khoảng lặng, nhưng không sớm hơn 0,15 s trước từ đầu của câu sau.
Dùng: ~/.venvs/align/bin/python align_longtake.py <section_dir> [--src voice-parts/part_01.mp3] [--model REPO]"""
import sys, os, re, json, glob, shutil, difflib, subprocess, unicodedata, importlib.util
import whisper_backend
sec = os.path.abspath(sys.argv[1])
arg = lambda k, dflt: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else dflt
src = os.path.join(sec, arg('--src', 'voice-parts/part_01.mp3'))
model = arg('--model', whisper_backend.DEFAULT_MODEL)
LEAD = 0.15
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('rv', os.path.join(here, '..', 'voice', 'render_voice.py'))
rv = importlib.util.module_from_spec(spec); spec.loader.exec_module(rv)
pron = rv.load_pronounce(rv.HERE / 'pronounce.json', rv.episode_pronounce_path(rv.Path(os.path.join(sec, 'script.vi.txt'))))
sents = rv.split_sentences(rv.parse_paragraphs(open(os.path.join(sec, 'script.vi.txt'), encoding='utf-8').read(), False, pron))
norm = lambda t: re.sub(r'[^\w]', '', unicodedata.normalize('NFC', t.lower()))
parts = os.path.join(sec, 'voice-parts')

# 1. whisper trên file dài
r = whisper_backend.transcribe(src, model)
W = [{'w': w['word'].strip(), 'start': w['start'], 'end': w['end']} for s in r['segments'] for w in s['words']]
W = [w for w in W if norm(w['w'])]
# 2. khớp toàn chương
toks = [(i, t) for i, s in enumerate(sents) for t in s.split()]
sm = difflib.SequenceMatcher(None, [norm(t) for _, t in toks], [norm(w['w']) for w in W], autojunk=False)
ts = [None] * len(toks); te = [None] * len(toks)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1): ts[i1 + k] = W[j1 + k]['start']; te[i1 + k] = W[j1 + k]['end']
    elif tag == 'replace':   # nghe khác chữ: chia đều theo các từ whisper cùng khối
        for k in range(i1, i2):
            w = W[min(j2 - 1, j1 + (k - i1) * (j2 - j1) // (i2 - i1))]; ts[k] = w['start']; te[k] = w['end']
matched = sum(1 for x in ts if x is not None)
def fill(a, fb):   # nội suy token không có thời điểm giữa hai token có thời điểm
    for k in range(len(a)):
        if a[k] is None:
            lo = max((j for j in range(k) if a[j] is not None), default=None); hi = min((j for j in range(k + 1, len(a)) if a[j] is not None), default=None)
            t0 = a[lo] if lo is not None else 0.0; t1 = a[hi] if hi is not None else fb
            j0 = lo if lo is not None else -1; j1 = hi if hi is not None else len(a)
            a[k] = t0 + (t1 - t0) * (k - j0) / (j1 - j0)
total_src = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
fill(ts, total_src); fill(te, total_src)
first = {}; last = {}
for k, (i, _) in enumerate(toks): first.setdefault(i, k); last[i] = k
on = [ts[first[i]] for i in range(len(sents))]; off = [te[last[i]] for i in range(len(sents))]
# 3. voice.mp3 + điểm cắt
os.makedirs(os.path.join(parts, '_stitched'), exist_ok=True)
for f in glob.glob(os.path.join(parts, 's_*')) + [os.path.join(sec, 'voice.mp3')]:
    if os.path.exists(f) and (not f.endswith('voice.mp3') or not os.path.exists(os.path.join(parts, '_stitched', 'voice.mp3'))):
        shutil.move(f, os.path.join(parts, '_stitched', os.path.basename(f)))
voice = os.path.join(sec, 'voice.mp3')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', rv.SPEECH_FILTER, '-c:a', 'libmp3lame', '-b:a', '128k', voice], check=True)
total = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', voice]))
cuts = [0.0]
for i in range(1, len(sents)):
    cuts.append(round(max((off[i - 1] + on[i]) / 2, on[i] - LEAD), 3) if on[i] > off[i - 1] else round(on[i], 3))
cuts.append(round(total, 3))
tm = []; words = {}
for i, s in enumerate(sents):
    name = f's_{i + 1:03d}.mp3'; a, b = cuts[i], cuts[i + 1]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', voice, '-c:a', 'libmp3lame', '-b:a', '128k', os.path.join(parts, name)], check=True)
    open(os.path.join(parts, name.replace('.mp3', '.txt')), 'w').write(f'longtake|{os.path.basename(src)}\n{s}')
    tm.append({'file': f'voice-parts/{name}', 'start': a, 'dur': round(b - a, 3), 'speech': [round(on[i], 3), round(off[i], 3)], 'text': s})
    ws = []
    for k in range(first[i], last[i] + 1):
        ws.append({'w': toks[k][1], 'start': round(ts[k] - a, 3), 'end': round(te[k] - a, 3)})
    words[name] = {'text': s, 'words': ws}
json.dump({'source': os.path.basename(src), 'total': round(total, 3), 'sentences': tm}, open(os.path.join(parts, 'timing.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(words, open(os.path.join(sec, 'words.json'), 'w'), ensure_ascii=False, indent=1)
print(f'{len(sents)} câu; khớp {matched}/{len(toks)} từ với whisper; voice.mp3 {total:.2f} s')
for i, t in enumerate(tm): print(f"s_{i + 1:03d} {t['start']:7.2f} +{t['dur']:5.2f}  nói {t['speech'][0]:7.2f}-{t['speech'][1]:7.2f}  {t['text'][:50]}")

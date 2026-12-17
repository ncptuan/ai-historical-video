#!/usr/bin/env python3
"""Dựng một đoạn của chương thành video-parts/seg_NN.mp4 (hình + tiếng), hoặc ghép các đoạn thành video.mp4.
  build_part.py <section_dir> <seg 1..N> [--stills t1,t2,..]   render một đoạn (hoặc chỉ xuất ảnh kiểm tra)
  build_part.py <section_dir> --concat                          ghép mọi seg_NN thành video.mp4 (master -14 LUFS một lần)
  build_part.py <section_dir> <seg> --audio-only                chỉ trộn lại tiếng (hình giữ nguyên); sau đó chạy --concat
  build_part.py <section_dir> --all                             render mọi đoạn rồi ghép
Cần lemo-opuscar ở ~/lemo-opuscar (node + .venv) và ffmpeg. Mốc đoạn lấy từ chapters.json, cắt tròn theo khung hình
(30 fps); đoạn cuối kéo dài thêm TAIL giây sau giọng; mỗi đoạn kéo dài tới đầu đoạn sau để khoảng nghỉ giữa các câu không bị mất khi ghép."""
import sys, os, json, shutil, subprocess, glob
HERE = os.path.dirname(os.path.abspath(__file__))
LEMO = os.path.expanduser('~/lemo-opuscar')
FPS = 30
PEN = {'circle': 0.9, 'underline': 0.7}

def sh(*a, cwd=None):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"lỗi: {' '.join(map(str, a))}\n{r.stdout}{r.stderr}")
    return r.stdout.strip()
def probe(f, what='format=duration'):
    return sh('ffprobe', '-v', 'error', '-show_entries', what, '-of', 'csv=p=0', f)

if '--all' in sys.argv:
    n = len(json.load(open(os.path.join(sys.argv[1], 'chapters.json')))['chapters'][0]['segments'])
    for i in range(1, n + 1): subprocess.run([sys.executable, __file__, sys.argv[1], str(i)], check=True)
    sys.exit(subprocess.run([sys.executable, __file__, sys.argv[1], '--concat']).returncode)
sec = os.path.abspath(sys.argv[1]); parts = os.path.join(sec, 'video-parts')
ch = json.load(open(os.path.join(sec, 'chapters.json')))['chapters'][0]
voice = os.path.join(sec, 'voice.mp3'); total = float(probe(voice))
segs = ch['segments']; N = len(segs)
TAIL = 0.8   # giây giữ khung hình sau câu cuối của chương (nét mực cuối vẽ xong, không bị cắt giữa chừng); chỉ có tiếng nền
bound = [round(s['start'] * FPS) for s in segs] + [round((total + TAIL) * FPS)]

if '--concat' in sys.argv:
    files = [os.path.join(parts, f'seg_{i:02d}.video.mp4') for i in range(1, N + 1)]
    lst = os.path.join(parts, 'concat.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
    sh('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(parts, 'all.video.mp4'))
    wavs = [os.path.join(parts, f'seg_{i:02d}.mix.wav') for i in range(1, N + 1)]
    open(lst, 'w').write(''.join(f"file '{f}'\n" for f in wavs))
    sh('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(parts, 'all.mix.wav'))
    print(sh('sh', f'{LEMO}/core/render/mux.sh', os.path.join(parts, 'all.video.mp4'), os.path.join(parts, 'all.mix.wav'), os.path.join(sec, 'video.mp4'), str(FPS), '0'))
    sys.exit()

k = int(sys.argv[2])
f0, f1 = bound[k - 1], bound[k]; T0, DUR = f0 / FPS, (f1 - f0) / FPS
d = os.path.join(parts, f'seg_{k:02d}'); os.makedirs(os.path.join(d, 'assets'), exist_ok=True)
shutil.copy(os.path.join(HERE, 'page.html'), os.path.join(d, 'index.html'))
shutil.copy(os.path.join(HERE, 'assets', 'PatrickHand.ttf'), os.path.join(d, 'assets'))
ep = os.path.basename(os.path.dirname(os.path.dirname(sec)))   # PS-01
evdir = os.path.abspath(os.path.join(sec, '..', '..', '..', '..', 'evidences', ep))
lines = []; items = {}
for l in ch['lines']:
    s = l['audio']['start']   # giữ cả chương trong data: trạng thái bàn tính từ đầu chương
    for ev in l['evidence']:
        if ev not in items:
            src = glob.glob(os.path.join(evdir, ev.split('@')[0] + '-*'))[0]; dst = f'assets/{os.path.basename(src)}'   # 'e46@2' = lần rơi thứ hai của e46
            shutil.copy(src, os.path.join(d, dst)); w, h = map(int, probe(src, 'stream=width,height').split(','))
            items[ev] = {'file': dst, 'w': w, 'h': h}
    marks = []
    for m in l['marks']:
        marks.append({**{x: m[x] for x in ('evidence', 'type', 'ink', 'start')}, 'box': m.get('box'), 'dur': PEN.get(m['type'], 0.8) * len(m.get('box') or [1])})
        if not m.get('box'): print('cảnh báo: nét', l['id'], m['evidence'], 'chưa có box, sẽ không vẽ', file=sys.stderr)
    lines.append({'id': l['id'], 'start': s, 'dur': l['audio']['dur'], 'kind': l['kind'], 'label': l['label'], 'label_for': l.get('label_for'), 'camera': l['camera'],
                  'focus': l.get('focus'), 'frame': l.get('frame'), 'lands': l.get('lands') or [], 'clear': l.get('clear') or [], 'ink': l.get('ink', []), 'marks': marks, 'refs': l.get('refs')})
json.dump({'T0': T0, 'DUR': DUR, 'items': items, 'lines': lines}, open(os.path.join(d, 'data.json'), 'w'), ensure_ascii=False)

if '--stills' in sys.argv:
    ts = sys.argv[sys.argv.index('--stills') + 1].split(',')
    print(sh('node', 'core/render/still.mjs', d, *ts, '--size', '1080x1920', '--out', os.path.join(d, 'stills'), cwd=LEMO)); sys.exit()

os.makedirs(os.path.join(d, 'out'), exist_ok=True)
vid = os.path.join(parts, f'seg_{k:02d}.video.mp4')
if '--audio-only' not in sys.argv:  # --audio-only: chỉ trộn lại tiếng + mux, giữ hình đã render (đổi mức SFX)
  print(sh('node', 'core/render/video.mjs', d, '--fps', str(FPS), '--workers', '4', '--size', '1080x1920', '--out', vid, cwd=LEMO))
# tiếng: cắt voice.mp3 theo đoạn + sfx giấy/bút theo chapters.json
wav = os.path.join(parts, f'seg_{k:02d}.mix.wav')
ev = []
for l in ch['lines']:
    for s in l['sfx']:
        if T0 - 0.01 <= s['at'] < T0 + DUR:
            e = dict(s)
            if s['sound'] == 'pen' and 'dur' not in s:
                m = next((m for m in l['marks'] if abs(m['start'] - s['at']) < 1e-6), None)
                e['dur'] = PEN.get(m['type'], 0.8) * len(m.get('box') or [1]) if m else 0.7
            ev.append(e)
json.dump({'T0': T0, 'DUR': DUR, 'sfx': ev}, open(os.path.join(d, 'sfx.json'), 'w'))
print(sh(f'{LEMO}/.venv/bin/python', os.path.join(HERE, 'mix_part.py'), os.path.join(d, 'sfx.json'), voice, wav))
print(sh('sh', f'{LEMO}/core/render/mux.sh', vid, wav, os.path.join(parts, f'seg_{k:02d}.mp4'), str(FPS), '0'))

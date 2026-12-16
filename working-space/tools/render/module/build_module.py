#!/usr/bin/env python3
"""Dựng module intro / outtro của kênh (nét mực sổ tay như video chương, render bằng lemo-opuscar). Chạy lại được.
  build_module.py intro  [--name "Tên"] [--tagline "Dòng 1|Dòng 2"]  (không có '|' thì tự ngắt dòng; chỉ intro dùng) [--stills t1,t2,..]
  build_module.py outtro [--name "Tên"] [--stills t1,t2,..]
Ra: working-space/publish/module/<intro|outtro>/<intro|outtro>.mp4  (9:16, 1080×1920, 30 fps, −14 LUFS). Không giọng đọc, chỉ tiếng giấy/bút.
Tên kênh hiện chưa chốt: dạng "[Tên] Watch" (sau này [Tên] Book, [Tên] Business). Đổi tên: --name, hoặc sửa NAME bên dưới rồi chạy lại.
Cần ~/lemo-opuscar (node + .venv) và ffmpeg, như build_part.py."""
import sys, os, json, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); RENDER = os.path.dirname(HERE)
LEMO = os.path.expanduser('~/lemo-opuscar'); FPS = 30
NAME = 'Tên kênh'   # TODO(chủ kênh): tên kênh chưa chốt
sys.path.insert(0, HERE); from scenes import scene
def sh(*a, cwd=None):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"lỗi: {' '.join(map(str, a))}\n{r.stdout}{r.stderr}")
    return r.stdout.strip()
m = sys.argv[1]; assert m in ('intro', 'outtro')
name = sys.argv[sys.argv.index('--name') + 1] if '--name' in sys.argv else NAME
pub = os.path.abspath(os.path.join(RENDER, '..', '..', 'publish', 'module', m))
work = os.path.join(tempfile.gettempdir(), f'module_{m}'); shutil.rmtree(work, ignore_errors=True); os.makedirs(os.path.join(work, 'assets')); os.makedirs(pub, exist_ok=True)
shutil.copy(os.path.join(HERE, 'module.html'), os.path.join(work, 'index.html')); shutil.copy(os.path.join(RENDER, 'assets', 'PatrickHand.ttf'), os.path.join(work, 'assets'))
tagline = sys.argv[sys.argv.index('--tagline') + 1] if '--tagline' in sys.argv else None
sc = scene(m, name, tagline)
vf = os.path.join(pub, 'voice.mp3')
if os.path.exists(vf): sc['voice'] = {'file': vf, 'at': 0.3}   # giọng đọc (nếu có) vào lúc 0,3 s
json.dump(sc, open(os.path.join(work, 'data.json'), 'w'), ensure_ascii=False)
if '--stills' in sys.argv:
    print(sh('node', 'core/render/still.mjs', work, *sys.argv[sys.argv.index('--stills') + 1].split(','), '--size', '1080x1920', '--out', os.path.join(work, 'stills'), cwd=LEMO)); sys.exit()
vid = os.path.join(work, 'video.mp4'); wav = os.path.join(work, 'mix.wav'); out = os.path.join(pub, f'{m}.mp4')
print(sh('node', 'core/render/video.mjs', work, '--fps', str(FPS), '--workers', '4', '--size', '1080x1920', '--out', vid, cwd=LEMO))
print(sh(f'{LEMO}/.venv/bin/python', os.path.join(HERE, 'mix_module.py'), os.path.join(work, 'data.json'), wav))
if sc.get('soft', 1) < 1:   # intro không giọng: KHÔNG chuẩn hoá về -14 LUFS (mux.sh sẽ kéo tiếng khẽ lên lại); ghép với mức cố định, đỉnh ~ -24 dBFS
    gain = sc.get('mux_gain_db', 6)
    print(sh('ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-filter_complex', f'[1:a]volume={gain}dB,aresample=48000[a]', '-map', '0:v', '-map', '[a]',
             '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', out)); print(out)
else:
    print(sh('sh', f'{LEMO}/core/render/mux.sh', vid, wav, out, str(FPS), '0'))

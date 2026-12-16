#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# ///
"""Dựng hình vẽ tay ở hai rìa (nền giấy trơn, không kẻ ô) cho bản YouTube khổ ngang 1920×1080 của một chương. Chạy lại được.
  build_side.py <ID> <NN> <out.mp4>          hình của chương NN trong episodes/scenario/<ID>/side_scenes.py (vẽ dần rồi đứng yên)
  build_side.py <ID> <NN> --stills t1,t2,..  chỉ xuất ảnh kiểm tra
  build_side.py --plain --stills 0           nền giấy trơn (cho intro/outtro)
Cần ~/lemo-opuscar (node) và ffmpeg."""
import sys, os, json, shutil, subprocess, tempfile, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); RENDER = os.path.dirname(HERE)
EPISODES = os.path.abspath(os.path.join(RENDER, '..', '..', 'episodes', 'scenario'))
LEMO = os.path.expanduser('~/lemo-opuscar')
sys.path.insert(0, HERE); from side_lib import scene
def sh(*a, cwd=None):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"lỗi: {' '.join(map(str, a))}\n{r.stdout}{r.stderr}")
    return r.stdout.strip()
if sys.argv[1] == '--plain': name, builder = 'plain', (lambda: []); rest = sys.argv[2:]
else:
    ep, n, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    f = os.path.join(EPISODES, ep, 'side_scenes.py')
    if not os.path.exists(f): sys.exit(f'thiếu {f}: viết hình rìa cho tập {ep} (xem side_lib.py và episodes/scenario/PS-01/side_scenes.py)')
    spec = importlib.util.spec_from_file_location('side_scenes', f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    if n not in m.SCENES: sys.exit(f'{f} thiếu chương {n}')
    name, builder = f'{ep}_{n}', m.SCENES[n]
work = os.path.join(tempfile.gettempdir(), f'side_{name}'); shutil.rmtree(work, ignore_errors=True); os.makedirs(os.path.join(work, 'assets'))
shutil.copy(os.path.join(HERE, 'side.html'), os.path.join(work, 'index.html')); shutil.copy(os.path.join(RENDER, 'assets', 'PatrickHand.ttf'), os.path.join(work, 'assets'))
sc = scene(builder); json.dump(sc, open(os.path.join(work, 'data.json'), 'w'), ensure_ascii=False)
if rest[0] == '--stills':
    print(sh('node', 'core/render/still.mjs', work, *rest[1].split(','), '--size', '1920x1080', '--out', os.path.join(work, 'stills'), cwd=LEMO)); sys.exit()
sh('node', 'core/render/video.mjs', work, '--fps', '30', '--workers', '4', '--size', '1920x1080', '--out', os.path.abspath(rest[0]), cwd=LEMO)
print(sc['dur'])

#!/usr/bin/env python3
"""Dựng hình vẽ tay ở hai rìa (nền giấy trơn, không kẻ ô) cho bản YouTube khổ ngang 1920×1080 của một chương. Chạy lại được.
  build_side.py <NN> <out.mp4>           NN = 01..05 (số chương); ra clip vẽ-dần rồi đứng yên (dài ~ DUR giây)
  build_side.py <NN> --stills t1,t2,..   chỉ xuất ảnh kiểm tra
Hình vẽ nằm trong side_scenes.py. Cần ~/lemo-opuscar (node) và ffmpeg."""
import sys, os, json, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); RENDER = os.path.dirname(HERE)
LEMO = os.path.expanduser('~/lemo-opuscar')
sys.path.insert(0, HERE); from side_scenes import scene
def sh(*a, cwd=None):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True)
    if r.returncode: sys.exit(f"lỗi: {' '.join(map(str, a))}\n{r.stdout}{r.stderr}")
    return r.stdout.strip()
n = sys.argv[1]
work = os.path.join(tempfile.gettempdir(), f'side_{n}'); shutil.rmtree(work, ignore_errors=True); os.makedirs(os.path.join(work, 'assets'))
shutil.copy(os.path.join(HERE, 'side.html'), os.path.join(work, 'index.html')); shutil.copy(os.path.join(RENDER, 'assets', 'PatrickHand.ttf'), os.path.join(work, 'assets'))
sc = scene(n); json.dump(sc, open(os.path.join(work, 'data.json'), 'w'), ensure_ascii=False)
if sys.argv[2] == '--stills':
    print(sh('node', 'core/render/still.mjs', work, *sys.argv[3].split(','), '--size', '1920x1080', '--out', os.path.join(work, 'stills'), cwd=LEMO)); sys.exit()
print(sc['dur'])
sh('node', 'core/render/video.mjs', work, '--fps', '30', '--workers', '4', '--size', '1920x1080', '--out', os.path.abspath(sys.argv[2]), cwd=LEMO)

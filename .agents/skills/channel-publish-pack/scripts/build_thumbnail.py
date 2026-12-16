#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# ///
"""Dựng thumbnail từ publish/media/<ID>/thumbnails.json (giấy kẻ ô, mực đen/đỏ, ảnh evidence dán băng dính; render bằng lemo-opuscar).
  build_thumbnail.py PS-01          dựng hết
  build_thumbnail.py PS-01 long 3   chỉ bản long và chương 3
Ra: publish/media/<ID>/long/thumbnail.jpg, publish/media/<ID>/short/chuong_NN/thumbnail.jpg. Cần ~/lemo-opuscar (node) và ffmpeg.
Khoá của thumbnails.json: "long" hoặc số chương; mỗi khoá có size [W,H], grid, layers. Layer:
  {"k":"card","file":"e05-...jpg" (chỉ cần tiền tố 'e05'),"x","y","w","h","rot","border","fx","fy","zoom"}   ảnh evidence dán băng dính, x,y là tâm
  {"k":"text","text","x","y","s" cỡ chữ,"c":"ink|red","a":"left|center|right","r" độ nghiêng,"bold"}      y là đường chân chữ
  {"k":"wave|line","from":[x,y],"to":[x,y],"c","w"}   {"k":"circle","ctr":[x,y],"rx","ry","c","w","seed"}   {"k":"curve","pts":[a,m,b],"c","w"}"""
import argparse, glob, json, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import paths, die
LEMO = os.path.expanduser('~/lemo-opuscar')

def sh(*a, cwd=None):
    r = subprocess.run(a, cwd=cwd, capture_output=True, text=True)
    if r.returncode: die(f"lỗi: {' '.join(map(str, a))}\n{r.stdout}{r.stderr}")
    return r.stdout.strip()

def render(ep, key, spec, p, root):
    W, H = spec['size']; work = os.path.join(root, key); os.makedirs(os.path.join(work, 'assets'))
    shutil.copy(os.path.join(HERE, 'thumb.html'), os.path.join(work, 'index.html')); shutil.copy(p['font'], os.path.join(work, 'assets'))
    layers = []
    for l in spec['layers']:
        l = dict(l)
        if l['k'] == 'card':
            m = glob.glob(os.path.join(p['evidence'], l['file'].split('-')[0].split('.')[0] + '-*')) or glob.glob(os.path.join(p['evidence'], l['file']))
            if not m: die(f"ảnh {l['file']} không có trong {p['evidence']}")
            dst = 'assets/' + os.path.splitext(os.path.basename(m[0]))[0] + '.jpg'
            if not os.path.exists(os.path.join(work, dst)):
                sh('ffmpeg', '-y', '-loglevel', 'error', '-i', m[0], '-vf', "scale='min(1800,iw)':'min(1800,ih)':force_original_aspect_ratio=decrease", '-q:v', '2', os.path.join(work, dst))
            l['file'] = dst
        layers.append(l)
    json.dump(dict(W=W, H=H, grid=spec.get('grid', 52), layers=layers), open(os.path.join(work, 'data.json'), 'w'), ensure_ascii=False)
    sh('node', 'core/render/still.mjs', work, '0', '--size', f'{W}x{H}', '--out', os.path.join(work, 'stills'), cwd=LEMO)
    dest = os.path.join(p['out'], 'long') if key == 'long' else os.path.join(p['out'], 'short', f'chuong_{int(key):02d}')
    os.makedirs(dest, exist_ok=True); d = os.path.join(dest, 'thumbnail.jpg'); shutil.copy(os.path.join(work, 'stills', 't_0.jpg'), d); print(d)

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('episode'); ap.add_argument('keys', nargs='*')
a = ap.parse_args(); p = paths(a.episode); f = os.path.join(p['out'], 'thumbnails.json')
if not os.path.exists(f): die(f'thiếu {f}')
specs = json.load(open(f, encoding='utf-8')); keys = a.keys or list(specs)
for k in keys:
    if k not in specs: die(f'thumbnails.json không có khoá {k}')
root = tempfile.mkdtemp(prefix='thumb_')
for k in keys: render(a.episode, k, specs[k], p, root)

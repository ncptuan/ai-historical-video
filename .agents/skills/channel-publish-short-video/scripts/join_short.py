#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# ///
"""Ghép intro + video chương + outtro cho mọi short của một tập -> publish/media/{ID}/short/chuong_NN/video.mp4.
Cần taglines.json của tập (publish/media/{ID}/taglines.json: {"chuong_01": "Dòng 1|Dòng 2", ...}); thiếu thì dừng.
Intro dựng riêng cho từng chương (tagline khác nhau). Sau khi chạy, publish/module/intro/intro.mp4 được khôi phục như cũ."""
import argparse, json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'working-space'))
def die(m): sys.exit(f'LỖI: {m}')
def run(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: die(f"{' '.join(a)}\n{r.stdout}{r.stderr}")
    return r.stdout.strip()
def dur(f): return float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f))
def size(f): return run('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f).rstrip(',')   # ffprobe bản mới in thêm dấu phẩy cuối

ap = argparse.ArgumentParser(description=__doc__); ap.add_argument('episode'); a = ap.parse_args(); ID = a.episode
media = f'{ROOT}/publish/media/{ID}'; mod = f'{ROOT}/publish/module'; script = f'{ROOT}/episodes/scenario/{ID}/script'
build = f'{ROOT}/tools/render/module/build_module.py'
for f in (f'{mod}/channel_infomation.json', f'{media}/taglines.json'):
    if not os.path.exists(f): die(f'thiếu {f}')
name = json.load(open(f'{mod}/channel_infomation.json'))['name']   # build_module.py tự thêm " Watch"
tags = json.load(open(f'{media}/taglines.json'))
secs = sorted(s for s in os.listdir(script) if s.startswith('section_'))
if not secs: die(f'không có section_NN trong {script}')
jobs = []
for s in secs:
    n = s.split('_')[1]; c = f'chuong_{n}'; v = f'{script}/{s}/video.mp4'
    if not os.path.exists(v): die(f'thiếu {v}')
    if c not in tags: die(f'taglines.json thiếu {c}')
    jobs.append((c, v, tags[c]))
tmp = tempfile.mkdtemp(prefix='join_short_'); orig_intro = f'{tmp}/intro_orig.mp4'
shutil.copy(f'{mod}/intro/intro.mp4', orig_intro)
try:
    print('render outtro'); run(sys.executable, build, 'outtro', '--name', name); outtro = f'{tmp}/outtro.mp4'; shutil.copy(f'{mod}/outtro/outtro.mp4', outtro)
    for c, v, t in jobs:
        print(f'render intro {c}: {t}'); run(sys.executable, build, 'intro', '--name', name, '--tagline', t)
        intro = f'{tmp}/intro_{c}.mp4'; shutil.copy(f'{mod}/intro/intro.mp4', intro)
        norm = lambda i: f'[{i}:v]fps=30,setsar=1,format=yuv420p[v{i}];[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}];'
        fc = norm(0) + norm(1) + norm(2) + '[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]'
        out = f'{media}/short/{c}/video.mp4'; os.makedirs(os.path.dirname(out), exist_ok=True)
        run('ffmpeg', '-y', '-loglevel', 'error', '-i', intro, '-i', v, '-i', outtro, '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
            '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out)
        want = dur(intro) + dur(v) + dur(outtro); got = dur(out)
        ok = size(out) == '1080,1920' and abs(got - want) < 0.5
        print(f"{'OK ' if ok else 'LỆCH'} {c}: {got:.1f}s (dự kiến {want:.1f}s), {size(out)}")
        if not ok: die(f'{c} lệch độ dài hoặc khổ hình')
finally:
    shutil.copy(orig_intro, f'{mod}/intro/intro.mp4'); shutil.rmtree(tmp, ignore_errors=True)

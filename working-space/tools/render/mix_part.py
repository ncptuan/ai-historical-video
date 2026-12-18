# Trộn tiếng một đoạn: cắt voice.mp3 theo [T0, T0+DUR) + sfx giấy/bút (tổng hợp, theo demo). Chạy bằng .venv của lemo.
# dùng: mix_part.py sfx.json voice.mp3 out.wav
import json, sys, subprocess, tempfile, os, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
cfg = json.load(open(sys.argv[1])); voice = sys.argv[2]; out = sys.argv[3]
T0, DUR, SR = cfg['T0'], cfg['DUR'], 44100
rng = np.random.default_rng(7)
# Mức SFX giấy/bút so với mức gốc (1.0 = gốc). Chủ kênh chốt 2026-12-18: sột soạt chỉ ~70% mức 0.55 trước đó = 0.385 (trước đó 2026-12-15 chốt 0.55). Đừng tăng lại.
SFX_LEVEL = 0.385
buf = np.zeros((int(round(SR * DUR)), 2))
def add(x, at, gain=1.0, pan=0.0):
    i = int(round(at * SR)); n = min(len(x), len(buf) - i)
    if n <= 0 or i < 0: return
    buf[i:i+n, 0] += x[:n] * gain * (1 - max(pan, 0)); buf[i:i+n, 1] += x[:n] * gain * (1 + min(pan, 0))
bp = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), x)
lp = lambda x, f: sosfilt(butter(2, f, btype='low', fs=SR, output='sos'), x)
# giọng: cùng một hệ số cho cả chương (đỉnh toàn voice.mp3 -> 0.8) để các đoạn khớp mức khi ghép
tmp = tempfile.mkdtemp(); full = os.path.join(tmp, 'v.wav')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', voice, '-ac', '1', '-ar', str(SR), full], check=True)
v, _ = sf.read(full); g = 0.8 / (np.abs(v).max() + 1e-9)
seg = v[int(round(T0 * SR)): int(round(T0 * SR)) + len(buf)] * g
buf[:len(seg), 0] += seg; buf[:len(seg), 1] += seg
for e in cfg['sfx']:
    at = e['at'] - T0
    if e['sound'] == 'paper':
        n = int(0.5 * SR); t = np.arange(n) / SR
        body = np.sin(2 * np.pi * (95 - 40 * t) * t) * np.exp(-t * 18); slap = lp(rng.standard_normal(n), 2500) * np.exp(-t * 45)
        sw = bp(rng.standard_normal(n), 1200, 5000) * np.exp(-t * 14) * 0.25
        add(0.5 * body + 0.35 * slap + sw, at - 0.02, 0.55 * SFX_LEVEL)
    elif e['sound'] == 'pen':
        d = max(e.get('dur', 0.7), 0.2); n = int(d * SR); t = np.arange(n) / SR
        noise = bp(rng.standard_normal(n), 1800, 7000); mod = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * (7 + 5 * rng.random()) * t + rng.random() * 6))
        add(noise * mod * np.minimum(1, t / 0.06) * np.minimum(1, (d - t) / 0.08), at, 0.10 * SFX_LEVEL, pan=(rng.random() - 0.5) * 0.3)
sf.write(out, np.clip(buf, -1, 1), SR); print('mix ok', out)

# Trộn tiếng module (không giọng): giấy rơi đầu module + tiếng bút theo từng nét/chữ (cùng bộ tổng hợp và mức SFX_LEVEL với mix_part.py) + tiếng bấm/chuông nhẹ.
# dùng (bằng .venv của lemo): mix_module.py data.json out.wav
import json, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
D = json.load(open(sys.argv[1])); out = sys.argv[2]; SR = 44100; SFX_LEVEL = 0.385
K = D.get('soft', 1.0); rng = np.random.default_rng(7); buf = np.zeros((int(round(SR * D['dur'])), 2))
def add(x, at, gain=1.0, pan=0.0):
    i = int(round(at * SR)); n = min(len(x), len(buf) - i)
    if n <= 0 or i < 0: return
    buf[i:i+n, 0] += x[:n] * gain * (1 - max(pan, 0)); buf[i:i+n, 1] += x[:n] * gain * (1 + min(pan, 0))
bp = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), x)
lp = lambda x, f: sosfilt(butter(2, f, btype='low', fs=SR, output='sos'), x)
n = int(0.5 * SR); t = np.arange(n) / SR   # giấy đặt xuống bàn
add(0.5 * np.sin(2*np.pi*(95-40*t)*t) * np.exp(-t*18) + 0.35 * lp(rng.standard_normal(n), 2500) * np.exp(-t*45) + 0.25 * bp(rng.standard_normal(n), 1200, 5000) * np.exp(-t*14), 0.05, 0.30 * SFX_LEVEL * K)
for at in sorted({it['t0'] for it in D['items']}) if D.get('appear') else []:   # mỗi nhóm hiện lên: tiếng giấy khẽ
    n = int(0.25 * SR); t = np.arange(n) / SR
    add(bp(rng.standard_normal(n), 1200, 5000) * np.exp(-t*16) * np.minimum(1, t/0.02), at, 0.05 * K)
for it in ([] if D.get('appear') else D['items']):
    d = max(it['t1'] - it['t0'], 0.2); n = int(d * SR); t = np.arange(n) / SR
    noise = bp(rng.standard_normal(n), 1800, 7000); mod = 0.55 + 0.45 * np.abs(np.sin(2*np.pi*(7 + 5*rng.random())*t + rng.random()*6))
    add(noise * mod * np.minimum(1, t/0.06) * np.minimum(1, (d-t)/0.08), it['t0'], 0.05 * SFX_LEVEL, pan=(rng.random()-0.5)*0.3)
for at in D.get('click', []):   # tiếng bấm chuột: tách ngắn + thân trầm
    n = int(0.12 * SR); t = np.arange(n) / SR
    add(bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t*90) + 0.6 * np.sin(2*np.pi*180*t) * np.exp(-t*40), at, 0.25)
for at in D.get('ding', []):    # chuông nhỏ
    n = int(1.4 * SR); t = np.arange(n) / SR
    add((np.sin(2*np.pi*1568*t) + 0.5*np.sin(2*np.pi*2349*t)) * np.exp(-t*3.2) * np.minimum(1, t/0.004), at, 0.12)
if D.get('second_hand'):        # tích tắc đồng hồ nhẹ khi kim giây chạy
    t0 = D['second_hand']['t0']; k = 0
    while t0 + k * 0.5 < D['dur'] - 0.4:
        n = int(0.05 * SR); t = np.arange(n) / SR
        add(bp(rng.standard_normal(n), 2500, 8000) * np.exp(-t*140), t0 + k*0.5, 0.06 * K * (1 if k % 2 == 0 else 0.7)); k += 1
if D.get('voice'):   # giọng: cùng cách mix_part.py (đỉnh -> 0.8); mux.sh chuẩn hoá chung giọng + SFX nên tỉ lệ SFX/giọng giữ nguyên
    import subprocess, tempfile, os
    w = os.path.join(tempfile.mkdtemp(), 'v.wav'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', D['voice']['file'], '-ac', '1', '-ar', str(SR), w], check=True)
    v, _ = sf.read(w); v = v * 0.8 / (np.abs(v).max() + 1e-9); i = int(round(D['voice']['at'] * SR)); n = min(len(v), len(buf) - i)
    buf[i:i+n, 0] += v[:n]; buf[i:i+n, 1] += v[:n]
sf.write(out, np.clip(buf, -1, 1), SR); print('mix ok', out)

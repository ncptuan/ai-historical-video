# Mix: Vietnamese voice (macOS "Linh") + procedural paper/pen foley, from events.json
import json, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
D = sys.argv[1]
SR = 44100; DUR = 26.0
rng = np.random.default_rng(7)
buf = np.zeros((int(SR * DUR), 2))

def add(x, at, gain=1.0, pan=0.0):
    i = int(at * SR); n = min(len(x), len(buf) - i)
    if n <= 0: return
    l = gain * (1 - max(pan, 0)); r = gain * (1 + min(pan, 0))
    buf[i:i+n, 0] += x[:n] * l; buf[i:i+n, 1] += x[:n] * r

def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), x)
def lp(x, f):
    return sosfilt(butter(2, f, btype='low', fs=SR, output='sos'), x)

# voice
starts = {'l1': 0.8, 'l2': 6.4, 'l3': 11.2, 'l4': 16.1, 'l5': 20.0}
for k, t0 in starts.items():
    v, sr = sf.read(f'{D}/voice/{k}.wav')
    if v.ndim > 1: v = v.mean(1)
    if sr != SR: v = resample_poly(v, SR, sr)
    v = v / (np.abs(v).max() + 1e-9) * 0.8
    add(v, t0, 1.0)

ev = json.load(open(f'{D}/events.json'))['ev']
for e in ev:
    if e['type'] == 'thud':
        n = int(0.5 * SR); t = np.arange(n) / SR
        body = np.sin(2 * np.pi * (95 - 40 * t) * t) * np.exp(-t * 18)
        slap = lp(rng.standard_normal(n), 2500) * np.exp(-t * 45)
        sw = bp(rng.standard_normal(n), 1200, 5000) * np.exp(-t * 14) * 0.25   # paper flutter
        add(0.5 * body + 0.35 * slap + sw, e['t'] - 0.02, 0.55)
    elif e['type'] == 'pen':
        d = max(e['dur'], 0.2); n = int(d * SR); t = np.arange(n) / SR
        noise = bp(rng.standard_normal(n), 1800, 7000)
        mod = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * (7 + 5 * rng.random()) * t + rng.random() * 6))
        env = np.minimum(1, t / 0.06) * np.minimum(1, (d - t) / 0.08)
        add(noise * mod * env, e['t'], 0.10, pan=(rng.random() - 0.5) * 0.3)

buf = np.clip(buf, -1, 1)
sf.write(f'{D}/out/mix.wav', buf, SR)
print('mix ok', buf.shape)

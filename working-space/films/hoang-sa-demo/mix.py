"""Sound for «Hoàng Sa (demo)»: Vietnamese voice-over + synthesized score + foley. No sample libraries (all numpy synthesis).
Run from the library root:  $LIB/.venv/bin/python <project>/mix.py   → <project>/out/mix.wav
Picture events come from events.json (node core/render/events.mjs <project>)."""
import json, os, sys
import numpy as np, soundfile as sf, soxr
LIB = os.environ.get('LIB') or os.path.expanduser('~/lemo-opuscar')
sys.path.insert(0, LIB)
from core.audio.sfx import SR, bp, lp, hp, add, compress, limit, noise, brown, t_, env_exp, whoosh, pop, thump, step

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'events.json')))
DUR = float(D['dur']); EV = D['ev']; N = int(round(DUR * SR))
VOICE = json.load(open(os.path.join(HERE, 'voice_times.json')))      # [{id, t, d}]
BEAT = 60 / 84
rng = np.random.default_rng(7)
F = dict(D4=293.66, E4=329.63, Fs4=369.99, A4=440.0, B4=493.88, D5=587.33, E5=659.25, Fs5=739.99, A5=880.0, B5=987.77, D6=1174.66, E6=1318.5, Fs6=1479.98,
         D3=146.83, A3=220.0, G3=196.0, B2=123.47, D2=73.42)

def kalimba(f, d=1.2, v=1.0):
    tt = t_(d)
    x = np.sin(2*np.pi*f*tt) * np.exp(-tt/.55) + .30*np.sin(2*np.pi*f*3.95*tt) * np.exp(-tt/.07) + .10*np.sin(2*np.pi*f*2.0*tt) * np.exp(-tt/.25)
    x += lp(noise(d), 4000) * np.exp(-tt/.004) * .15
    a = np.minimum(1, tt/.002); return x * a * v

def pluck(f, d=.8, v=1.0):
    tt = t_(d)
    x = (np.sin(2*np.pi*f*tt) + .4*np.sin(2*np.pi*2*f*tt)*np.exp(-tt/.12) + .2*np.sin(2*np.pi*3*f*tt)*np.exp(-tt/.06)) * np.exp(-tt/.28)
    return lp(x, 1800) * np.minimum(1, tt/.003) * v

def glock(f, d=1.0, v=1.0):
    tt = t_(d)
    x = np.sin(2*np.pi*f*tt)*np.exp(-tt/.35) + .35*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt/.12) + .2*np.sin(2*np.pi*f*5.4*tt)*np.exp(-tt/.05)
    return x * np.minimum(1, tt/.002) * v

def marimba(f, d=.7, v=1.0):
    tt = t_(d)
    x = np.sin(2*np.pi*f*tt)*np.exp(-tt/.22) + .5*np.sin(2*np.pi*f*3.9*tt)*np.exp(-tt/.04)
    return x * np.minimum(1, tt/.002) * v

def pad(freqs, d=4.0, att=.5, v=1.0):
    tt = t_(d); x = np.zeros_like(tt)
    for i, f in enumerate(freqs):
        for det in (-.0025, .0025): x += np.sin(2*np.pi*f*(1+det)*tt + i) * .5
    env = np.minimum(1, tt/att) * np.exp(-np.maximum(0, tt-att)/ (d*.45))
    return lp(x, 2400) * env * v / len(freqs)

def splash(v=1.0):
    d = .45; tt = t_(d); n = bp(noise(d), 500, 3200)
    return n * (np.exp(-tt/.12) * (1 - np.exp(-tt/.01))) * v

def tick(p=1.0, v=1.0):
    d = .12; tt = t_(d)
    return (np.sin(2*np.pi*1900*p*tt)*np.exp(-tt/.012) + .5*hp(noise(d), 3000)*np.exp(-tt/.004)) * v

def tap(v=1.0):
    d = .14; tt = t_(d)
    return (lp(noise(d), 1400)*np.exp(-tt/.012) + np.sin(2*np.pi*170*tt)*np.exp(-tt/.035)*.8) * v

# ---------------- buses ----------------
music = np.zeros((N, 2)); sea = np.zeros((N, 2)); fol = np.zeros((N, 2)); vox = np.zeros((N, 2))

# sea bed: brown noise, slow swell; a bit of wind while sailing (6–13)
tt = np.arange(N) / SR
b = lp(brown(DUR), 1100)[:N]; b = hp(b, 90)
swell = .55 + .45*np.sin(2*np.pi*.11*tt + 1.0)
sea[:, 0] = b * swell * .5; sea[:, 1] = np.roll(b, 4800) * (.55 + .45*np.sin(2*np.pi*.11*tt + 2.0)) * .5
w = bp(noise(DUR), 700, 2600)[:N] * np.clip((tt-5.5)/1.5, 0, 1) * np.clip((13.5-tt)/1.5, 0, 1) * (.4 + .6*np.sin(2*np.pi*.17*tt)**2) * .05
sea[:, 0] += w; sea[:, 1] += w

def note(inst, f, at, g=1.0, pan=0.0, **k): add(music, inst(f, **k), at, g, pan)

# S1 0.8–6: sparse kalimba
for t, f in [(1.30, 'A4'), (2.72, 'D5'), (3.43, 'Fs4'), (4.85, 'E5'), (5.55, 'A4')]:
    note(kalimba, F[f], t, .5, rng.uniform(-.3, .3), d=1.6)
# S2 6–13: low pluck pulse on the beat, kalimba on offbeats
low = ['D3', 'D3', 'A3', 'G3']
for i, t in enumerate(np.arange(6.1, 13.0, BEAT)): note(pluck, F[low[i % 4]], t, .55, -.1)
hi = ['A4', 'B4', 'D5', 'B4', 'A4', 'Fs4', 'E4', 'A4']
for i, t in enumerate(np.arange(6.1 + BEAT/2, 13.0, BEAT*2)): note(kalimba, F[hi[i % 8]], t, .32, .25, d=1.0)
# S3 13–17.7: sparse high notes
for t, f in [(13.4, 'D5'), (14.6, 'Fs5'), (15.3, 'E5'), (16.2, 'A5'), (17.0, 'Fs5')]: note(kalimba, F[f], t, .36, rng.uniform(-.3, .3), d=1.6)
# 17.7–18.9: silence (sea only)

# S4: one rising kalimba note per clasp; glockenspiel run on the pulse; chord on the lift
CLASP = ['D5', 'E5', 'Fs5', 'A5', 'B5', 'D6', 'E6', 'Fs6']
for e in EV:
    if e['type'] == 'clasp': note(kalimba, F[CLASP[e['k']-1]], e['t'], .62, e.get('pan', 0)*.6, d=1.3)
for e in EV:
    if e['type'] == 'pulse':
        run = ['D5', 'E5', 'Fs5', 'A5', 'B5', 'D6', 'E6', 'Fs6', 'A5', 'D6']
        for i, f in enumerate(run): note(glock, F[f], e['t'] + i*e['d']/len(run), .26, -.4 + .8*i/len(run), d=1.2)
    if e['type'] == 'lift':
        add(music, pad([F['D4'], F['Fs4'], F['A4'], F['D5']], d=4.2, att=.35), e['t'], .5)
        note(glock, F['D6'], e['t'] + .02, .3, .2, d=1.6)
# S5 24.5–28: rising marimba arpeggio
arp = ['D4', 'Fs4', 'A4', 'D5', 'Fs5', 'A5', 'D6']
for i, t in enumerate(np.arange(24.9, 28.0, BEAT/2)): note(marimba, F[arp[min(i, len(arp)-1) if i < len(arp) else (i % 4)+3]], t, .3, .1 + .1*np.sin(i), d=.8)
# S6: held chord, then silence, then one soft note
add(music, pad([F['D4'], F['A4'], F['D5'], F['Fs5']], d=3.2, att=.9), 28.4, .38)
note(kalimba, F['D5'], 32.7, .42, 0, d=2.8); note(kalimba, F['A5'], 32.78, .2, .2, d=2.8)

# foley
for e in EV:
    t, p = e['t'], e.get('pan', 0)
    if e['type'] == 'pop': add(fol, pop(), t, .5, p)
    elif e['type'] == 'step': add(fol, step(), t, .35, p)
    elif e['type'] == 'thump': add(fol, thump(f=95), t, .4, p)
    elif e['type'] == 'splash': add(fol, splash(), t, .38, p)
    elif e['type'] == 'tick': add(fol, tick(e.get('pitch', 1.0)), t, .4, p)
    elif e['type'] == 'clasp': add(fol, tap(), t, .55, p)
    elif e['type'] == 'pulse': add(fol, whoosh(e['d'], 1.0), t, .22, 0)
    elif e['type'] == 'route': add(fol, whoosh(e['d'], 1.0), t, .16, 0)
    elif e['type'] == 'title': add(fol, whoosh(.5, 1.0), t, .12, 0)
    elif e['type'] == 'arrive': add(fol, tick(.7, 1.0), t, .3, -.5)

# voice
duck = np.ones(N)
for v in VOICE:
    x, sr = sf.read(os.path.join(HERE, 'out', 'voice', v['id'] + '.wav'))
    if x.ndim > 1: x = x.mean(1)
    x = soxr.resample(x, sr, SR); x = x / max(1e-6, np.abs(x).max()) * .8
    x = compress(hp(x, 70), thr=.18, ratio=3.0)
    add(vox, x, v['t'], 1.0, 0.0)
    a, b2 = int((v['t'] - .15) * SR), int((v['t'] + len(x)/SR + .35) * SR)
    duck[max(0, a):min(N, b2)] = .42
from scipy.ndimage import uniform_filter1d
duck = uniform_filter1d(duck, size=int(.2*SR))

mix = vox * 1.0 + (music * duck[:, None]) * .55 + sea * (.35 + .5*(1-.0*duck))[:, None] * np.clip(duck[:, None] + .3, 0, 1) * .6 + fol * .75
fade = np.clip((DUR - tt) / .6, 0, 1); mix *= fade[:, None]
mix = np.stack([limit(mix[:, 0], .9), limit(mix[:, 1], .9)], 1)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
sf.write(os.path.join(HERE, 'out', 'mix.wav'), mix, SR, subtype='PCM_16')
print('mix.wav', round(len(mix)/SR, 2), 's, peak', round(float(np.abs(mix).max()), 3))

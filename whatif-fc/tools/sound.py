"""Procedural sound bed from script.json['sound'] + ducked narration -> build/sound.wav (48k stereo).
Event types: hit, thump, whoosh, whistle, splash, footsteps, heartbeat (ep001), and for horror:
sting (jump scare), knock (n knocks), creak, static, riser, ring (desk phone), screech, buzzer, click (fg01), bell (fg02-b). Continuous beds: rain, crowd, drone, buzz (fluorescent hum).
Usage: python3 tools/sound.py episodes/epXXX-slug"""
import json, sys, pathlib
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from scipy.ndimage import uniform_filter1d
from _paths import ROOT

p = pathlib.Path(sys.argv[1]); ep = p if p.is_absolute() else ROOT / p
script = json.loads((ep / 'script.json').read_text())
snd = script.get('sound', {})
SR = 48000
DUR = float(script['duration'])
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(script.get('seed', 5))


def bp(x, lo, hi, order=4):
    return sosfilt(butter(order, [lo, hi], 'bandpass', fs=SR, output='sos'), x)


def lp(x, hi, order=4):
    return sosfilt(butter(order, hi, 'lowpass', fs=SR, output='sos'), x)


def env(points, default=0.0):
    if not points:
        return np.full(N, default)
    ts, vs = zip(*points)
    return np.interp(t, ts, vs)


L = np.zeros(N); R = np.zeros(N)


def add(sig, start=0.0, gain=1.0, pan=0.0):
    i = int(start * SR)
    n = min(len(sig), N - i)
    if n <= 0 or i < 0:
        return
    L[i:i + n] += sig[:n] * gain * (1 - max(0, pan))
    R[i:i + n] += sig[:n] * gain * (1 + min(0, pan))


def hit(dur=1.6, f0=58, click=0.6):
    tt = np.arange(int(dur * SR)) / SR
    freq = f0 * (1 + 1.5 * np.exp(-tt * 18))
    s = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-tt * 3.2)
    return (s + lp(rng.standard_normal(len(tt)), 2500) * np.exp(-tt * 40) * click) * 0.9


def whoosh(dur=0.8, lo=300, hi=3000, rev=False):
    n = int(dur * SR); x = rng.standard_normal(n); out = np.zeros(n)
    for k in range(16):
        a, b = k * n // 16, (k + 1) * n // 16
        f = lo + (hi - lo) * (k / 16)
        out[a:b] = bp(x, max(20, f * 0.7), min(f * 1.4, 20000), 2)[a:b]
    s = out * np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return s[::-1] if rev else s


def thump(dur=0.35, f=95):
    tt = np.arange(int(dur * SR)) / SR
    return (np.sin(2 * np.pi * f * tt * (1 + np.exp(-tt * 30))) * np.exp(-tt * 14)
            + lp(rng.standard_normal(len(tt)), 900) * np.exp(-tt * 35) * 0.8)


def whistle(dur=0.7):
    tt = np.arange(int(dur * SR)) / SR
    s = np.sin(2 * np.pi * 2900 * tt + 3 * np.sin(2 * np.pi * 32 * tt)) * (1 + 0.35 * np.sin(2 * np.pi * 32 * tt))
    return s * np.minimum(1, tt * 30) * np.minimum(1, (dur - tt) * 12) * 0.18


def splash(dur=0.5):
    n = int(dur * SR)
    return bp(rng.standard_normal(n), 300, 3000) * np.exp(-np.arange(n) / SR * 8) * 0.5


def sting(dur=1.8):
    """Jump-scare stab: dissonant brass-like cluster + noise burst + sub drop."""
    tt = np.arange(int(dur * SR)) / SR
    e = np.exp(-tt * 2.2) * np.minimum(1, tt * 200)
    s = sum(np.sign(np.sin(2 * np.pi * f * tt)) * 0.25 for f in (146.8, 155.6, 207.7, 311.1))
    s = lp(s, 3500) * e
    s += bp(rng.standard_normal(len(tt)), 800, 8000) * np.exp(-tt * 9) * 0.9
    s += np.sin(2 * np.pi * 42 * tt * (1 + 2 * np.exp(-tt * 6))) * np.exp(-tt * 2.5) * 0.9
    return s * 0.8


def knock(f=110):
    tt = np.arange(int(0.25 * SR)) / SR
    body = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 28) + 0.6 * np.sin(2 * np.pi * f * 2.7 * tt) * np.exp(-tt * 45)
    return body + lp(rng.standard_normal(len(tt)), 2500) * np.exp(-tt * 90) * 0.9


def creak(dur=1.2, f0=180, f1=260):
    tt = np.arange(int(dur * SR)) / SR
    f = np.linspace(f0, f1, len(tt)) * (1 + 0.04 * np.sin(2 * np.pi * 7 * tt))
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.6 + 0.4 * (rng.random(len(tt)) > 0.97))
    return bp(s, 300, 3000) * np.sin(np.pi * tt / dur) ** 0.5 * 0.35


def static(dur=0.5):
    n = int(dur * SR)
    return bp(rng.standard_normal(n), 1500, 12000) * (0.5 + 0.5 * (rng.random(n) > 0.5)) * 0.4


def riser(dur=2.0):
    tt = np.arange(int(dur * SR)) / SR
    f = 80 * (2 ** (tt / dur * 2.5))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + bp(rng.standard_normal(len(tt)), 400, 6000) * 0.5
    return s * (tt / dur) ** 2 * 0.6


# rain bed ('rain' is a gain, or an envelope [[t, gain], ...])
_rain = snd.get('rain', 1.0)
_re = env(_rain, 0.0) if isinstance(_rain, list) else _rain
for ch in (L, R):
    ch += bp(rng.standard_normal(N), 600, 9000) * 0.05 * _re
    ch += bp(rng.standard_normal(N), 150, 600) * 0.025 * _re
# crowd
crowd = bp(rng.standard_normal(N), 250, 1800) + 0.5 * bp(rng.standard_normal(N), 120, 400)
crowd /= np.abs(crowd).max()
ce = env(snd.get('crowd'), 0.1)
mod = 1 + 0.25 * np.sin(2 * np.pi * 3.1 * t) * (ce > 0.3)
add(crowd * ce * mod * 0.5, 0, 1.0, -0.1)
add(np.roll(crowd, 7000) * ce * 0.5, 0, 1.0, 0.1)
# events
for e in snd.get('events', []):
    ty, st, g, pan = e['type'], float(e['t']), float(e.get('gain', 0.5)), float(e.get('pan', 0))
    if ty == 'hit':
        add(hit(e.get('dur', 1.6), e.get('f', 55), e.get('click', 0.5)), st, g, pan)
    elif ty == 'thump':
        add(thump(e.get('dur', 0.35), e.get('f', 95)), st, g, pan)
    elif ty == 'whoosh':
        add(whoosh(e.get('dur', 0.8), e.get('lo', 300), e.get('hi', 3000), e.get('rev', False)), st, g, pan)
    elif ty == 'whistle':
        add(whistle(e.get('dur', 0.7)), st, g, pan)
    elif ty == 'splash':
        add(splash(e.get('dur', 0.5)), st, g, pan)
    elif ty == 'footsteps':
        for k in range(int(e.get('n', 10))):
            add(thump(0.12, 160) * 0.5, st + k * e.get('step', 0.14), g, 0.2 * (-1) ** k)
    elif ty == 'sting':
        add(sting(e.get('dur', 1.8)), st, g, pan)
    elif ty == 'knock':
        for k in range(int(e.get('n', 3))):
            add(knock(e.get('f', 110)), st + k * e.get('gap', 0.42), g, pan)
    elif ty == 'creak':
        add(creak(e.get('dur', 1.2), e.get('f0', 180), e.get('f1', 260)), st, g, pan)
    elif ty == 'static':
        add(static(e.get('dur', 0.5)), st, g, pan)
    elif ty == 'riser':
        add(riser(e.get('dur', 2.0)), st, g, pan)
    elif ty == 'ring':   # old desk phone: two-tone bell bursts (2 s on, 'gap' off)
        k = 0
        while k < int(e.get('n', 2)):
            tt = np.arange(int(e.get('on', 1.4) * SR)) / SR
            bell = (np.sin(2 * np.pi * 440 * tt) + np.sin(2 * np.pi * 480 * tt)) * (np.sin(2 * np.pi * 20 * tt) > 0)
            add(bp(bell, 300, 4000) * np.minimum(1, tt * 60) * 0.5, st + k * (e.get('on', 1.4) + e.get('gap', 0.6)), g, pan)
            k += 1
    elif ty == 'jingle':   # a key ring: short metallic clinks
        jr = np.random.default_rng(int(st * 100))
        for k in range(int(e.get('n', 7))):
            tt = np.arange(int(0.18 * SR)) / SR
            fq = jr.uniform(2600, 5200)
            clink = (np.sin(2 * np.pi * fq * tt) + 0.5 * np.sin(2 * np.pi * fq * 2.7 * tt)) * np.exp(-tt * 38)
            add(clink * 0.5, st + jr.uniform(0, float(e.get('dur', 0.6))), g, jr.uniform(-0.3, 0.3))
    elif ty == 'screech':   # tyres skidding on asphalt (fg01)
        tt = np.arange(int(e.get('dur', 0.6) * SR)) / SR
        fq = e.get('f', 1700) * (1 + 0.06 * np.sin(2 * np.pi * 23 * tt))
        tone = np.sin(2 * np.pi * np.cumsum(fq) / SR) * 0.5 + bp(rng.standard_normal(len(tt)), 900, 4000) * 0.8
        add(tone * np.minimum(1, tt * 30) * np.exp(-tt * 1.5) * 0.45, st, g, pan)
    elif ty == 'buzzer':    # intercom buzz / talk-button click (fg01)
        tt = np.arange(int(e.get('dur', 0.35) * SR)) / SR
        sq = np.sign(np.sin(2 * np.pi * e.get('f', 220) * tt))
        add(bp(sq, 150, 3000) * np.minimum(1, tt * 200) * 0.3, st, g, pan)
    elif ty == 'bell':   # shop door bell (fg02-b): a few decaying brass strikes
        for k in range(int(e.get('n', 4))):
            tt = np.arange(int(0.9 * SR)) / SR
            fq = 1850 * (1 + 0.01 * k)
            tone = np.sin(2 * np.pi * fq * tt) + 0.45 * np.sin(2 * np.pi * fq * 2.76 * tt) + 0.25 * np.sin(2 * np.pi * fq * 5.4 * tt)
            add(tone * np.exp(-tt * 5) * 0.35 * (0.8 ** k), st + k * 0.16, g, pan)
    elif ty == 'piano':   # soft arpeggiated piano: chords = [[midi, ...], ...], one chord per 'per' s until 'until'
        tb, i, per = st, 0, float(e.get('per', 2.4))
        chords = e['chords']
        while tb < float(e['until']) - 0.05:
            for k, m in enumerate(chords[i % len(chords)]):
                fq = 440 * 2 ** ((m - 69) / 12)
                tt = np.arange(int(min(3.5, float(e['until']) - tb + 0.6) * SR)) / SR
                tone = np.sin(2 * np.pi * fq * tt) + 0.35 * np.sin(2 * np.pi * 2 * fq * tt) + 0.12 * np.sin(2 * np.pi * 3 * fq * tt)
                tone *= np.exp(-tt * 1.6) * np.minimum(1, tt * 300) * (0.75 if k else 1.0)
                add(lp(tone, 2800) * 0.22, tb + k * float(e.get('arp', 0.3)), g, 0.25 * (-1) ** k)
            tb += per; i += 1
    elif ty == 'click':
        tt = np.arange(int(0.05 * SR)) / SR
        add(bp(rng.standard_normal(len(tt)), 1500, 8000) * np.exp(-tt * 120) * 0.8, st, g, pan)
    elif ty == 'heartbeat':
        tb, per = st, float(e.get('period', 0.9))
        while tb < float(e['until']):
            add(thump(0.25, 55), tb, g); add(thump(0.22, 50), tb + 0.18, g * 0.73)
            tb += per; per = max(0.55, per * 0.94)
    else:
        print('unknown sound event', ty)
# fluorescent hum (horror): 'buzz' envelope, crackles when the lights flicker
be = env(snd.get('buzz'), 0.0)
if be.any():
    hum = np.sin(2 * np.pi * 120 * t) + 0.5 * np.sin(2 * np.pi * 240 * t) + 0.25 * np.sign(np.sin(2 * np.pi * 360 * t))
    crack = (rng.random(N) > 0.9993).astype(float)
    crack = np.convolve(crack, np.exp(-np.arange(400) / 60), 'same')
    add(lp(hum, 2000) * be * 0.06 + bp(rng.standard_normal(N), 2000, 9000) * crack * be * 0.4, 0, 1.0)
# drone
de = env(snd.get('drone'), 0.0)
f = env(snd.get('drone_hz'), 55.0)
ph = 2 * np.pi * np.cumsum(f) / SR
drone = lp(np.sin(ph) + 0.5 * np.sin(ph * 1.5) + 0.35 * np.sin(ph * 2.01) + 0.2 * np.sin(ph * 3), 900)
add(drone * de, 0, 0.6)
# narration + ducking
vo_path = ep / 'build' / 'vo.wav'
if vo_path.exists():
    vo, _ = sf.read(vo_path)
    vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]
    pres = np.clip(uniform_filter1d((np.abs(vo) > 0.02).astype(float), int(0.25 * SR)) * 4, 0, 1)
    duck = 1 - 0.55 * uniform_filter1d(pres, int(0.15 * SR))
    L *= duck; R *= duck
    L += vo * 0.62; R += vo * 0.62
mix = np.stack([L, R], 1)
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
mix *= 0.89 / np.abs(mix).max()
fd = int(0.01 * SR)
mix[:fd] *= np.linspace(0, 1, fd)[:, None]; mix[-fd:] *= np.linspace(1, 0, fd)[:, None]
sf.write(ep / 'build' / 'sound.wav', (mix * 32767).astype(np.int16), SR, subtype='PCM_16')
print('sound.wav ok')

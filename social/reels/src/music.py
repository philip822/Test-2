import numpy as np
from scipy.signal import lfilter
SR = 44100

def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x)

MOODS = {
    'drive': dict(bpm=118, chords=[([60, 64, 67, 72], 48), ([59, 62, 67, 71], 43), ([57, 60, 64, 69], 45), ([57, 60, 65, 69], 41)], clap=True, hats=2, kick=.85, pad=.15, bass=.38),
    'bright': dict(bpm=124, chords=[([62, 66, 69, 74], 50), ([61, 64, 69, 73], 45), ([59, 62, 66, 71], 47), ([59, 62, 67, 71], 43)], clap=True, hats=2, kick=.8, pad=.13, bass=.34),
    'warm': dict(bpm=96, chords=[([57, 60, 65, 69], 41), ([55, 60, 64, 67], 48), ([57, 62, 65, 69], 50), ([58, 62, 65, 70], 46)], clap=False, hats=1, kick=.55, pad=.17, bass=.3),
    'deep': dict(bpm=90, chords=[([57, 60, 64, 69], 45), ([53, 57, 60, 65], 41), ([55, 59, 62, 67], 43), ([52, 55, 59, 64], 40)], clap=False, hats=1, kick=.6, pad=.19, bass=.32),
    'party': dict(bpm=122, chords=[([60, 64, 67, 72], 48), ([57, 60, 64, 69], 45), ([53, 57, 60, 65], 41), ([55, 59, 62, 67], 43)], clap=True, hats=2, kick=.9, pad=.13, bass=.38),
}

def hz(m):
    return 440 * 2 ** ((m - 69) / 12)

def make(dur, mood='drive', seed=3, end_at=None):
    M = MOODS[mood]
    rng = np.random.default_rng(seed)
    N = int(SR * dur)
    out = np.zeros((N, 2))

    def add(sig, start, gain=1.0, pan=0.0):
        i = int(start * SR)
        if i >= N:
            return
        j = min(N, i + len(sig))
        s = sig[:j - i] * gain
        out[i:j, 0] += s * (1 - pan) * .7
        out[i:j, 1] += s * (1 + pan) * .7

    def env(n, a, d):
        tt = np.arange(n) / SR
        e = np.exp(-tt / d)
        A = int(a * SR)
        if A:
            e[:A] *= np.linspace(0, 1, A)
        return e

    def kick():
        n = int(.42 * SR); tt = np.arange(n) / SR
        f = 48 + 95 * np.exp(-tt * 30)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 8)

    def clap():
        n = int(.22 * SR); x = rng.standard_normal(n); x = x - lp(x, 1200)
        return x * env(n, .001, .055) * .3

    def hat():
        n = int(.05 * SR); x = rng.standard_normal(n); x = x - lp(x, 7000)
        return x * env(n, .0005, .014) * .16

    def pad(f, d):
        n = int(d * SR); tt = np.arange(n) / SR
        x = sum(2 * ((f * k * tt) % 1) - 1 for k in (.995, 1.0, 1.005)) / 3
        x = lp(lp(x, 1500), 2500)
        e = np.minimum(1, tt / .3) * np.minimum(1, (d - tt) / .35)
        return x * e

    def bass(f, d):
        n = int(d * SR); tt = np.arange(n) / SR
        return (np.sin(2 * np.pi * f * tt) + .25 * np.sin(4 * np.pi * f * tt)) * env(n, .004, .15)

    def bell(f, d):
        n = int(d * SR); tt = np.arange(n) / SR
        return (np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * f * 2.01 * tt)) * env(n, .002, .45)

    beat = 60 / M['bpm']; bar = beat * 4
    stop = end_at if end_at else dur - 2.0
    # intro swell first bar: pad only
    t = 0.0; k = 0
    while t < stop:
        notes, root = M['chords'][k % 4]
        for m in notes:
            add(pad(hz(m), bar + .05), t, M['pad'])
        for e8 in range(8):
            te = t + e8 * beat / 2
            if te >= stop: break
            if k > 0 or e8 >= 4:
                add(bass(hz(root - 12 if e8 % 2 == 0 else root), beat / 2 * .95), te, M['bass'])
        for b in range(4):
            tb = t + b * beat
            if tb >= stop or k == 0: continue
            add(kick(), tb, M['kick'])
            if M['clap'] and b % 2 == 1: add(clap(), tb, 1.0)
            add(hat(), tb + beat / 2, 1.0, .3)
            if M['hats'] == 2:
                add(hat(), tb + beat / 4, .45, -.3); add(hat(), tb + beat * 3 / 4, .45, -.3)
        t += bar; k += 1
    # outro: bells + sustained chord
    notes, root = M['chords'][0]
    add(kick(), stop, M['kick'] * 1.1)
    for m in notes + [root]:
        add(pad(hz(m), dur - stop), stop, M['pad'] * .9)
    for j, m in enumerate([notes[0] + 12, notes[1] + 12, notes[2] + 12, notes[3] + 12]):
        add(bell(hz(m), 1.3), stop + j * beat / 2, .12, (-1) ** j * .3)
    fade = np.ones(N); fs = int((dur - 1.0) * SR); fade[fs:] = np.linspace(1, 0, N - fs)
    out *= fade[:, None]
    out = np.tanh(out * 1.2)
    out /= max(1e-9, np.abs(out).max()) / .9
    return out

def whoosh(times, dur, seed=5):
    rng = np.random.default_rng(seed)
    N = int(SR * dur); out = np.zeros(N)
    for tw in times:
        n = int(.4 * SR); x = rng.standard_normal(n); x = lp(x, 2000) - lp(x, 300)
        e = np.sin(np.pi * np.arange(n) / n) ** 2
        i = int(max(0, tw - .15) * SR); j = min(N, i + n)
        out[i:j] += (x * e * .35)[:j - i]
    return out

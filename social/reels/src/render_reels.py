import json, os, re, subprocess, sys, wave
import numpy as np
from playwright.sync_api import sync_playwright
from specs import ALL
import music

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 30; VOFF = 0.35; TAIL = 2.6
os.makedirs(f'{ROOT}/out', exist_ok=True); os.makedirs(f'{ROOT}/tmp', exist_ok=True)

def silences(path):
    r = subprocess.run(['ffmpeg', '-i', path, '-af', 'silencedetect=n=-35dB:d=0.15', '-f', 'null', '-'], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', r)]
    en = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', r)]
    return list(zip(st, en))

def dur_of(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout)


def track_bed(track, total, sid, vpath):
    """Cut a section of a real music track, fade, and duck it under the voice."""
    SR = music.SR
    D = dur_of(track)
    # pick a different, deterministic section per reel (skip first 4 s intro, keep away from the end)
    h = sum(ord(c) for c in sid)
    span = max(1.0, D - total - 8)
    off = 4 + (h * 7.3) % span
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{off:.2f}', '-t', f'{total:.2f}', '-i', track, '-f', 's16le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout
    m = np.frombuffer(raw, dtype='<i2').reshape(-1, 2).astype(np.float64) / 32768.0
    N = int(total * SR)
    if len(m) < N: m = np.vstack([m, np.zeros((N - len(m), 2))])
    m = m[:N]
    # normalise music to about -20 dBFS RMS
    rms = np.sqrt(np.mean(m ** 2)) + 1e-9
    m *= 10 ** (-27 / 20) / rms
    env = np.ones(N)
    if vpath:
        rawv = subprocess.run(['ffmpeg', '-v', 'error', '-i', vpath, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        v = np.abs(np.frombuffer(rawv, dtype='<i2').astype(np.float64) / 32768.0)
        win = int(0.05 * SR); k = np.ones(win) / win
        ve = np.convolve(v, k, mode='same')
        act = (ve > 0.02).astype(np.float64)
        # hold + smooth (attack ~80 ms, release ~350 ms)
        hold = int(0.25 * SR); act = np.convolve(act, np.ones(hold), mode='same') > 0
        a = np.zeros(N); i0 = int(VOFF * SR); j0 = min(N, i0 + len(act)); a[i0:j0] = act[:j0 - i0]
        duck = 1 - a * (1 - 10 ** (-9 / 20))   # -9 dB more under speech
        sm = int(0.3 * SR); duck = np.convolve(duck, np.ones(sm) / sm, mode='same')
        env *= duck
    fi = int(0.6 * SR); fo = int(1.8 * SR)
    env[:fi] *= np.linspace(0, 1, fi); env[-fo:] *= np.linspace(1, 0, fo)
    return m * env[:, None]

def timings(spec, vpath):
    lines = [s['vo'] for s in spec['scenes']]
    n = len(lines)
    if vpath:
        D = dur_of(vpath); sil = silences(vpath)
        speech_end = D
        if sil and sil[-1][1] >= D - 0.05: speech_end = sil[-1][0]
        inner = [(a, b) for a, b in sil if a > 0.05 and b < speech_end - 0.05]
        def wlen(x):
            return len(x) + 7 * len(re.findall(r'[.!?…]', x)) + 5 * len(re.findall(r'[:–—]', x)) + 3 * len(re.findall(r',', x))
        L = [wlen(x) for x in lines]; tot = sum(L); c = 0; bounds = []
        for i in range(n - 1):
            c += L[i]; exp = c / tot * speech_end
            prev = bounds[-1] if bounds else 0
            cands = [(a, b) for a, b in inner if (a + b) / 2 > prev + 0.4]
            near = [(a, b) for a, b in cands if abs((a + b) / 2 - exp) < 0.9]
            if near: a, b = max(near, key=lambda x: (x[1] - x[0]) - 0.25 * abs((x[0] + x[1]) / 2 - exp)); bounds.append((a + b) / 2)
            elif cands: a, b = min(cands, key=lambda x: abs((x[0] + x[1]) / 2 - exp)); bounds.append((a + b) / 2)
            else: bounds.append(exp)
        starts = [0.0] + [b + VOFF - 0.12 for b in bounds]
        total = speech_end + VOFF + TAIL
    else:
        ds = [max(2.4, len(x) / 13.0 + 0.9) for x in lines]; ds[-1] = 3.2
        starts = [0.0]
        for d in ds[:-1]: starts.append(starts[-1] + d)
        total = starts[-1] + ds[-1] + 0.6; D = None
    MIN = {'phone': 2.4, 'court': 4.3, 'stat': 1.6, 'steps': 2.6, 'vs': 3.5}
    for i in range(len(starts) - 1):
        need = MIN.get(spec['scenes'][i]['type'], 0)
        have = starts[i + 1] - starts[i]
        if need > have:
            d = need - have
            for j in range(i + 1, len(starts)): starts[j] += d
            total += d
    ends = starts[1:] + [total]
    # make sure end card has at least 3s
    if ends[-1] - starts[-1] < 3.0:
        total = starts[-1] + 3.0; ends[-1] = total
    return starts, ends, total

def render(sid, voice=True):
    spec = json.loads(json.dumps(ALL[sid]))
    vpath = f'{ROOT}/voice/{sid}.mp3'
    if not (voice and os.path.exists(vpath)): vpath = None
    starts, ends, total = timings(spec, vpath)
    for s, a, b in zip(spec['scenes'], starts, ends): s['ta'], s['tb'] = a, b
    spec['assets'] = {'icon': 'icon.png', 'cover': 'cover.jpg'}
    html = open(f'{ROOT}/reel.html').read().replace('__SPEC__', json.dumps(spec, ensure_ascii=False))
    run = f'{ROOT}/tmp/{sid}.html'; open(run, 'w').write(html)
    # rel paths: copy page into ROOT so img/ icon.png resolve
    run2 = f'{ROOT}/_run_{sid}.html'; open(run2, 'w').write(html)
    vid = f'{ROOT}/tmp/{sid}.v.mp4'
    nf = int(round(total * FPS))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.goto('file://' + run2); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', vid + '.tmp.mp4'], stdin=subprocess.PIPE)
        for f in range(nf):
            pg.evaluate(f'render({f / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=90))
        ff.stdin.close(); ff.wait(); b.close()
        if errs: print('JS errors', sid, errs[:3])
    os.replace(vid + '.tmp.mp4', vid); os.remove(run2)
    # audio
    SR = music.SR; N = int(total * SR)
    track = f"{ROOT}/music/{'tennis' if spec['brand'] == 'tennis' else 'book'}.mp3"
    if os.path.exists(track):
        m = track_bed(track, total, sid, vpath)
    else:
        m = music.make(total, spec.get('mood', 'drive'), seed=spec.get('seed', 3), end_at=starts[-1] + 0.2)
    wh = music.whoosh(starts[1:], total)
    mixd = m * (1.0 if os.path.exists(track) else (0.30 if vpath else 0.62)) + wh[:, None] * 0.35
    if vpath:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', vpath, '-f', 's16le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout
        v = np.frombuffer(raw, dtype='<i2').reshape(-1, 2) / 32768.0
        act = np.abs(v).mean(axis=1) > 0.01
        vr = np.sqrt(np.mean(v[act] ** 2)) + 1e-9 if act.any() else 0.1
        v = v * (10 ** (-17 / 20) / vr)
        i = int(VOFF * SR); j = min(N, i + len(v)); mixd[i:j] += v[:j - i] * 1.0
    pk = np.abs(mixd).max()
    if pk > 0.95: mixd = np.tanh(mixd / pk * 1.2) / np.tanh(1.2) * 0.93
    wp = f'{ROOT}/tmp/{sid}.wav'
    w = wave.open(wp, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mixd * 32767).astype('<i2').tobytes()); w.close()
    out = f'{ROOT}/out/{sid}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wp, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out + '.tmp.mp4'], check=True)
    os.replace(out + '.tmp.mp4', out)
    print(sid, f'{total:.1f}s', 'voice' if vpath else 'no-voice', [round(x, 2) for x in starts], flush=True)

def stills(sid, times):
    spec = json.loads(json.dumps(ALL[sid])); vpath = f'{ROOT}/voice/{sid}.mp3'
    if not os.path.exists(vpath): vpath = None
    starts, ends, total = timings(spec, vpath)
    for s, a, b in zip(spec['scenes'], starts, ends): s['ta'], s['tb'] = a, b
    spec['assets'] = {'icon': 'icon.png', 'cover': 'cover.jpg'}
    run2 = f'{ROOT}/_run_{sid}.html'; open(run2, 'w').write(open(f'{ROOT}/reel.html').read().replace('__SPEC__', json.dumps(spec, ensure_ascii=False)))
    res = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + run2); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        for t in times if times else [ (a + min(b, a + 2.2)) / 2 + 0.6 for a, b in zip(starts, ends)]:
            pg.evaluate(f'render({t})'); fn = f'{ROOT}/tmp/st_{sid}_{t:.2f}.jpg'; pg.screenshot(path=fn, type='jpeg', quality=80); res.append(fn)
        b.close()
    os.remove(run2)
    if errs: print('JS errors', errs[:3])
    return res, starts, total

if __name__ == '__main__':
    mode = sys.argv[1]
    ids = sys.argv[2:] or list(ALL)
    if mode == 'render':
        for i in ids: render(i)
    elif mode == 'stills':
        from PIL import Image
        for i in ids:
            fs, st, tot = stills(i, None)
            W, H = 270, 480
            sh = Image.new('RGB', (W * len(fs), H))
            for k, f in enumerate(fs):
                im = Image.open(f); im.thumbnail((W, H)); sh.paste(im, (k * W, 0))
            sh.save(f'{ROOT}/tmp/sheet_{i}.jpg', quality=82); print(i, round(tot, 1), [round(x, 2) for x in st])

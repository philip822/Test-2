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
    m = music.make(total, spec.get('mood', 'drive'), seed=spec.get('seed', 3), end_at=starts[-1] + 0.2)
    wh = music.whoosh(starts[1:], total)
    mixd = m * (0.30 if vpath else 0.62) + wh[:, None] * 0.6
    if vpath:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', vpath, '-f', 's16le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout
        v = np.frombuffer(raw, dtype='<i2').reshape(-1, 2) / 32768.0
        i = int(VOFF * SR); j = min(N, i + len(v)); mixd[i:j] += v[:j - i] * 1.0
    mixd = np.tanh(mixd * 1.05); mixd /= max(1e-9, np.abs(mixd).max()) / 0.93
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

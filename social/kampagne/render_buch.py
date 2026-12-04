import base64, json, re, sys, pathlib, subprocess
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
INK, CORAL, BG1, BG2 = "#0b2533", "#ff5a3c", "#e8f6f7", "#d6eff2"

def b64(p):
    p = pathlib.Path(p)
    m = "image/png" if p.suffix == ".png" else "image/jpeg"
    return f"data:{m};base64," + base64.b64encode(p.read_bytes()).decode()

def mark(t):
    t = re.sub(r"\*(.+?)\*", r'<span class="c">\1</span>', t, flags=re.S)
    return t.replace("\n", "<br>")

def wave(y, h):
    # SVG wave, top at y, full height h
    return f'''<svg class="wave" viewBox="0 0 1080 {h}" style="top:{y}px;height:{h}px" preserveAspectRatio="none">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#19b3b0"/><stop offset=".45" stop-color="#11888f"/><stop offset="1" stop-color="#0a4f69"/></linearGradient></defs>
<path d="M0 30 C 120 0, 240 0, 360 22 S 600 50, 720 24 S 960 -4, 1080 26 L1080 {h} L0 {h} Z" fill="url(#g)"/></svg>'''

CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:W;height:H;overflow:hidden;font-family:'Inter',sans-serif;color:{INK};background:linear-gradient(180deg,{BG1},{BG2});position:relative}}
.c{{color:{CORAL}}}
.wave{{position:absolute;left:0;width:100%}}
.cnt{{position:absolute;top:56px;right:72px;font-size:26px;font-weight:600;color:rgba(11,37,51,.45)}}
.wrap{{position:absolute;left:84px;right:84px;top:TOPpx}}
.pill{{display:inline-block;background:{INK};color:#fff;font-weight:700;font-size:28px;letter-spacing:.06em;text-transform:uppercase;padding:12px 26px;border-radius:999px;margin-bottom:34px}}
h1{{font-family:'Inter Display','Inter';font-weight:800;font-size:112px;line-height:1.0;letter-spacing:-.025em}}
h2{{font-family:'Inter Display','Inter';font-weight:800;font-size:76px;line-height:1.05;letter-spacing:-.015em;margin-bottom:26px}}
.num{{font-family:'Inter Display';font-weight:800;font-size:200px;line-height:.9;color:{CORAL};letter-spacing:-.04em;margin-bottom:14px}}
.sub{{font-size:42px;line-height:1.35;font-weight:600;margin-top:34px}}
.body{{font-size:46px;line-height:1.4;color:rgba(11,37,51,.88)}}
.fine{{font-size:28px;color:rgba(11,37,51,.6);margin-top:26px}}
.cen{{display:flex;flex-direction:column;justify-content:center;align-items:flex-start}}.cen>*{{max-width:100%}}.cen table{{align-self:stretch}}
.steps{{list-style:none}}.steps li{{display:flex;gap:26px;align-items:center;font-size:46px;font-weight:600;margin-bottom:30px}}
.steps b{{flex:0 0 76px;height:76px;border-radius:50%;background:{CORAL};color:#fff;display:flex;align-items:center;justify-content:center;font-size:38px}}
table{{width:100%;border-collapse:separate;border-spacing:0 18px;font-size:36px;line-height:1.3}}
th{{text-align:left;font-size:28px;letter-spacing:.06em;text-transform:uppercase;padding:0 18px}}
td{{background:rgba(255,255,255,.75);padding:22px 22px;vertical-align:top;font-weight:500}}
td:first-child{{border-radius:20px 0 0 20px;color:rgba(11,37,51,.55);text-decoration:line-through;text-decoration-color:rgba(255,90,60,.7);width:44%}}
td:last-child{{border-radius:0 20px 20px 0;font-weight:700}}
.foot{{position:absolute;left:84px;bottom:64px;font-size:30px;font-weight:700;color:#fff}}
.book{{position:absolute;right:84px;bottom:110px;width:300px;border-radius:12px;box-shadow:0 24px 60px rgba(0,0,0,.35);transform:rotate(3deg)}}
"""

def slide_html(s, idx, total, W=1080, H=1350):
    t = s["t"]
    top = s.get("top", 150 if H == 1350 else 330)
    cnt = f'<div class="cnt">{idx}/{total}</div>' if total > 1 else ""
    inner = f'<div class="pill">{s["kick"]}</div><br>' if s.get("kick") else ""
    if t == "cover":
        inner += f'<h1 style="font-size:{s.get("fs",112)}px">{mark(s["h"])}</h1>'
        if s.get("sub"): inner += f'<div class="sub">{mark(s["sub"])}</div>'
    elif t == "tip":
        if s.get("num"): inner += f'<div class="num">{s["num"]}</div>'
        inner += f'<h2>{mark(s["h"])}</h2>'
        if s.get("b"): inner += f'<div class="body">{mark(s["b"])}</div>'
        if s.get("fine"): inner += f'<div class="fine">{mark(s["fine"])}</div>'
    elif t == "steps":
        inner += f'<h2>{mark(s["h"])}</h2><ul class="steps">' + "".join(f"<li><b>{i+1}</b><span>{mark(x)}</span></li>" for i, x in enumerate(s["items"])) + "</ul>"
    elif t == "vs":
        inner += f'<h2>{mark(s["h"])}</h2><table><tr><th>Vorsatz · Duschen</th><th class="c">Ziel · Schwimmen</th></tr>' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in s["rows"]) + "</table>"
    wy = s.get("wave", 1120 if H == 1350 else 1600)
    cen = "" if "top" in s else " cen"
    wst = "" if "top" in s else f"top:110px;height:{wy-150}px"
    book = f'<img class="book" src="{b64(ROOT/"cover.jpg")}">' if s.get("book") else ""
    foot = f'<div class="foot">{s.get("foot","@schwimmen.nicht.beim.duschen")}</div>'
    css = CSS.replace("W;", f"{W}px;").replace("H;", f"{H}px;").replace("TOPpx", f"{top}px")
    return f"<html><head><meta charset=utf-8><style>{css}</style></head><body>{cnt}{wave(wy, H-wy+10)}<div class='wrap{cen}' style='{wst}'>{inner}</div>{book}{foot}</body></html>"

def render(posts, only=None):
    out = ROOT / "out"; out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for post in posts:
            if only and post["id"] not in only: continue
            vert = post["type"] == "reel"
            W, H = (1080, 1920) if vert else (1080, 1350)
            pg = b.new_page(viewport={"width": W, "height": H})
            n = len(post["slides"])
            for i, s in enumerate(post["slides"], 1):
                pg.set_content(slide_html(s, i, n if not vert else 1, W, H)); pg.wait_for_timeout(200)
                pg.screenshot(path=str(out / f'{post["id"]}-{i}.{"png" if vert else "jpg"}'), **({} if vert else {"type": "jpeg", "quality": 88}))
            pg.close()
            if vert:
                make_reel(post, n)
        b.close()

def make_reel(post, n):
    d = post.get("dur", 3.2); T = 0.5
    inp, fil = [], []
    for i in range(n):
        inp += ["-loop", "1", "-t", str(d + (1.5 if i == n-1 else 0)), "-i", str(ROOT/"out"/f'{post["id"]}-{i+1}.png')]
        fr = int((d + (1.5 if i == n-1 else 0)) * 30)
        fil.append(f"[{i}:v]scale=1080:1920,zoompan=z='min(zoom+0.0007,1.07)':d={fr}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,format=yuv420p,setsar=1[v{i}]")
    prev = "v0"; off = 0
    for i in range(1, n):
        off += d - T; fil.append(f"[{prev}][v{i}]xfade=transition=fade:duration={T}:offset={off:.2f}[x{i}]"); prev = f"x{i}"
    total = d * n + 1.5
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + inp + ["-f", "lavfi", "-t", str(total), "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", ";".join(fil), "-map", f"[{prev}]", "-map", f"{n}:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(ROOT/"out"/f'{post["id"]}.mp4')]
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    posts = json.loads((ROOT / "kampagne.json").read_text())
    render(posts, sys.argv[1:] or None)

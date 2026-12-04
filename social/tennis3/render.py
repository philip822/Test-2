import base64, json, re, sys, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
LIME = "#D8EC3D"

def b64(p):
    p = ROOT / p
    mime = "image/png" if p.suffix == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()

def mark(t):
    # *text* -> lime highlight ; \n -> <br>
    t = re.sub(r"\*(.+?)\*", r'<span class="l">\1</span>', t)
    return t.replace("\n", "<br>")

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:'Inter',sans-serif;color:#fff;
 background:radial-gradient(120% 80% at 10% 0%,#2a5a3c 0%,#123322 38%,#06150d 70%,#040d08 100%);position:relative}}
.l{{color:{LIME}}}
.cnt{{position:absolute;top:56px;right:72px;font-size:26px;color:rgba(255,255,255,.55);font-weight:500}}
.wrap{{position:absolute;left:80px;right:80px;top:110px}}
.wrap.c{{bottom:190px;display:flex;flex-direction:column;justify-content:center}}
.kick{{font-size:30px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:{LIME};margin-bottom:26px}}
h1{{font-family:'Inter Display','Inter';font-size:112px;line-height:1.02;font-weight:800;letter-spacing:-.02em}}
h1.m{{font-size:96px}}
h2{{font-family:'Inter Display','Inter';font-size:78px;line-height:1.05;font-weight:800;letter-spacing:-.015em;margin-bottom:28px}}
.num{{font-family:'Inter Display','Inter';font-size:250px;line-height:.9;font-weight:800;color:{LIME};letter-spacing:-.04em;margin-bottom:18px}}
.sub{{font-size:42px;line-height:1.38;color:rgba(255,255,255,.82);margin-top:34px;font-weight:400}}
.body{{font-size:46px;line-height:1.42;color:rgba(255,255,255,.86)}}
.steps{{list-style:none;margin-top:10px}}
.steps li{{display:flex;gap:28px;align-items:center;font-size:44px;line-height:1.35;margin:0 0 34px;color:rgba(255,255,255,.9)}}
.steps b{{flex:0 0 72px;height:72px;border-radius:50%;background:{LIME};color:#0b2015;display:flex;align-items:center;justify-content:center;font-size:36px}}
.code{{display:inline-block;align-self:flex-start;margin-top:40px;padding:22px 44px;border:4px dashed {LIME};border-radius:28px;font-family:'Inter Display';font-size:96px;font-weight:800;letter-spacing:.06em;color:{LIME}}}
.fine{{font-size:28px;color:rgba(255,255,255,.6);margin-top:30px;line-height:1.4}}
.phone{{position:absolute;left:50%;transform:translateX(-50%);width:470px;border-radius:66px;background:#0a0a0a;padding:14px;box-shadow:0 30px 80px rgba(0,0,0,.55),0 0 0 2px rgba(255,255,255,.08)}}
.phone img{{display:block;width:100%;border-radius:54px}}
.foot{{position:absolute;left:80px;bottom:70px;display:flex;align-items:center;gap:22px;font-size:32px;font-weight:600}}
.foot img{{width:70px;height:70px;border-radius:16px}}
.badge{{display:inline-flex;align-items:center;gap:18px;margin-top:40px;background:#fff;color:#000;border-radius:22px;padding:22px 36px;font-size:36px;font-weight:700}}
.badge small{{display:block;font-size:22px;font-weight:500}}
"""

ICON = None

def slide_html(s, idx, total):
    global ICON
    if ICON is None:
        ICON = b64("scr/icon.png")
    t = s["t"]
    cnt = f'<div class="cnt">{idx}/{total}</div>' if total > 1 else ""
    inner = ""
    if s.get("kick"):
        inner += f'<div class="kick">{s["kick"]}</div>'
    if t == "cover":
        inner += f'<h1 class="{s.get("cls","")}">{mark(s["h"])}</h1>'
        if s.get("sub"):
            inner += f'<div class="sub">{mark(s["sub"])}</div>'
    elif t == "tip":
        if s.get("num"):
            inner += f'<div class="num">{s["num"]}</div>'
        inner += f'<h2>{mark(s["h"])}</h2><div class="body">{mark(s["b"])}</div>'
    elif t == "steps":
        inner += f'<h2>{mark(s["h"])}</h2><ul class="steps">' + "".join(
            f"<li><b>{i+1}</b><span>{mark(x)}</span></li>" for i, x in enumerate(s["items"])) + "</ul>"
        if s.get("fine"):
            inner += f'<div class="fine">{mark(s["fine"])}</div>'
    elif t == "code":
        inner += f'<h1 class="m">{mark(s["h"])}</h1><div class="code">{s["code"]}</div>'
        if s.get("sub"):
            inner += f'<div class="sub">{mark(s["sub"])}</div>'
    elif t == "cta":
        inner += f'<h2>{mark(s["h"])}</h2>'
        if s.get("sub"):
            inner += f'<div class="body">{mark(s["sub"])}</div>'
    phone = ""
    if s.get("phone"):
        top = s.get("ptop", 700)
        phone = f'<div class="phone" style="top:{top}px"><img src="{b64("scr/"+s["phone"])}"></div>'
    foot = "" if s.get("phone") else f'<div class="foot"><img src="{ICON}">Tennis Season Coach</div>'
    if t == "cta" and not s.get("phone"):
        foot = f'<div class="foot"><img src="{ICON}">Tennis Season Coach · Jetzt im App Store</div>'
    wc = "" if s.get("phone") else " c"
    return f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{cnt}<div class='wrap{wc}'>{inner}</div>{phone}{foot}</body></html>"

def render(posts, only=None):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for post in posts:
            if "slides" not in post or (only and post["id"] not in only):
                continue
            n = len(post["slides"])
            for i, s in enumerate(post["slides"], 1):
                pg.set_content(slide_html(s, i, n))
                pg.wait_for_timeout(250)
                out = ROOT / "out" / f'{post["id"]}-{i}.jpg'
                pg.screenshot(path=str(out), type="jpeg", quality=88)
        b.close()

if __name__ == "__main__":
    posts = json.loads((ROOT / "posts.json").read_text())
    render(posts, sys.argv[1:] or None)

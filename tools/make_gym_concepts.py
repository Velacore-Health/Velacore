"""Renders the Dec 3 2026 gym concept sets: TV 1920 by 1080 with the QR code, app listing 1080 by 600.

Run from the repo root:  python -I tools/make_gym_concepts.py [prefix]
Output: _private/crunch/concepts-dec3/, never committed. Pictures are the site's own goal tiles, one product on its
colour, made in public/images/products/tile-*.webp, and the Women's HRT group photo.

Every price is read from the data, never typed here. Rules from vc-reviewer Dec 3 2026, kept in the builders below:
- Programs starting at $65 only beside a hair picture, never beside a GLP-1 vial.
- Every price carries its own terms: Hair every 4 weeks, no prepay; Sexual Health per pack; no shared "every 4 weeks"
  line under a list that holds Women's HRT, which is billed every 12 weeks.
- Sexual Health is 21 and over, so any picture that names it says so in the fine print.
- No prescription in a headline, no month, no outcome words.
"""
import base64
import json
import subprocess
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import qr  # noqa: E402
import draft_programs  # noqa: E402

OUT = ROOT / "_private" / "crunch" / "concepts-dec3"
WORK = ROOT / "_private" / "crunch" / "_work"
URL = "https://www.velacorehealth.com/gym"
PRICES = json.loads((ROOT / ".claude" / "skills" / "vc-site-audit" / "audit-config.json").read_text(encoding="utf-8"))["planned_prices"]
HAIR = next(pl["price"] for d in draft_programs.NEW_DRAFTS if d["slug"] == "hair-men" for pl in d["plans"] if pl["id"] == "monthly")
SEX = next(pl["price"] for d in draft_programs.DRAFTS if d["slug"] == "sexual-health" for pl in d["plans"] if pl["id"] == "tablets")
PEP = f"${PRICES['glutathione']}"
GLP = f"${PRICES['microdosing']}"
MARK = ROOT / "public" / "logo-mark.svg"
TILES = ROOT / "public" / "images" / "products"
HRT = ROOT / "assets-in" / "products" / "studio" / "_group-womens-hrt.jpg"

FINE_STD = "Prescription required. 18+. An independent licensed clinician decides. Compounded medications are not FDA approved. Product images are illustrations."
FINE_SEX = "Prescription required. 18+; GLP-1 programs 18 to 74 to start; Sexual Health 21+. An independent licensed clinician decides. Compounded medications are not FDA approved. Product images are illustrations."

# Tile colours sampled from the tile pictures: the hover colours in public/styles.css.
COL = {"glp": "#89307C", "pep": "#1A74A4", "hair": "#AB4D1C", "sex": "#8F3059", "hrt": "#2E7D63", "nad": "#5A54BE"}


def uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode()


def png(name):
    """A goal tile as a PNG data uri. name like tile-hair-on."""
    out = WORK / f"{name}.png"
    if not out.exists():
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(TILES / f"{name}.webp"), str(out)], check=True)
    return uri(out, "image/png")


def tile(kind, label, extra=""):
    """A 3 by 4 tile with the category word under the product, inside the picture."""
    src = {"glp": png("tile-weight-on"), "pep": png("tile-hormone-on"), "hair": png("tile-hair-on"), "sex": png("tile-sexual-on"),
           "nad": png("tile-vitality-on")}.get(kind)
    if kind == "hrt":
        pic = f'<div class="pic hrt" style="background-image:url({uri(HRT, "image/jpeg")})"></div>'
    else:
        pic = f'<div class="pic" style="background-image:url({src})"></div>'
    return f'<div class="tile {kind}" style="--c:{COL[kind]}">{pic}<span class="cap">{label}</span>{extra}</div>'


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#888}
.ad{position:relative;overflow:hidden;font-family:'Hanken Grotesk',sans-serif;color:#15302A;background:#EAF6EF}
.tv{width:1920px;height:1080px}.app{width:1080px;height:600px}
h1{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;line-height:1.02;letter-spacing:-.03em}
.logo{display:flex;align-items:center;gap:14px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:40px;letter-spacing:-.02em}
.logo img{width:52px;height:52px}.logo b{color:#0A6B55;font-weight:600}
.tile{position:relative;overflow:hidden;border-radius:18px;background:var(--c)}
.tile .pic{position:absolute;inset:0;background-size:cover;background-position:center}
.tile .pic.hrt{background-size:auto 112%;background-position:90% 60%}
.tile .cap{position:absolute;left:0;right:0;bottom:0;padding:14px 10px 16px;text-align:center;font-weight:700;color:#fff;
  font-family:'Plus Jakarta Sans',sans-serif;background:linear-gradient(transparent,rgba(0,0,0,.45) 55%)}
.fine{position:absolute;left:96px;right:96px;bottom:22px;font-size:24px;line-height:1.2;color:#3F554D}
.scan{display:flex;align-items:center;gap:26px}.code{background:#fff;border-radius:6px;line-height:0}
.code svg{width:100%;height:100%}.scan p{font-size:34px;font-weight:600;line-height:1.1}.scan small{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:44px;color:#0A6B55;letter-spacing:-.02em;margin-top:6px}
.note{font-size:36px;font-weight:600;color:#3F554D;line-height:1.2}
.big{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;color:#0A6B55;letter-spacing:-.04em;line-height:.9}
"""

LOGO = '<div class="logo"><img src="{MARK}" alt=""><span>Velacore <b>Health</b></span></div>'


def code(px):
    return f'<div class="code" style="width:{px}px;height:{px}px">{qr.svg(URL, module=1)}</div>'


def scan(px, text="Scan or visit"):
    return f'<div class="scan">{code(px)}<p>{text}<small>velacorehealth.com/gym</small></p></div>'


# ---------------------------------------------------------------- TV
def tv_grid():
    """T1. Headline and the QR code on the left, the six cells on the right: five categories and one price card."""
    tiles = (tile("glp", "GLP-1") + tile("pep", "Peptides") + tile("hair", "Hair") + tile("sex", "Sexual Health") + tile("hrt", "Women&#8217;s HRT")
             + f'<div class="tile pricecard"><span>Hair</span><b>from {HAIR}</b><em>every 4 weeks,<br>no prepay.</em></div>')
    html = f"""<div class="ad tv"><style>
.t1 .l{{position:absolute;left:96px;top:70px;width:900px;bottom:0}}
.t1 h1{{font-size:104px;margin-top:70px}}
.t1 .note{{margin-top:34px;font-size:40px}}.t1 .scan{{position:absolute;left:0;bottom:130px}}.t1 .scan small{{font-size:38px}}
.t1 .grid{{position:absolute;right:70px;top:70px;width:900px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}
.t1 .tile{{aspect-ratio:3/4}}.t1 .tile .cap{{font-size:30px}}
.t1 .pricecard{{background:#0A6B55;color:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 22px;border-radius:18px}}
.t1 .pricecard span{{font-size:34px;font-weight:600}}.t1 .pricecard b{{white-space:nowrap;font-family:'Plus Jakarta Sans';font-size:50px;letter-spacing:-.03em;line-height:1.05}}
.t1 .pricecard em{{font-style:normal;font-size:30px;font-weight:600;margin-top:12px;line-height:1.15}}
.t1 .fine{{display:none}}.t1 .fine2{{position:absolute;left:96px;right:96px;bottom:22px;font-size:24px;line-height:1.2;color:#3F554D}}
</style><div class="t1">
<div class="l">{LOGO}<h1>Hair programs<br>starting at {HAIR}</h1><p class="note">Every 4 weeks, no prepay.<br>Cancel any time.</p>{scan(290)}</div>
<div class="grid">{tiles}</div><p class="fine2">{FINE_SEX}</p></div></div>"""
    return html


def tv_hair():
    """T2. Hair, the one program that is $65. Full colour screen, hair bottle bleeding off the right edge."""
    return f"""<div class="ad tv" style="background:{COL['hair']}"><style>
.t2 .pic{{position:absolute;right:0;top:0;width:1040px;height:1080px;background:url({png('tile-hair-on')}) center/cover;
  -webkit-mask-image:linear-gradient(90deg,transparent,#000 22%)}}
.t2 .l{{position:absolute;left:96px;top:70px;width:1000px;color:#fff}}.t2 .logo{{color:#fff}}.t2 .logo b{{color:#fff}}
.t2 h1{{font-size:124px;margin-top:64px}}.t2 .note{{color:#fff;margin-top:30px;font-size:44px}}
.t2 .scan{{position:absolute;left:0;top:600px}}.t2 .scan p{{color:#fff}}.t2 .scan small{{color:#fff}}
.t2 .fine{{color:#fff;right:760px}}
</style><div class="t2"><div class="pic"></div>
<div class="l">{LOGO.replace('<img', '<img style="filter:brightness(0) invert(1)"')}<h1>Hair programs<br>starting at {HAIR}</h1><p class="note">Every 4 weeks. No prepay.<br>Cancel any time.</p>{scan(290)}</div>
<p class="fine">{FINE_STD}</p></div></div>"""


def tv_ladder():
    """T3. Four priced tiles, each price with its own terms. Women's HRT is named below, never priced here."""
    def priced(kind, label, price, terms):
        return tile(kind, label, f'<div class="price"><b>{price}</b><i>{terms}</i></div>')
    tiles = (priced("hair", "Hair", f"from {HAIR}", "every 4 weeks") + priced("pep", "Peptides", f"${PRICES['sermorelin']}", "Sermorelin<br>every 4 weeks")
             + priced("glp", "GLP-1", f"${PRICES['tirzepatide']}", "Tirzepatide<br>every 4 weeks") + priced("sex", "Sexual Health", f"from {SEX}", "per pack"))
    return f"""<div class="ad tv"><style>
.t3 .l{{position:absolute;left:96px;top:70px;width:740px}}
.t3 h1{{font-size:104px;margin-top:60px}}.t3 .note{{margin-top:26px}}.t3 .scan{{position:absolute;left:0;top:575px;flex-direction:column;align-items:flex-start;gap:14px}}.t3 .scan p{{font-size:30px}}.t3 .scan small{{font-size:40px}}
.t3 .row{{position:absolute;right:70px;top:110px;display:flex;gap:16px}}
.t3 .tile{{width:240px;height:640px;border-radius:20px}}
.t3 .tile .pic{{top:0;bottom:auto;height:420px;background-size:cover;background-position:center 38%}}
.t3 .tile .cap{{bottom:auto;top:370px;background:none;font-size:34px;padding:0;color:#fff}}
.t3 .tile .price{{position:absolute;left:0;right:0;top:470px;text-align:center;color:#fff}}
.t3 .price b{{display:block;font-family:'Plus Jakarta Sans';font-size:44px;letter-spacing:-.03em;line-height:1.05}}
.t3 .price i{{display:block;font-style:normal;font-size:30px;font-weight:600;margin-top:6px}}
</style><div class="t3"><div class="l">{LOGO}<h1>See the price<br>before you start.</h1><p class="note">Cancel any time.<br>Also Women&#8217;s HRT.</p>{scan(230)}</div>
<div class="row">{tiles}</div></div><p class="fine">{FINE_SEX}</p></div>"""


def tv_big65():
    """T4. One number, big. Hair programs start here, the hair bottle on its colour."""
    return f"""<div class="ad tv"><style>
.t4 .l{{position:absolute;left:96px;top:70px;width:1100px}}
.t4 .sm{{font-family:'Plus Jakarta Sans';font-weight:700;font-size:78px;letter-spacing:-.03em;margin-top:46px;line-height:1}}
.t4 .big{{font-size:360px;margin-top:20px;margin-left:-10px;line-height:1}}
.t4 .note{{margin-top:6px;font-size:46px}}
.t4 .scan{{position:absolute;left:0;top:830px}}.t4 .scan p{{font-size:30px}}.t4 .scan small{{font-size:36px}}
.t4 .card{{position:absolute;right:70px;top:60px;width:640px;height:770px;border-radius:26px;overflow:hidden;background:{COL['hair']} url({png('tile-hair-on')}) center/cover}}
.t4 .also{{position:absolute;right:70px;top:858px;width:640px;font-size:28px;font-weight:600;line-height:1.15;text-align:left}}
</style><div class="t4"><div class="l">{LOGO}<p class="sm">Hair programs start at</p><div class="big">{HAIR}</div><p class="note">Every 4 weeks, no prepay. Cancel any time.</p></div>
<div class="card"></div><p class="also">Also Sexual Health, Women&#8217;s HRT, GLP-1 and peptides.</p></div>
<div style="position:absolute;left:96px;top:830px">{scan(150)}</div><p class="fine">{FINE_SEX}</p></div>"""


def tv_words():
    """T5. The categories are the headline, each word in its own tile colour."""
    words = "".join(f'<span style="color:{COL[k]}">{w}</span>' for k, w in
                    (("hair", "Hair."), ("sex", "Sexual Health."), ("hrt", "Women&#8217;s HRT."), ("glp", "GLP-1."), ("pep", "Peptides.")))
    return f"""<div class="ad tv"><style>
.t5 .l{{position:absolute;left:96px;top:70px;width:1100px}}
.t5 h1{{font-size:124px;line-height:1.06;margin-top:44px}}.t5 h1 span{{display:block}}
.t5 .r{{position:absolute;right:96px;top:130px;width:520px}}
.t5 .r .big{{font-size:150px}}.t5 .r p{{font-size:38px;font-weight:600;margin-top:12px;line-height:1.18}}.t5 .code{{margin-top:40px}}
.t5 .r .u{{font-family:'Plus Jakarta Sans';font-weight:700;font-size:40px;color:#0A6B55;margin-top:18px;letter-spacing:-.02em}}
</style><div class="t5"><div class="l">{LOGO}<h1>{words}</h1></div>
<div class="r"><p>Hair programs start at</p><div class="big">{HAIR}</div><p>Every 4 weeks, no prepay. Cancel any time.</p>{code(300)}<div class="u">velacorehealth.com/gym</div></div></div>
<p class="fine">{FINE_SEX}</p></div>"""


def tv_band():
    """T6. A band of tiles edge to edge across the top, the offer and the code underneath."""
    t = (tile("glp", "GLP-1") + tile("pep", "Peptides") + tile("hair", "Hair") + tile("sex", "Sexual Health") + tile("hrt", "Women&#8217;s HRT"))
    return f"""<div class="ad tv"><style>
.t6 .band{{position:absolute;left:0;top:0;width:1920px;height:520px;display:grid;grid-template-columns:repeat(5,1fr)}}
.t6 .tile{{border-radius:0;height:520px}}.t6 .tile.hrt .pic{{background-size:auto 100%;background-position:100% 50%}}.t6 .tile .pic{{background-position:center 40%}}.t6 .tile .cap{{font-size:36px;padding-bottom:20px}}
.t6 .l{{position:absolute;left:96px;top:570px;width:1300px}}
.t6 h1{{font-size:90px;white-space:nowrap}}.t6 .note{{margin-top:20px;font-size:40px}}
.t6 .r{{position:absolute;right:96px;top:560px}}.t6 .scan{{flex-direction:column;align-items:flex-start;gap:12px}}.t6 .scan p{{font-size:28px}}.t6 .scan small{{font-size:34px}}
</style><div class="t6"><div class="band">{t}</div>
<div class="l"><h1>Hair programs starting at {HAIR}</h1><p class="note">Every 4 weeks, no prepay. Cancel any time.</p></div>
<div class="r">{scan(300)}</div></div><p class="fine">{FINE_SEX}</p></div>"""


# ---------------------------------------------------------------- App listing, 1080 by 600
# The app keeps rows 87 to 514, covers x 52 to 358 at rows 139 to 226 with the days-left chip, the red badge at rows 376
# to 463 up to about x 640, and the bookmark at x 909 to 1027, rows 139 to 240. Words go right of x 470, rows 100 to 470.
def app_hair():
    """A1. The reviewer's own fix for H: hair picture, headline, hair line, the others, cancel."""
    return f"""<div class="ad app" style="background:#EAF6EF"><style>
.a1 .pic{{position:absolute;left:0;top:0;width:440px;height:600px;background:url({png('tile-hair-on')}) center 30%/cover}}
.a1 .r{{position:absolute;left:480px;top:96px;width:540px}}.a1 .logo{{font-size:26px;gap:10px}}.a1 .logo img{{width:34px;height:34px}}
.a1 h1{{font-size:52px;margin-top:14px;letter-spacing:-.035em}}
.a1 .h{{font-size:30px;font-weight:700;margin-top:18px;line-height:1.15}}.a1 .h b{{color:#0A6B55}}
.a1 .also{{font-size:24px;font-weight:600;margin-top:12px;line-height:1.2;color:#3F554D}}.a1 .c{{font-size:26px;font-weight:700;margin-top:12px;color:#0A6B55}}
</style><div class="a1"><div class="pic"></div><div class="r">{LOGO}<h1>Programs<br>starting at {HAIR}</h1>
<p class="h">Hair from <b>{HAIR}</b> every 4 weeks,<br>no prepay.</p><p class="also">Also Sexual Health, Women&#8217;s HRT, GLP-1 and peptides.</p><p class="c">Cancel any time.</p></div></div></div>"""


def app_list():
    """A2. Four prices, each with its own terms."""
    return f"""<div class="ad app" style="background:#EAF6EF"><style>
.a2 .pic{{position:absolute;left:0;top:0;width:430px;height:600px;background:url({png('tile-hair-on')}) center 30%/cover}}
.a2 .r{{position:absolute;left:470px;top:94px;width:560px}}.a2 .logo{{font-size:26px;gap:10px}}.a2 .logo img{{width:34px;height:34px}}
.a2 h1{{font-size:46px;margin-top:12px}}
.a2 ul{{list-style:none;margin-top:16px}}.a2 li{{font-size:28px;font-weight:600;line-height:1.28;display:flex;gap:12px;white-space:nowrap}}
.a2 li b{{font-family:'Plus Jakarta Sans';font-weight:700;color:#0A6B55;min-width:200px;letter-spacing:-.02em}}.a2 li i{{font-style:normal;color:#3F554D;font-size:22px;align-self:center}}
.a2 .c{{font-size:26px;font-weight:700;margin-top:14px;color:#0A6B55}}
</style><div class="a2"><div class="pic"></div><div class="r">{LOGO}<h1>See the price first.</h1>
<ul><li><b>Hair</b>from {HAIR} <i>every 4 weeks</i></li><li><b>Peptides</b>from {PEP} <i>every 4 weeks</i></li><li><b>GLP-1</b>from {GLP} <i>every 4 weeks</i></li><li><b>Sexual Health</b>from {SEX} <i>a pack</i></li></ul>
<p class="c">Cancel any time.</p></div></div></div>"""


def app_fan():
    """A3. Three tiles side by side on the left, the categories as the headline. No number, so no price to mislead."""
    return f"""<div class="ad app" style="background:#EAF6EF"><style>
.a3 .t{{position:absolute;top:30px;width:150px;height:200px}}
.a3 .row{{position:absolute;left:30px;top:70px;width:450px;height:460px;display:flex;gap:0}}
.a3 .tile{{position:absolute;width:190px;height:253px;border-radius:16px;box-shadow:0 10px 24px rgba(21,48,42,.25)}}.a3 .tile .cap{{font-size:22px}}
.a3 .r{{position:absolute;left:490px;top:96px;width:540px}}.a3 .logo{{font-size:26px;gap:10px}}.a3 .logo img{{width:34px;height:34px}}
.a3 h1{{font-size:56px;margin-top:14px;line-height:1.05}}.a3 h1 span{{display:block}}
.a3 .note{{font-size:30px;font-weight:600;margin-top:18px;line-height:1.2}}.a3 .c{{color:#0A6B55;font-weight:700}}
</style><div class="a3"><div class="row">
<div class="tile hair" style="--c:{COL['hair']};left:6px;top:170px;transform:rotate(-5deg)"><div class="pic" style="background-image:url({png('tile-hair-on')})"></div><span class="cap">Hair</span></div>
<div class="tile pep" style="--c:{COL['pep']};left:130px;top:70px;z-index:2"><div class="pic" style="background-image:url({png('tile-hormone-on')})"></div><span class="cap">Peptides</span></div>
<div class="tile glp" style="--c:{COL['glp']};left:254px;top:170px;transform:rotate(5deg)"><div class="pic" style="background-image:url({png('tile-weight-on')})"></div><span class="cap">GLP-1</span></div></div>
<div class="r">{LOGO}<h1><span>Hair, peptides</span><span>and GLP-1.</span></h1><p class="note">Start online. <span class="c">Cancel any time.</span><br>Also Sexual Health and Women&#8217;s HRT.</p></div></div></div>"""


def app_big():
    """A4. One number, big, beside the hair bottle."""
    return f"""<div class="ad app" style="background:#EAF6EF"><style>
.a4 .pic{{position:absolute;left:0;top:0;width:420px;height:600px;background:url({png('tile-hair-on')}) center 30%/cover}}
.a4 .r{{position:absolute;left:470px;top:94px;width:560px}}.a4 .logo{{font-size:26px;gap:10px}}.a4 .logo img{{width:34px;height:34px}}
.a4 .sm{{font-family:'Plus Jakarta Sans';font-weight:700;font-size:38px;letter-spacing:-.03em;margin-top:14px}}
.a4 .big{{font-size:190px;margin-top:6px;margin-left:-6px}}
.a4 .note{{font-size:28px;font-weight:600;margin-top:10px;line-height:1.2}}
</style><div class="a4"><div class="pic"></div><div class="r">{LOGO}<p class="sm">Hair programs start at</p><div class="big">{HAIR}</div>
<p class="note">Every 4 weeks. No prepay. Cancel any time.</p></div></div></div>"""


def app_hrt():
    """A5. Mint, the HRT group photo, a gentle list. Sexual Health 21 and over is in the Rules text."""
    return f"""<div class="ad app" style="background:#EAF6EF"><style>
.a5 .pic{{position:absolute;left:-20px;top:40px;width:500px;height:520px;background:url({uri(HRT, 'image/jpeg')}) 66% 60%/auto 150% no-repeat}}
.a5 .r{{position:absolute;left:490px;top:96px;width:540px}}.a5 .logo{{font-size:26px;gap:10px}}.a5 .logo img{{width:34px;height:34px}}
.a5 h1{{font-size:50px;margin-top:14px}}.a5 .note{{font-size:28px;font-weight:600;margin-top:16px;line-height:1.22}}.a5 .c{{color:#0A6B55;font-weight:700}}
</style><div class="a5"><div class="pic"></div><div class="r">{LOGO}<h1>Programs<br>starting at {HAIR}</h1>
<p class="note">Hair from {HAIR} every 4 weeks. No prepay.<br>Also Women&#8217;s HRT, Sexual Health, GLP-1 and peptides.</p><p class="note c">Cancel any time.</p></div></div></div>"""


VERSIONS = [("TV-1-grid", tv_grid), ("TV-2-hair-hero", tv_hair), ("TV-3-price-ladder", tv_ladder), ("TV-4-big-65", tv_big65),
            ("TV-5-category-words", tv_words), ("TV-6-tile-band", tv_band),
            ("APP-1-hair-headline", app_hair), ("APP-2-price-list", app_list), ("APP-3-three-categories", app_fan),
            ("APP-4-big-65", app_big)]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    mark = uri(MARK, "image/svg+xml")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        for name, fn in VERSIONS:
            if only and not name.startswith(only):
                continue
            html = f"<html><head><link href=\"https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700&family=Hanken+Grotesk:wght@500;600;700&display=swap\" rel=\"stylesheet\"><style>{CSS}</style></head><body>{fn()}</body></html>".replace("{MARK}", mark)
            pg.set_content(html, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(200)
            # overflow check: anything poking outside the frame
            bad = pg.evaluate("""() => { const a = document.querySelector('.ad').getBoundingClientRect(); const out = [];
              document.querySelectorAll('.ad *').forEach(e => { if (e.closest('.pic,svg') ) return; const r = e.getBoundingClientRect();
              if (r.width && (r.right > a.right + 1 || r.bottom > a.bottom + 1 || r.left < a.left - 1)) out.push(e.className || e.tagName); }); return out.slice(0, 5); }""")
            f = OUT / f"{name}.png"
            pg.locator(".ad").screenshot(path=str(f))
            print("wrote", f.name, "overflow:", bad)
        b.close()


if __name__ == "__main__":
    main()

"""Renders the Dec 3 2026 gym concept sets: TV 1920 by 1080 with the QR code, app listing 1080 by 600.

Run from the repo root:  python -I tools/make_gym_concepts.py [prefix]
Output: _private/crunch/concepts-dec3/, never committed. Pictures are the site's own goal tiles, one product on its
colour, made in public/images/products/tile-*.webp, and the Women's HRT group photo.

Every price is read from the data, never typed here. Rules from vc-reviewer Dec 3 2026, kept in the builders below:
- Programs starting at $65 only beside a hair picture, never beside a GLP-1 vial.
- Every price carries its own terms: Hair every 4 weeks, no prepay; Sexual Health per pack; no shared "every 4 weeks"
  line under a list that holds Women's HRT, which is billed every 12 weeks.
- Sexual Health is 21 and over, so any picture that names it says so in the fine print.
- No prescription in a headline, no outcome words. A price never reads per month; it reads every 4 weeks.
Rules changed by Dourado, Dec 8 2026, in his words "Yes, change rules", for the Crunch ads and the Crunch page:
- The 12-week plan may be called the 3-month plan. The Crunch page and the app listing text say that it is 12 weeks.
- A headline may say "Crunch members save up to" the real saving with no same-prices line on the ad. The Crunch page
  says prices are the same for everyone. Still never written: exclusive, member price, discount, deal, special.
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



# ---------------------------------------------------------------- Crunch members set, Dec 8 2026
# Dourado: Crunch only, their logo and colours, the address /crunch. The logo is the file he sent, assets-in/crunch.
# The orange is F99919, read Dec 8 2026 from the style sheet of crunch.com itself, beside its near black 212121. Prices are the real ones: no "was" price is
# shown anywhere, because no higher price was ever charged.
CURL = "https://www.velacorehealth.com/crunch"
CLOGO = ROOT / "assets-in" / "crunch" / "crunch-logo-round.png"
PEPTIDE = ROOT / "assets-in" / "gym" / "hero-peptide-trio-float.jpg"
CY = "#F99919"
WLOGO = LOGO.replace('<img', '<img style="filter:brightness(0) invert(1)"')
CCSS = f"""
.cr{{background:#0B0B0B;color:#fff}}.cr .logo{{color:#fff}}.cr .logo b{{color:#fff}}
.cr .pair{{display:flex;align-items:center;gap:26px}}.cr .pair .x{{font-size:44px;font-weight:600;color:{CY}}}
.cr .fine{{color:#C9C9C9}}.cr h1 em{{font-style:normal;color:{CY}}}
.cr .tag{{display:inline-block;background:{CY};color:#0B0B0B;font-family:'Plus Jakarta Sans';font-weight:700;border-radius:999px;white-space:nowrap}}
.cr .pair .cl{{border-radius:50%;box-sizing:content-box;background:#000;border-style:solid;border-color:{CY}}}.cr .pair .vl{{display:flex;flex-direction:column;gap:2px}}.cr .pair .vl i{{font-style:normal;font-weight:600;color:{CY}}}
.cr .scan p{{color:#fff}}.cr .scan small{{color:{CY}}}
"""


def cscan(px):
    return f'<div class="scan"><div class="code" style="width:{px}px;height:{px}px">{qr.svg(CURL, module=1)}</div><p>Scan or visit<small>velacorehealth.com/crunch</small></p></div>'


def cpair(px):
    """The co-brand lockup. Dec 8 2026, Dourado: no member pill, a bigger Crunch logo, a real co-branding look."""
    big, fs = int(px * 1.6), max(15, int(px * .25))
    return (f'<div class="pair"><img class="cl" style="border-width:{max(4, round(big * .035))}px" src="{uri(CLOGO, "image/png")}" width="{big}" height="{big}" alt="">'
            f'<span class="x">&#215;</span><span class="vl">{WLOGO}<i style="font-size:{fs}px">Crunch Perks partner</i></span></div>')


def crunch_tv_ladder():
    """C-TV-1. Black screen, both logos, four colour tiles with the real prices."""
    def priced(kind, label, price, terms):
        return tile(kind, label, f'<div class="price"><b>{price}</b><i>{terms}</i></div>')
    tiles = (priced("hair", "Hair", f"from {HAIR}", "every 4 weeks") + priced("pep", "Peptides", f"${PRICES['sermorelin']}", "Sermorelin<br>every 4 weeks")
             + priced("glp", "GLP-1", f"${PRICES['tirzepatide']}", "Tirzepatide<br>every 4 weeks") + priced("sex", "Sexual Health", f"from {SEX}", "per pack"))
    return f"""<div class="ad tv cr"><style>{CCSS}
.c1 .l{{position:absolute;left:96px;top:64px;width:760px}}
.c1 .tag{{font-size:34px;padding:10px 26px;margin-top:44px}}
.c1 h1{{font-size:92px;margin-top:22px}}.c1 .note{{color:#fff;margin-top:22px;font-size:34px}}
.c1 .scan{{position:absolute;left:0;top:620px}}.c1 .scan p{{font-size:28px}}.c1 .scan small{{font-size:33px}}
.c1 .row{{position:absolute;right:70px;top:110px;display:flex;gap:16px}}
.c1 .tile{{width:240px;height:640px;border-radius:20px}}
.c1 .tile .pic{{top:0;bottom:auto;height:420px;background-size:cover;background-position:center 38%}}
.c1 .tile .cap{{bottom:auto;top:370px;background:none;font-size:34px;padding:0;color:#fff}}
.c1 .tile .price{{position:absolute;left:0;right:0;top:470px;text-align:center;color:#fff}}
.c1 .price b{{display:block;font-family:'Plus Jakarta Sans';font-size:44px;letter-spacing:-.03em;line-height:1.05}}
.c1 .price i{{display:block;font-style:normal;font-size:30px;font-weight:600;margin-top:6px}}
.c1 .also{{position:absolute;right:70px;top:780px;width:1008px;font-size:32px;font-weight:600;color:#fff}}
</style><div class="c1"><div class="l">{cpair(110)}<h1>See the price<br><em>before you start.</em></h1>
<p class="note">No prepay on these prices. Cancel any time.</p>{cscan(250)}</div>
<div class="row">{tiles}</div><p class="also">Every program and price is on the Crunch page.</p></div><p class="fine">{FINE_SEX}</p></div>"""


def crunch_tv_peptide():
    """C-TV-2. His peptide headline, on black, with the Crunch logo and the member tag."""
    return f"""<div class="ad tv cr"><style>{CCSS}
.c2 .l{{position:absolute;left:96px;top:64px;width:1000px}}
.c2 .tag{{font-size:34px;padding:10px 26px;margin-top:44px}}
.c2 h1{{font-size:104px;margin-top:22px}}
.c2 .grid{{display:flex;gap:56px;margin-top:34px}}.c2 .grid span{{display:flex;flex-direction:column;font-size:34px;font-weight:600}}
.c2 .grid b{{font-family:'Plus Jakarta Sans';font-size:84px;letter-spacing:-.03em;line-height:1.05;color:{CY}}}
.c2 .note{{color:#fff;margin-top:8px;font-size:34px}}
.c2 .scan{{position:absolute;left:0;top:700px}}.c2 .code{{}}.c2 .scan p{{font-size:30px}}.c2 .scan small{{font-size:40px}}
.c2 .card{{position:absolute;right:70px;top:150px;width:700px;height:714px;border-radius:28px;background:#DDF0E7 url({uri(PEPTIDE, 'image/jpeg')}) -584px 0/1280px auto no-repeat}}
</style><div class="c2"><div class="l">{cpair(110)}<h1>Yep. You&#8217;re looking<br>at a <em>peptide ad.</em></h1>
<div class="grid"><span>Sermorelin<b>${PRICES['sermorelin']}</b></span><span>Tirzepatide<b>${PRICES['tirzepatide']}</b></span><span>Glutathione<b>${PRICES['glutathione']}</b></span></div>
<p class="note">All every 4 weeks. No prepay.</p>{cscan(210)}</div><div class="card"></div></div>
<p class="fine">Prescription required. 18+; GLP-1 programs 18 to 74 to start. An independent licensed clinician decides. Compounded medications are not FDA approved. Product images are illustrations.</p></div>"""


def crunch_app_peptide():
    """C-APP-1. Photo left under the app's chips, black panel right with both logos."""
    return f"""<div class="ad app cr"><style>{CCSS}
.c3 .pic{{position:absolute;left:0;top:0;width:510px;height:600px;background:#DDF0E7 url({uri(PEPTIDE, 'image/jpeg')}) -530px 0/auto 600px no-repeat}}
.c3 .r{{position:absolute;left:540px;top:98px;width:500px}}.c3 .logo{{font-size:24px;gap:8px}}.c3 .logo img{{width:30px;height:30px}}
.c3 .pair{{gap:12px}}.c3 .pair .x{{font-size:24px}}
.c3 .tag{{font-size:20px;padding:6px 16px;margin-top:14px}}
.c3 h1{{font-size:38px;margin-top:10px;white-space:nowrap}}
.c3 .grid{{display:flex;gap:18px;margin-top:14px}}.c3 .grid span{{display:flex;flex-direction:column;font-size:20px;font-weight:600}}
.c3 .grid b{{font-family:'Plus Jakarta Sans';font-size:46px;letter-spacing:-.03em;line-height:1.05;color:{CY}}}
.c3 .note{{color:#fff;font-size:24px;margin-top:4px}}
</style><div class="c3"><div class="pic"></div><div class="r">{cpair(52)}
<h1>Yep. You&#8217;re looking<br>at a <em>peptide ad.</em></h1>
<div class="grid"><span>Sermorelin<b>${PRICES['sermorelin']}</b></span><span>Tirzepatide<b>${PRICES['tirzepatide']}</b></span><span>Glutathione<b>${PRICES['glutathione']}</b></span></div>
<p class="note">All every 4 weeks. No prepay.</p></div></div></div>"""


def crunch_app_list():
    """C-APP-2. The price list, on black, hair bottle on its colour at the left."""
    return f"""<div class="ad app cr"><style>{CCSS}
.c4 .pic{{position:absolute;left:0;top:0;width:430px;height:600px;background:url({png('tile-hair-on')}) center 30%/cover}}
.c4 .r{{position:absolute;left:468px;top:98px;width:580px}}.c4 .logo{{font-size:24px;gap:8px}}.c4 .logo img{{width:30px;height:30px}}
.c4 .pair{{gap:12px}}.c4 .pair .x{{font-size:24px}}
.c4 .tag{{font-size:20px;padding:6px 16px;margin-top:14px}}
.c4 h1{{font-size:40px;margin-top:10px}}
.c4 ul{{list-style:none;margin-top:10px}}.c4 li{{font-size:25px;font-weight:600;line-height:1.3;display:flex;gap:12px;white-space:nowrap}}
.c4 li b{{font-family:'Plus Jakarta Sans';font-weight:700;color:{CY};min-width:186px;letter-spacing:-.02em}}.c4 li i{{font-style:normal;color:#C9C9C9;font-size:20px;align-self:center}}
</style><div class="c4"><div class="pic"></div><div class="r">{cpair(52)}<h1>See the price first.</h1>
<ul><li><b>Hair</b>from {HAIR} <i>every 4 weeks</i></li><li><b>Peptides</b>from {PEP} <i>every 4 weeks</i></li><li><b>GLP-1</b>from {GLP} <i>every 4 weeks</i></li><li><b>Sexual Health</b>from {SEX} <i>a pack</i></li></ul></div></div></div>"""



# Dec 8 2026: Dourado's Gemini picture of the trio on black with orange rim light, made for this ad so nothing is boxed in.
# Labels checked word for word against the mint original. Pasted copy, 1999 by 1125; swap in the download when it comes.
CTRIO = ROOT / "assets-in" / "gym" / "hero-peptide-trio-crunch.jpg"


def crunch_tv_peptide2():
    """C-TV-2. The picture is the whole screen; words sit in its dark left side."""
    return f"""<div class="ad tv cr" style="background:#111 url({uri(CTRIO, 'image/jpeg')}) center/cover"><style>{CCSS}
.c5 .l{{position:absolute;left:96px;top:64px;width:1000px}}
.c5 .tag{{font-size:34px;padding:10px 26px;margin-top:40px}}
.c5 h1{{font-size:88px;margin-top:22px}}
.c5 .grid{{display:flex;gap:52px;margin-top:30px}}.c5 .grid span{{display:flex;flex-direction:column;font-size:34px;font-weight:600}}
.c5 .grid b{{font-family:'Plus Jakarta Sans';font-size:84px;letter-spacing:-.03em;line-height:1.05;color:{CY}}}
.c5 .note{{color:#fff;margin-top:8px;font-size:34px}}
.c5 .scan{{position:absolute;left:0;top:700px}}.c5 .scan p{{font-size:30px}}.c5 .scan small{{font-size:40px}}
</style><div class="c5"><div class="l">{cpair(110)}<h1>Yep. You&#8217;re looking<br>at a <em>peptide ad.</em></h1>
<div class="grid"><span>Sermorelin<b>${PRICES['sermorelin']}</b></span><span>Tirzepatide<b>${PRICES['tirzepatide']}</b></span><span>Glutathione<b>${PRICES['glutathione']}</b></span></div>
<p class="note">All every 4 weeks. No prepay.</p>{cscan(210)}</div></div>
<p class="fine">Prescription required. 18+; GLP-1 programs 18 to 74 to start. An independent licensed clinician decides. Compounded medications are not FDA approved. Product images are illustrations.</p></div>"""


def crunch_app_peptide2():
    """C-APP-1. The vials cut from the same picture sit left, under the app's chips; its own dark runs on to the right."""
    return f"""<div class="ad app cr" style="background:#131211"><style>{CCSS}
.c6 .pic{{position:absolute;left:-40px;top:-10px;width:640px;height:620px;background:url({uri(CTRIO, 'image/jpeg')}) -478px 0/auto 620px no-repeat;
  -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 10%,#000 80%,transparent 100%)}}
.c6 .r{{position:absolute;left:566px;top:98px;width:500px}}.c6 .logo{{font-size:24px;gap:8px}}.c6 .logo img{{width:30px;height:30px}}
.c6 .pair{{gap:12px}}.c6 .pair .x{{font-size:24px}}
.c6 .tag{{font-size:20px;padding:6px 16px;margin-top:14px}}
.c6 h1{{font-size:36px;margin-top:10px;white-space:nowrap}}
.c6 .grid{{display:flex;gap:16px;margin-top:14px}}.c6 .grid span{{display:flex;flex-direction:column;font-size:19px;font-weight:600}}
.c6 .grid b{{font-family:'Plus Jakarta Sans';font-size:44px;letter-spacing:-.03em;line-height:1.05;color:{CY}}}
.c6 .note{{color:#fff;font-size:23px;margin-top:4px}}
</style><div class="c6"><div class="pic"></div><div class="r">{cpair(52)}
<h1>Yep. You&#8217;re looking<br>at a <em>peptide ad.</em></h1>
<div class="grid"><span>Sermorelin<b>${PRICES['sermorelin']}</b></span><span>Tirzepatide<b>${PRICES['tirzepatide']}</b></span><span>Glutathione<b>${PRICES['glutathione']}</b></span></div>
<p class="note">All every 4 weeks. No prepay.</p></div></div></div>"""



# Dec 8 2026, Dourado: show an incentive the way the competitor above us does, with its cost in view. The crossed-out number
# is the real month to month price and the big number is the real 12-week plan price, both read from the program data, with
# the up-front charge printed under each. The saving is the same for everyone, so no line calls it a Crunch price.
import build_programs as _bp  # noqa: E402


def _plans(slug):
    pl = {x["id"]: x for x in next(p for p in _bp.PROGRAMS if p["slug"] == slug)["plans"]}
    m, w = int(pl["monthly"]["price"].strip("$")), int(pl["12week"]["price"].strip("$"))
    up = pl["12week"]["note"].split(" ")[0]
    assert up == f"${w * 3}", (slug, up)
    return m, w, up, (m - w) * 3


def _save_cols():
    """Dec 8 2026, Dourado: no up-front amounts on the ad, too much to read; they are on the Crunch page. The price payable
    with no prepay still leads, and the saving names the 12-week plan."""
    out, best = "", 0
    for slug, name in (("sermorelin", "Sermorelin"), ("tirzepatide", "Tirzepatide"), ("glutathione", "Glutathione")):
        m, w, up, sv = _plans(slug)
        best = max(best, sv)
        out += f'<span>{name}<b>${m}</b><i>every 4 weeks, no prepay</i><em>Save ${sv}</em><u>on the 12-week plan</u></span>'
    return out, best


# Wording from the refund policy; what the plan renews into is still open with OpenLoop, so no term is stated.
SAVE_NOTE = "12-week plans are paid up front and renew. Every price is on the Crunch page."


def crunch_tv_save():
    """C-TV-3. The 12-week plan as the incentive, every number from the program data."""
    cols, best = _save_cols()
    return f"""<div class="ad tv cr" style="background:#111 url({uri(CTRIO, 'image/jpeg')}) center/cover"><style>{CCSS}
.c7 .l{{position:absolute;left:96px;top:56px;width:1040px}}
.c7 h1{{font-size:82px;margin-top:30px}}
.c7 .grid{{display:flex;gap:30px;margin-top:30px}}.c7 .grid span{{display:flex;flex-direction:column;font-size:34px;font-weight:600;width:270px}}
.c7 .grid b{{font-family:'Plus Jakarta Sans';font-size:88px;letter-spacing:-.03em;line-height:1;color:#fff;margin-top:2px}}
.c7 .grid i{{font-style:normal;font-size:22px;font-weight:600;color:#fff;margin-top:2px}}
.c7 .grid em{{font-style:normal;font-family:'Plus Jakarta Sans';font-weight:700;font-size:44px;line-height:1;color:{CY};margin-top:16px;padding-top:14px;border-top:3px solid {CY}}}
.c7 .grid u{{text-decoration:none;font-size:22px;font-weight:600;color:#fff;margin-top:4px}}
.c7 .note{{color:#fff;margin-top:20px;font-size:24px;line-height:1.25;max-width:860px}}
.c7 .scan{{position:absolute;left:0;top:780px}}.c7 .scan p{{font-size:28px}}.c7 .scan small{{font-size:38px}}
</style><div class="c7"><div class="l">{cpair(92)}<h1>Save up to <em>${best}</em><br>on a 12-week plan.</h1>
<div class="grid">{cols}</div>
<p class="note">{SAVE_NOTE}</p>{cscan(140)}</div></div>
<p class="fine">Prescription required. 18+; GLP-1 programs 18 to 74 to start. An independent licensed clinician decides. Compounded medications are not FDA approved. Product images are illustrations.</p></div>"""


def crunch_app_save():
    """C-APP-3. The same offer for the app listing, as rows. The words start at x 650 so the app's red badge, which runs to about x 640, covers none of them."""
    rows, best = "", 0
    for slug, name in (("sermorelin", "Sermorelin"), ("tirzepatide", "Tirzepatide"), ("glutathione", "Glutathione")):
        m, w, up, sv = _plans(slug)
        best = max(best, sv)
        rows += f'<div><span>{name}</span><b>${m}</b><em>Save ${sv} on 12 weeks</em><i>every 4 weeks, no prepay</i></div>'
    return f"""<div class="ad app cr" style="background:#131211"><style>{CCSS}
.c8 .pic{{position:absolute;left:0;top:-10px;width:660px;height:620px;background:url({uri(CTRIO, 'image/jpeg')}) -440px 0/auto 620px no-repeat;
  -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 8%,#000 80%,transparent 100%)}}
.c8 .r{{position:absolute;left:650px;top:94px;width:420px}}.c8 .logo{{font-size:21px;gap:7px}}.c8 .logo img{{width:26px;height:26px}}
.c8 .pair{{gap:9px}}.c8 .pair .x{{font-size:20px}}
.c8 h1{{font-size:28px;line-height:1.1;margin-top:10px}}
.c8 .rows div{{margin-top:12px}}.c8 .rows span{{display:inline-block;width:114px;font-size:19px;font-weight:600;color:#fff}}
.c8 .rows b{{font-family:'Plus Jakarta Sans';font-size:32px;letter-spacing:-.02em;line-height:1;color:#fff;margin-right:10px}}
.c8 .rows em{{font-style:normal;font-weight:700;font-size:17px;color:{CY}}}
.c8 .rows i{{display:block;font-style:normal;font-size:15px;font-weight:500;color:#fff;margin-top:1px}}
.c8 .note{{color:#fff;font-size:14px;margin-top:14px;line-height:1.25}}
</style><div class="c8"><div class="pic"></div><div class="r">{cpair(38)}
<h1>Save up to <em>${best}</em><br>on a 12-week plan.</h1>
<div class="rows">{rows}</div>
<p class="note">{SAVE_NOTE}</p></div></div></div>"""


# Dec 8 2026, Dourado: these two ads say 3-month plan, not 12-week; he finds it reads shorter. The plan itself is 12 weeks
# and the Crunch page and listing text still say 12 weeks.
def crunch_tv_members():
    """C-TV-4. Dec 8 2026, Dourado: 7 to 10 seconds on screen, so one line to read, a much bigger Crunch logo and QR code,
    and it speaks to Crunch members by name. The saving is the best one in the program data."""
    _, best = _save_cols()
    return f"""<div class="ad tv cr" style="background:#111 url({uri(CTRIO, 'image/jpeg')}) center/cover"><style>{CCSS}
.c9 .l{{position:absolute;left:96px;top:50px;width:1000px}}
.c9 .logo{{font-size:52px}}.c9 .logo img{{width:64px;height:64px}}
.c9 h1{{font-size:104px;line-height:1.02;margin-top:26px;white-space:nowrap}}
.c9 .sub{{color:#fff;font-size:40px;font-weight:600;margin-top:18px}}
.c9 .scan{{position:absolute;left:0;top:606px;display:flex;align-items:flex-end;gap:36px;white-space:nowrap}}
.c9 .scan .code{{background:#fff;padding:14px;border-radius:14px;box-shadow:0 0 0 6px {CY}}}
.c9 .scan p{{font-size:40px;font-weight:600;margin:0;line-height:1.1}}.c9 .scan small{{display:block;font-family:'Plus Jakarta Sans';font-size:66px;font-weight:700;letter-spacing:-.02em;line-height:1;margin-top:10px}}
</style><div class="c9"><div class="l">{cpair(150)}<h1>Crunch members<br><em>save up to ${best}.</em></h1>
<p class="sub">On a 3-month plan, paid up front.</p>
<div class="scan"><div class="code" style="width:290px;height:290px">{qr.svg(CURL, module=1)}</div><p>Scan to see every price<small>velacorehealth.com/crunch</small></p></div></div></div>
<p class="fine">Prescription required. 18+; GLP-1 programs 18 to 74 to start. An independent licensed clinician decides. Compounded medications are not FDA approved. Product images are illustrations.</p></div>"""


def crunch_app_members():
    """C-APP-4. Dec 8 2026, Dourado: no orange bar; Velacore on the left over the picture, the Crunch logo and the words on
    the right, the web address on it, and a from price. vc-reviewer Dec 8 2026: the hair price never sits beside these vials, so the from price is the peptide one, Glutathione, which is in the picture.
    The top right corner stays clear for the app's bookmark; words start at x 650, right of its red badge."""
    _, best = _save_cols()
    ring = max(4, round(150 * .035))
    return f"""<div class="ad app cr" style="background:#131211"><style>{CCSS}
.c10 .pic{{position:absolute;left:0;top:-10px;width:660px;height:620px;background:url({uri(CTRIO, 'image/jpeg')}) -440px 0/auto 620px no-repeat;
  -webkit-mask-image:linear-gradient(90deg,transparent 0,#000 8%,#000 80%,transparent 100%)}}
.c10 .vc{{position:absolute;left:24px;top:94px}}.c10 .logo{{font-size:27px;gap:9px}}.c10 .logo img{{width:34px;height:34px}}
.c10 .r{{position:absolute;left:650px;top:92px;width:406px}}
.c10 .cl{{display:block;margin-left:auto;border-radius:50%;box-sizing:content-box;background:#000;border:{ring}px solid {CY}}}
.c10 h1{{font-size:47px;line-height:1.04;margin-top:10px;white-space:nowrap}}
.c10 .sub{{color:#fff;font-size:22px;font-weight:600;margin-top:8px}}
.c10 .from{{color:#fff;font-size:22px;font-weight:600;margin-top:4px}}
.c10 .web{{font-family:'Plus Jakarta Sans';font-weight:700;font-size:29px;letter-spacing:-.01em;color:{CY};margin-top:12px}}
</style><div class="c10"><div class="pic"></div><div class="vc">{WLOGO}</div><div class="r">
<img class="cl" src="{uri(CLOGO, "image/png")}" width="150" height="150" alt="">
<h1>Crunch members<br><em>save up to ${best}.</em></h1>
<p class="sub">On a 3-month plan, paid up front.</p>
<p class="from">Peptides from {PEP} every 4 weeks.</p>
<p class="web">velacorehealth.com/crunch</p></div></div></div>"""


VERSIONS = [("TV-1-grid", tv_grid), ("TV-2-hair-hero", tv_hair), ("TV-3-price-ladder", tv_ladder), ("TV-4-big-65", tv_big65),
            ("TV-5-category-words", tv_words), ("TV-6-tile-band", tv_band),
            ("APP-1-hair-headline", app_hair), ("APP-2-price-list", app_list), ("APP-3-three-categories", app_fan),
            ("APP-4-big-65", app_big),
            ("CRUNCH-TV-1-price-ladder", crunch_tv_ladder), ("CRUNCH-TV-2-peptide", crunch_tv_peptide2),
            ("CRUNCH-APP-1-peptide", crunch_app_peptide2), ("CRUNCH-APP-2-price-list", crunch_app_list),
            ("CRUNCH-TV-3-save-12-week", crunch_tv_save), ("CRUNCH-APP-3-save-12-week", crunch_app_save),
            ("CRUNCH-TV-4-members-save", crunch_tv_members), ("CRUNCH-APP-4-members-save", crunch_app_members)]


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

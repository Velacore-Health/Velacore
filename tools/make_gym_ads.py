"""Renders the Crunch gym screen ads, 1920 by 1080, one PNG per version.

Run from the repo root:  python -I tools/make_gym_ads.py
Output: _private/crunch/ads/velacore-gym-<version>.png, never committed. Plan: docs/plan-crunch-gym-screens.md.
Made Nov 30 2026. The price comes from the site audit's price list, never typed here. The QR code is made by
tools/qr.py and points at the gym page; scan every file with a phone before it is sent to the gym.
"""
import base64
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import qr  # noqa: E402

OUT = ROOT / "_private" / "crunch" / "ads"
URL = "https://www.velacorehealth.com/gym"
SHOWN_URL = "velacorehealth.com/gym"
PRICES = json.loads((ROOT / ".claude" / "skills" / "vc-site-audit" / "audit-config.json").read_text(encoding="utf-8"))["planned_prices"]
WEIGHT_FROM = min(PRICES[k] for k in ("tirzepatide", "semaglutide", "microdosing"))
PRICE = f"From ${WEIGHT_FROM} every 4 weeks"
PHOTO = ROOT / "assets-in" / "lifestyle" / "goal-weight.jpg"
MARK = ROOT / "public" / "logo-mark.svg"
# Fine print per vc-reviewer Nov 30 2026: independent clinician, the illustration note from BRAND.md for labeled vials,
# adults only since a gym screen cannot be age-targeted, and the site's exact FDA sentence.
FINE = ("Prescription required. For adults 18 and over. An independent licensed clinician decides whether a program is "
        "appropriate for you. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or "
        "efficacy. Product images are illustrations. Your medication is prepared and labeled by a licensed 503A pharmacy "
        "and may look different.")

# Nov 30 2026, Dourado asked for more edge. Headlines by vc-copy, every fact already on the live site; the calm first set
# is in git history. Dourado's "New year, new you" was ruled out: next to a GLP-1 vial in a gym it reads as a weight promise.
VERSIONS = [
    ("spotter", "Your spotter can't prescribe.", f"GLP-1 programs. A licensed clinician in your state decides. {PRICE}.", "dark"),
    # "Not prescribed" rather than "Clinician says no", vc-reviewer: a later refill decision is not refundable once shipped.
    ("refund", "Not prescribed? Refunded in full.", f"GLP-1 programs, prescribed online. {PRICE}.", "dark"),
    ("insurance", "Insurance not invited.", f"GLP-1 programs, paid out of pocket. {PRICE}.", "dark"),
    # January only, then retired. Replaces "The gym is packed. The visit's online.", blocked by vc-reviewer Nov 30 2026: set
    # against the gym it implies the medication stands in for the workout, and it knocks the host on its own screens.
    ("new-year", "New year. Start online with a licensed clinician.", f"GLP-1 programs, prescribed online. {PRICE}.", "dark"),
]

PAGE = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700&family=Hanken+Grotesk:wght@500;600&display=swap" rel="stylesheet">
<style>
html,body{margin:0;background:#fff}
.ad{width:1920px;height:1080px;position:relative;overflow:hidden;background:#fff;color:#15302A;font-family:'Hanken Grotesk',sans-serif}
.photo{position:absolute;top:0;right:0;width:880px;height:950px;background:url("{{PHOTO}}") no-repeat;background-size:auto 1350px;
  background-position:-462px -208px}
.photo::before{content:"";position:absolute;inset:0 auto 0 0;width:150px;background:linear-gradient(90deg,#fff,rgba(255,255,255,0))}
.photo::after{content:"";position:absolute;inset:auto 0 0 0;height:90px;background:linear-gradient(0deg,#fff,rgba(255,255,255,0))}
.copy{position:absolute;left:110px;top:56px;width:900px;height:880px;display:flex;flex-direction:column}
.lockup{display:flex;align-items:center;gap:18px}
.lockup img{height:76px;width:auto}
.lockup span{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:50px;letter-spacing:-1px}
.lockup b{font-weight:700;color:#0C8F72}
h1{font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:80px;line-height:1.05;letter-spacing:-2px;margin:44px 0 0}
.sub{font-size:42px;line-height:1.25;font-weight:500;margin:26px 0 0;color:#15302A}
.scan{display:flex;align-items:center;gap:40px;margin-top:auto}
.scan .code{width:360px;height:360px;border-radius:18px;overflow:hidden;box-shadow:0 0 0 2px #D5E0DB}
.scan .code svg{width:100%;height:100%;display:block}
.scan p{margin:0;font-size:42px;font-weight:600;line-height:1.25}
.scan p small{display:block;font-size:36px;font-weight:600;color:#0A7A61;margin-top:10px}
.fine{position:absolute;left:110px;right:110px;bottom:0;height:130px;margin:0;display:flex;align-items:center;font-size:28px;line-height:1.3;color:#5F716A;background:#fff}
/* Bold version, Nov 30 2026, Dourado asked for more edge: the brand's dark pine panel with its two soft glows, BRAND.md
   section 2, huge white type, and the vial photo as a bright card so it pops on a gym TV between other ads. */
.ad.dark{color:#fff;background:radial-gradient(1000px 760px at 100% 0%,rgba(12,143,114,.38),rgba(12,143,114,0) 62%),
  radial-gradient(900px 700px at 0% 100%,rgba(62,95,192,.30),rgba(62,95,192,0) 62%),linear-gradient(160deg,#173A32,#13291F)}
.dark .photo{top:66px;right:96px;width:740px;height:790px;border-radius:40px;background-size:auto 1250px;background-position:-465px -233px;
  box-shadow:0 30px 80px rgba(0,0,0,.35)}
.dark .photo::before,.dark .photo::after{display:none}
.dark .copy{width:940px}
.dark .lockup span,.dark .lockup b{color:#fff}
.dark h1{color:#fff;font-size:112px;line-height:1;letter-spacing:-3px;margin-top:48px}
.dark .sub{color:#D7EBE3}
.dark .scan .code{box-shadow:none}
.dark .scan p{color:#fff}.dark .scan p small{color:#C9EEDF}
.dark .fine{background:transparent;color:#B7CBC4}
</style></head><body>
<div class="ad {{THEME}}"><div class="photo"></div>
<p class="fine">{{FINE}}</p>
<div class="copy">
  <div class="lockup"><img src="{{MARK}}" alt=""><span>Velacore <b>Health</b></span></div>
  <h1>{{HEAD}}</h1>
  <p class="sub">{{SUB}}</p>
  <div class="scan"><div class="code">{{QRSVG}}</div><p>Scan to see how it works<small>{{URLTEXT}}</small></p></div>
</div></div>
</body></html>"""


def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    code = qr.svg(URL, module=1)
    # Text first, pictures last, so no placeholder can ever match inside the encoded picture data.
    base = PAGE.replace("{{QRSVG}}", code).replace("{{URLTEXT}}", SHOWN_URL).replace("{{FINE}}", FINE)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        for slug, head, sub, *theme in VERSIONS:
            html = base.replace("{{HEAD}}", head).replace("{{SUB}}", sub).replace("{{THEME}}", theme[0] if theme else "")
            html = html.replace("{{MARK}}", data_uri(MARK, "image/svg+xml")).replace("{{PHOTO}}", data_uri(PHOTO, "image/jpeg"))
            pg.set_content(html, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            # Shrink the headline until the QR block clears the fine print band, so a longer line never overlaps it.
            size = pg.evaluate("""() => { const h = document.querySelector('h1'), s = document.querySelector('.scan'),
                lim = document.querySelector('.fine').getBoundingClientRect().top - 14;
                let px = parseFloat(getComputedStyle(h).fontSize);
                const c = document.querySelector('.copy'); c.style.height = 'auto';
                const fit = () => s.getBoundingClientRect().bottom <= lim;
                s.style.marginTop = '40px';
                while (!fit() && px > 60) { px -= 2; h.style.fontSize = px + 'px'; }
                c.style.height = (lim - c.getBoundingClientRect().top) + 'px'; s.style.marginTop = 'auto';
                return px; }""")
            over = pg.evaluate("""() => { const c = document.querySelector('.copy'); const f = document.querySelector('.fine');
                return {scanBottom: Math.round(document.querySelector('.scan').getBoundingClientRect().bottom), subBottom: Math.round(document.querySelector('.sub').getBoundingClientRect().bottom), fineLines: Math.round(f.scrollHeight), fineBottom: Math.round(f.getBoundingClientRect().bottom), copyRight: Math.round(Math.max(...[...c.querySelectorAll('h1,.sub,.fine,.scan p')].map(e => e.getBoundingClientRect().right))),
                        photoLeft: Math.round(document.querySelector('.photo').getBoundingClientRect().left)}; }""")
            out = OUT / f"velacore-gym-{slug}.png"
            pg.locator(".ad").screenshot(path=str(out))
            print("wrote", out.relative_to(ROOT).as_posix(), "headline px", size, over)
        b.close()


if __name__ == "__main__":
    main()

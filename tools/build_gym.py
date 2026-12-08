"""Builds the hidden Crunch landing page, public/crunch.html, where the Crunch screen and app QR codes land.
Renamed from /gym on Dec 8 2026 on Dourado's word. netlify.toml forwards /gym and /gym.html to /crunch so the codes
already on screens keep working. Crunch logo and colours are used on Dourado's word; Crunch has not approved them in
writing, see docs/crunch-exclusive-dec8.md.

Run from the repo root:  python -I tools/build_gym.py   (after build_programs.py and build_pages.py)
Plan: docs/plan-crunch-gym-screens.md, "Where the QR code goes". Built Dec 1 2026 on Dourado's word, "build out the
gym page so we can track".
- Out of the menu and the sitemap, and noindex, so only people who scan the gym ad reach it.
- Tracking: it carries the same Google Analytics tag as the home and program pages, so visits to /gym are counted in
  Google Analytics as gym traffic. The page asks nothing about health and collects nothing.
- The program cards are the Pricing page cards, cut out of build_pages.price_cards(), so every price is read from the
  program data and never typed here. It shows the five programs on the gym ads: the three GLP-1 programs, then NAD+
  and Sermorelin.
- The Start buttons lead to the Start pages, which wait on OpenLoop's intake links like every other Start button.
"""
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bpg = load("build_pages")
bp = bpg.bp
GLP = ["microdosing", "semaglutide", "tirzepatide"]
MORE = ["nad", "glutathione", "sermorelin"] + [d["slug"] for d in bp.LIVE_DRAFTS]  # Glutathione added Dec 1 2026: the GLP-1 gym ad names all three. Same day, Dourado: every launched program is listed here too

PAGE = {
    "slug": "crunch",
    "title": "Velacore Health for Crunch Members",
    "meta": "How Velacore works, what each program costs, and how to start online. An independent licensed clinician decides. Prescription required.",
    "h1": "Velacore Health, for Crunch members",
    "lede": "You found us at your Crunch. Here is how Velacore works, what each program costs, and how to begin. "
            "An independent licensed clinician decides whether a program is appropriate for you. Prescription required.",
    "sections": [
        ("Who we are", [
            "Velacore Health is a telehealth platform and a Crunch Fitness Perks partner. Crunch Fitness does not provide medical care or prescribe medication, and does not review or endorse any treatment. "
            "Your clinician is an independent licensed physician or nurse practitioner with no tie to Crunch.",
        ]),
        ("How it works", [
            "1. <strong>Answer questions online.</strong> Pick a program and complete a secure intake about your health, history and medications.\n"
            "2. <strong>A clinician reviews it.</strong> A physician or nurse practitioner licensed in your state reviews your intake and decides whether to prescribe.\n"
            "3. <strong>A pharmacy prepares it.</strong> If you are prescribed, a licensed compounding pharmacy prepares your medication and ships it to you.",
            "Starting a visit is not a guarantee of treatment. Velacore is a telehealth platform and has no say in the clinician's decision.",
        ]),
        ("GLP-1 programs", ["{{cards:glp}}"]),
        # The illustration note, the same sentence as under the Pricing page cards, vc-reviewer Dec 1 2026.
        ("Also offered", ["{{cards:more}}",
                          "Product images are illustrations. Your medication is prepared and labeled by a licensed pharmacy and may look different."]),
        # The refund line, the Pricing page's own words; every ad landing page states the refund terms, vc-ads policy checklist.
        ("Good to know", [
            "- Not prescribed? Your program payment is refunded in full.\n"
            # The cancel line, word for word from the refund policy; the gym ads say "Cancel any time", Dec 1 2026.
            "- You may cancel at any time, for any reason, by messaging patient support. Cancellation stops future charges. Medication that has already shipped is not refunded.\n"
            "- GLP-1 programs are for adults 18 to 74 to start. Each program page states who the program is for.\n"
            # The renewal line, from the refund policy; vc-reviewer Dec 8 2026, since the ads now offer the 12-week plan.
            "- 12-week plans are charged up front and renew automatically at the end of the 12 weeks unless you change or cancel before the renewal date.\n"
            "- Most prices are every 4 weeks with no prepay. Sexual Health is priced per pack and Women's HRT is billed every 12 weeks. Each program page lists the full plan options.\n"
            '- Questions about how the service works? <a href="how-it-works.html">How it works</a> and the <a href="faq.html">FAQ</a> answer most of them.',
        ]),
    ],
}


# Crunch co-brand, Dec 8 2026. The orange is F99919, read Dec 8 2026 from the style sheet of crunch.com itself. The name says yellow from the first guess.
CRUNCH_YELLOW = "#F99919"
CRUNCH_STYLE = f"""  <style>
    .topbar{{background:#111;color:{CRUNCH_YELLOW}}}
    .crunch-hero{{background:#111;color:#fff;border-bottom:8px solid {CRUNCH_YELLOW};padding:44px 0 44px}}
    .ch-pair{{display:flex;align-items:center;gap:20px;flex-wrap:wrap}}
    .ch-pair .cl{{width:132px;height:132px;border-radius:50%;box-shadow:0 0 0 3px #111,0 0 0 6px {CRUNCH_YELLOW}}}
    .ch-pair .x{{font-size:2rem;font-weight:600;color:{CRUNCH_YELLOW}}}
    .ch-pair .vl{{display:flex;align-items:center;gap:12px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:2rem;letter-spacing:-.02em;color:#fff}}
    .ch-pair .vl img{{width:48px;height:52px;filter:brightness(0) invert(1)}}
    .crunch-hero h1{{color:#fff;font-size:clamp(2.2rem,5.4vw,3.8rem);line-height:1.05;margin:30px 0 14px}}
    .crunch-hero h1 em{{font-style:normal;color:{CRUNCH_YELLOW}}}
    .crunch-hero .lede{{color:#E6E6E6;font-size:1.15rem;line-height:1.6;max-width:60ch;margin:0}}
    .crunch-hero .save{{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:1.5rem;line-height:1.25;color:{CRUNCH_YELLOW};margin:22px 0 0}}
    .crunch-hero .btn{{background:{CRUNCH_YELLOW};color:#111;border-color:{CRUNCH_YELLOW};margin-top:22px}}
    .crunch-hero .partner{{color:#C9C9C9;font-size:.98rem;margin:18px 0 0}}
    .art-body .tgrid .btn-primary,.art-body .tgrid a.btn{{background:{CRUNCH_YELLOW};color:#111;border-color:{CRUNCH_YELLOW}}}
    .art-body h2{{border-left:6px solid {CRUNCH_YELLOW};padding-left:12px}}
    @media (min-width:1000px){{.crunch-hero{{background:linear-gradient(90deg,#111 0,#111 40%,rgba(17,17,17,0) 62%),url(images/crunch-trio.webp) right -70px center/auto 100% no-repeat,#111}}.crunch-hero .lede{{max-width:46ch}}.crunch-hero .save{{max-width:520px}}}}
    @media (max-width:520px){{.ch-pair{{gap:12px}}.ch-pair .cl{{width:92px;height:92px}}.ch-pair .x{{font-size:1.4rem}}.ch-pair .vl{{font-size:1.25rem;gap:8px}}.ch-pair .vl img{{width:30px;height:33px}}}}
  </style>
"""
# Dec 8 2026, Dourado: brand the page so it is plainly the Crunch page; no member pill; the Crunch logo large; co-branded.
# Wording follows vc-reviewer Dec 8 2026: the saving is a prepay, and the prices are the same for everyone.
CRUNCH_HERO = """<section class="crunch-hero"><div class="container">
      <div class="ch-pair"><img class="cl" src="images/crunch-logo.png" width="132" height="132" alt="Crunch Fitness" /><span class="x" aria-hidden="true">&#215;</span><span class="vl"><img src="logo-mark.svg" width="48" height="52" alt="" />Velacore Health</span></div>
      <h1>Crunch members,<br /><em>meet Velacore Health.</em></h1>
      <p class="lede">{lede}</p>
      <p class="save">Save up to {save} when you prepay 12 weeks. Every price is below.</p>
      <a class="btn btn-primary" href="#crunch-programs">See programs and prices</a>
      <p class="partner">Velacore Health is a Crunch Fitness Perks partner. Crunch does not provide or endorse medical care. Prices are the same for everyone.</p>
    </div></section>"""


def cards(slugs):
    """The Pricing page card for each program, in the order given."""
    allc = bpg.price_cards()
    out = []
    for s in slugs:
        m = re.search(r'<article class="tcard"[^>]*id="price-' + re.escape(s) + r'">.*?</article>', allc, re.S)
        assert m, s
        out.append(m.group(0))
    return '<div class="tgrid pr-grid">' + "".join(out) + "</div>"


def main():
    html = bpg.page(PAGE)
    for key, slugs in (("glp", GLP), ("more", MORE)):
        tag = f"<p>{{{{cards:{key}}}}}</p>"
        assert tag in html, tag
        html = html.replace(tag, cards(slugs))
    old = "  <!-- No analytics on this page until Dourado makes the health-privacy call. -->\n"
    assert old in html
    html = html.replace(old, "")
    vp = '  <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n'
    assert vp in html
    html = html.replace(vp, vp + '  <meta name="robots" content="noindex" />\n'
                        "  <!-- Crunch landing page: Google Analytics counts Crunch visits, Dourado Dec 1 2026. Not in the menu or sitemap. -->\n"
                        + bp.GA + "\n", 1)
    head_end = "</head>"
    assert head_end in html
    html = html.replace(head_end, CRUNCH_STYLE + head_end, 1)  # after styles.css, so the Crunch colours win
    m = re.search(r'<p class="crumbs">.*?</p>\s*<h1>.*?</h1>\s*<p class="art-answer">(.*?)</p>', html, re.S)
    assert m, 'page top not found'
    html = html.replace(m.group(0), '', 1)
    saves = [int(x) for x in re.findall(r'Save \$(\d+) over 12 weeks', html)]  # read off the cards, so never typed
    hero = CRUNCH_HERO.format(lede=m.group(1), save=chr(36) + str(max(saves)))
    assert '<main>' in html
    html = html.replace('<main>', '<main>' + chr(10) + '    ' + hero, 1)
    h2 = '<h2>GLP-1 programs</h2>'
    assert h2 in html
    html = html.replace(h2, '<h2 id="crunch-programs">GLP-1 programs</h2>', 1)
    # No search snippets for a hidden page.
    html = re.sub(r'  <script type="application/ld\+json">.*?</script>\n', "", html)
    assert "$" not in str(PAGE), "a price is typed in the copy"
    (PUB / "crunch.html").write_text(html, encoding="utf-8")
    print("wrote public/crunch.html")


if __name__ == "__main__":
    main()

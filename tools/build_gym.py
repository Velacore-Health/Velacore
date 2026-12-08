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
            "- Most prices are every 4 weeks with no prepay. Sexual Health is priced per pack and Women's HRT is billed every 12 weeks. Each program page lists the full plan options.\n"
            '- Questions about how the service works? <a href="how-it-works.html">How it works</a> and the <a href="faq.html">FAQ</a> answer most of them.',
        ]),
    ],
}


# Crunch co-brand, Dec 8 2026. The orange is F99919, read Dec 8 2026 from the style sheet of crunch.com itself. The name says yellow from the first guess.
CRUNCH_YELLOW = "#F99919"
CRUNCH_STYLE = f"""  <style>
    .topbar{{background:#111;color:{CRUNCH_YELLOW}}}
    .crunch-band{{display:flex;align-items:center;gap:20px;background:#111;color:#fff;border-radius:16px;padding:20px 24px;margin:0 0 28px;border-bottom:6px solid {CRUNCH_YELLOW}}}
    .crunch-band img{{width:88px;height:88px;flex:none}}
    .crunch-band p{{margin:0}}
    .crunch-band b{{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:1.5rem;line-height:1.2;color:{CRUNCH_YELLOW}}}
    .crunch-band span{{display:block;font-size:1.05rem;line-height:1.4;color:#fff;margin-top:4px}}
    .art-body .tgrid .btn-primary,.art-body .tgrid a.btn{{background:{CRUNCH_YELLOW};color:#111;border-color:{CRUNCH_YELLOW}}}
    .art-body h2{{border-left:6px solid {CRUNCH_YELLOW};padding-left:12px}}
    @media (max-width:520px){{.crunch-band{{flex-direction:column;align-items:flex-start}}}}
  </style>
"""
CRUNCH_BAND = ('<div class="crunch-band"><img src="images/crunch-logo.png" width="88" height="88" alt="Crunch Fitness logo" />'
               '<p><b>For Crunch members</b><span>Velacore Health is a Crunch Fitness Perks partner. See how it works and what each program costs before you start.</span></p></div>')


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
    crumbs = '<p class="crumbs">'
    assert crumbs in html
    html = html.replace(crumbs, CRUNCH_BAND + "\n        " + crumbs, 1)
    # No search snippets for a hidden page.
    html = re.sub(r'  <script type="application/ld\+json">.*?</script>\n', "", html)
    assert "$" not in str(PAGE), "a price is typed in the copy"
    (PUB / "crunch.html").write_text(html, encoding="utf-8")
    print("wrote public/crunch.html")


if __name__ == "__main__":
    main()

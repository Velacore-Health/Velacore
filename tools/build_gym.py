"""Builds the hidden gym landing page, public/gym.html, where the Crunch gym screen QR code lands.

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
    "slug": "gym",
    "title": "Before You Start a GLP-1 Program",
    "meta": "How Velacore works, what each program costs every 4 weeks, and how to start online. An independent licensed clinician decides. Prescription required.",
    "h1": "What to know before you start",
    "lede": "You scanned the code at the gym. Here is how Velacore works, what each program costs, and how to begin. "
            "An independent licensed clinician decides whether a program is appropriate for you. Prescription required.",
    "sections": [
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
            "- Prices are every 4 weeks. Each program page lists the full plan options.\n"
            '- Questions about how the service works? <a href="how-it-works.html">How it works</a> and the <a href="faq.html">FAQ</a> answer most of them.',
        ]),
    ],
}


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
                        "  <!-- Gym landing page: Google Analytics counts gym visits, Dourado Dec 1 2026. Not in the menu or sitemap. -->\n"
                        + bp.GA + "\n", 1)
    # No search snippets for a hidden page.
    html = re.sub(r'  <script type="application/ld\+json">.*?</script>\n', "", html)
    assert "$" not in str(PAGE), "a price is typed in the copy"
    (PUB / "gym.html").write_text(html, encoding="utf-8")
    print("wrote public/gym.html")


if __name__ == "__main__":
    main()

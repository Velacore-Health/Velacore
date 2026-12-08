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
    "sections": [],
}


# Crunch co-brand, Dec 8 2026. The orange is F99919, read Dec 8 2026 from the style sheet of crunch.com itself. The name says yellow from the first guess.
CRUNCH_YELLOW = "#F99919"
O = CRUNCH_YELLOW
# Dec 8 2026, Dourado: not a centered article. A sales page laid out like Hims: wide, picture led, one idea per band,
# a button after every band. Everything below is the whole <main> of the page.
CRUNCH_STYLE = f"""  <style>
    .topbar{{background:#111;color:{O}}}
    .cx h2{{font-size:clamp(1.9rem,3.6vw,2.7rem);line-height:1.08;margin:0 0 10px}}
    .cx .btn-primary,.cx .btn-primary:active{{background:{O};color:#111;border-color:{O};box-shadow:none;text-decoration:none}}
    .cx .btn-primary:hover{{background:#FBAC46;border-color:#FBAC46;color:#111}}
    .cx .btn-line{{background:transparent;color:#fff;border-color:#fff}}
    .cx .btn-line:hover{{background:#fff;color:#111}}
    .cx a:focus-visible{{outline:3px solid {O};outline-offset:3px}}
    .cx-dark{{background:#111;color:#fff}}.cx-dark h2{{color:#fff}}.cx-dark em{{font-style:normal;color:{O}}}
    .cx-band{{padding:72px 0}}
    .cx-hero{{padding:28px 0 0;overflow:hidden}}
    .cx-hero .hero-grid{{display:grid;grid-template-columns:1fr;gap:8px}}
    .cx-pair{{display:flex;align-items:center;gap:14px}}
    .cx-pair .cl{{width:88px;height:88px;border-radius:50%;border:4px solid {O};background:#000;box-sizing:content-box;flex:none}}
    .cx-pair .x{{font-size:1.4rem;font-weight:600;color:{O}}}
    .cx-pair .vl{{display:flex;align-items:center;gap:8px;white-space:nowrap;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:1.2rem;letter-spacing:-.02em;color:#fff}}
    .cx-pair .vl img{{width:30px;height:33px;filter:brightness(0) invert(1)}}
    .cx-hero h1{{color:#fff;font-size:clamp(2.5rem,6vw,4.6rem);line-height:1;margin:26px 0 16px}}
    .cx-hero h1 em{{display:block}}
    .cx-hero .lede{{color:#E6E6E6;font-size:1.12rem;line-height:1.55;max-width:34rem;margin:0}}
    .cx-save{{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:clamp(1.5rem,2.6vw,2rem);line-height:1.15;color:{O};margin:22px 0 0}}
    .cx-save small{{display:block;font-family:inherit;font-weight:500;font-size:1rem;color:#E6E6E6;margin-top:6px;font-family:var(--body)}}
    .cx-cta{{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}}
    .cx-hero figure{{margin:8px -24px 0}}
    .cx-hero figure img{{display:block;width:100%;height:auto;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 14%,#000 82%,transparent 100%);mask-image:linear-gradient(180deg,transparent 0,#000 14%,#000 82%,transparent 100%)}}
    .cx-facts{{border-top:1px solid #333;padding-top:22px;padding-bottom:28px}}
    .cx-facts ul{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:14px 20px}}
    .cx-facts li{{font-weight:600;font-size:1rem;line-height:1.3;color:#fff;padding-left:14px;border-left:3px solid {O}}}
    .cx-pick ul{{list-style:none;margin:26px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:12px}}
    .cx-pick li:first-child{{grid-column:1 / -1}}
    .cx-pick a{{display:flex;flex-direction:column;height:100%;border-radius:20px;overflow:hidden;color:#fff;text-decoration:none;background:var(--c);transition:transform .25s}}
    .cx-pick a:hover{{transform:translateY(-4px)}}
    .cx-pick a:hover img{{transform:scale(1.04)}}
    .cx-pick span{{display:block;padding:18px 18px 0}}
    .cx-pick b{{display:block;font-family:var(--display);font-weight:600;font-size:1.45rem;line-height:1.08;letter-spacing:-.02em}}
    .cx-pick small{{display:block;font-size:.92rem;line-height:1.35;color:#fff;margin-top:6px}}
    .cx-pick img{{display:block;width:100%;flex:1;min-height:0;height:auto;aspect-ratio:3/4;object-fit:contain;object-position:50% 100%;transition:transform .35s}}
    .cx-pick li:first-child img{{aspect-ratio:4/3}}
    .cx-progs h2{{margin-top:56px;scroll-margin-top:90px}}.cx-progs h2:first-child{{margin-top:0}}
    .cx-progs .tgrid{{margin-top:22px}}
    .cx-progs .tgrid a.btn{{text-decoration:none}}
    .cx-progs .note{{color:var(--ink-soft);font-size:.95rem;margin:26px 0 0}}
    .cx-savings p{{color:#E6E6E6;font-size:1.1rem;line-height:1.6;max-width:44rem;margin:0 0 24px}}
    .cx-steps ol{{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:1fr;gap:26px;counter-reset:s}}
    .cx-steps li{{counter-increment:s;border-top:4px solid {O};padding-top:14px}}
    .cx-steps li::before{{content:counter(s);display:block;font-family:var(--display);font-weight:600;font-size:2.2rem;line-height:1;color:var(--ink)}}
    .cx-steps b{{display:block;font-family:var(--display);font-weight:600;font-size:1.3rem;margin:10px 0 6px}}
    .cx-steps p{{margin:0;color:var(--ink-soft);font-size:1.02rem;line-height:1.6}}
    .cx-steps .after{{margin:26px 0 0;color:var(--ink-soft);font-size:.98rem;max-width:48rem}}
    .cx-know .cols{{display:grid;grid-template-columns:1fr;gap:34px;margin-top:8px}}
    .cx-know ul{{margin:14px 0 0;padding-left:20px;list-style:disc}}.cx-band{{scroll-margin-top:70px}}.cx-know li{{margin-bottom:10px;color:var(--ink-soft);line-height:1.6}}
    .cx-know p{{color:var(--ink-soft);line-height:1.7;margin:14px 0 0}}
    .cx-know a{{color:var(--jade);text-decoration:underline;text-underline-offset:3px}}
    .cx-know .edu-note{{margin-top:34px}}
    .cx-end{{text-align:left}}.cx-end h2{{margin:22px 0 20px}}
    @media (min-width:700px){{
      .cx-facts ul{{grid-template-columns:repeat(4,1fr)}}
      .cx-pick ul{{grid-template-columns:1.25fr 1fr 1fr;gap:16px}}
      .cx-pick li:first-child{{grid-column:1;grid-row:1 / span 2}}
      .cx-pick li:first-child img{{aspect-ratio:auto}}
      .cx-pick li:first-child b{{font-size:2.2rem}}.cx-pick li:first-child small{{font-size:1.05rem}}
      .cx-pick li:not(:first-child) a{{flex-direction:row;align-items:stretch}}
      .cx-pick li:not(:first-child) span{{flex:1;padding:22px 0 22px 22px;align-self:center}}
      .cx-pick li:not(:first-child) a{{min-height:300px}}
      .cx-pick li:not(:first-child) img{{flex:none;width:56%;height:auto;aspect-ratio:auto;object-fit:contain;object-position:50% 50%;padding:14px 10px 14px 0;box-sizing:border-box}}
      .cx-steps ol{{grid-template-columns:repeat(3,1fr);gap:34px}}
      .cx-know .cols{{grid-template-columns:1.2fr 1fr;gap:64px}}
      .cx-band{{padding:96px 0}}
    }}
    @media (min-width:960px){{
      .cx-hero{{padding:44px 0 0}}
      .cx-hero .hero-grid{{grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);align-items:center;gap:16px}}
      .cx-hero h1{{font-size:clamp(2.9rem,4.3vw,3.7rem);white-space:nowrap}}
      .cx-pair .cl{{width:128px;height:128px;border-width:5px}}.cx-pair .vl{{font-size:1.9rem;gap:12px}}.cx-pair .vl img{{width:44px;height:48px}}.cx-pair .x{{font-size:2rem}}
      .cx-hero .txt{{padding:8px 0 52px}}
      .cx-hero figure{{margin:0}}
      .cx-hero figure{{margin:-30px -40px -10px -60px}}
      .cx-hero figure img{{-webkit-mask-image:radial-gradient(ellipse 50% 50% at 52% 48%,#000 62%,transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 52% 48%,#000 62%,transparent 100%)}}
    }}
    @media (prefers-reduced-motion:reduce){{.cx-pick a,.cx-pick img{{transition:none}}.cx-pick a:hover,.cx-pick a:hover img{{transform:none}}}}
  </style>
"""
PAIR = ('<div class="cx-pair"><img class="cl" src="images/crunch-logo.png" width="258" height="258" alt="Crunch Fitness" />'
        '<span class="x" aria-hidden="true">&#215;</span><span class="vl"><img src="logo-mark.svg" width="119" height="128" alt="" />Velacore Health</span></div>')
STEPS = [("Answer questions online", "Pick a program and complete a secure intake about your health, history and medications."),
         ("A clinician reviews it", "A physician or nurse practitioner licensed in your state reviews your intake and decides whether to prescribe."),
         ("A pharmacy prepares it", "If you are prescribed, a licensed compounding pharmacy prepares your medication and ships it to you.")]
# The refund, cancel and renewal lines are the refund policy's and the Pricing page's own words; vc-reviewer Dec 1 and Dec 8 2026.
KNOW = ["Prices are the same for everyone. Velacore Health is a Crunch Fitness Perks partner.",
        "Not prescribed? Your program payment is refunded in full.",
        "You may cancel at any time, for any reason, by messaging patient support. Cancellation stops future charges. Medication that has already shipped is not refunded.",
        "GLP-1 programs are for adults 18 to 74 to start. Each program page states who the program is for.",
        "12-week plans are charged up front and renew automatically at the end of the 12 weeks unless you change or cancel before the renewal date.",
        "Most prices are every 4 weeks with no prepay. Sexual Health is priced per pack and Women's HRT is billed every 12 weeks. Each program page lists the full plan options.",
        'Questions about how the service works? <a href="how-it-works.html">How it works</a> and the <a href="faq.html">FAQ</a> answer most of them.']
WHO = ("Velacore Health is a telehealth platform and a Crunch Fitness Perks partner. Crunch Fitness does not provide medical care or prescribe medication, "
       "and does not review or endorse any treatment. Your clinician is an independent licensed physician or nurse practitioner with no tie to Crunch.")


# The background colour of each tile-<group>-on.webp, read from the pictures Dec 8 2026.
TILE_BG = {"weight": "#89307C", "sexual": "#8F3059", "hair": "#AB4D1C", "hormone": "#1A74A4", "vitality": "#5A54BE"}


def card(slug, allc):
    m = re.search(r'<article class="tcard"[^>]*id="price-' + re.escape(slug) + r'">.*?</article>', allc, re.S)
    assert m, slug
    return m.group(0)


def groups():
    """The programs on this page, grouped the way the home page groups them: (key, name, [slugs])."""
    want = GLP + MORE
    out = []
    names = {g[0]: g[1] for g in bp.GOALS}
    for key in bp.GOAL_ORDER:
        slugs = [p["slug"] for p in bp.PROGRAMS if p["slug"] in want and bp.group_of(p) == names[key]]
        slugs.sort(key=want.index)
        if slugs:
            out.append((key, names[key], slugs))
    assert sorted(s for _, _, sl in out for s in sl) == sorted(want), "a program fell out of the groups"
    return out


def body():
    allc = bpg.price_cards()
    gs = groups()
    by = {p["slug"]: p for p in bp.PROGRAMS}
    progs = "".join(f'<h2 id="goal-{k}">{n}</h2><div class="tgrid pr-grid">' + "".join(card(s, allc) for s in sl) + "</div>" for k, n, sl in gs)
    save = chr(36) + str(max(int(x) for x in re.findall(r"Save \$(\d+) over 12 weeks", progs)))  # read off the cards, never typed
    # Dec 8 2026, Dourado: no label cut-outs, not cookie cutter. The whole product on its own colour, the words set on
    # the colour, the first group large. The colour is the picture's own background, so tile and picture are one piece.
    tiles = ""
    for k, n, sl in gs:
        assert (PUB / "images/products" / f"tile-{k}-on.webp").exists(), k
        tiles += (f'<li><a href="#goal-{k}" style="--c:{TILE_BG[k]}"><span><b>{n}</b><small>{", ".join(by[s]["name"] for s in sl).replace("L-C", "L&#8209;C")}</small></span>'
                  f'<img src="images/products/tile-{k}-on.webp" width="600" height="800" alt="" loading="lazy" /></a></li>')
    steps = "".join(f"<li><b>{a}</b><p>{b}</p></li>" for a, b in STEPS)
    know = "".join(f"<li>{x}</li>" for x in KNOW)
    return f"""<main class="cx">
    <section class="cx-dark cx-hero"><div class="container hero-grid">
      <div class="txt">{PAIR}
        <h1>Crunch members <em>meet Velacore Health</em></h1>
        <p class="lede">Pick a program, answer questions online, and an independent licensed clinician decides. Shipped to your door. Prescription required.</p>
        <p class="cx-save">Save up to {save} on a 3&#8209;month plan<small>The 3&#8209;month plan is 12 weeks, paid up front.</small></p>
        <div class="cx-cta"><a class="btn btn-primary" href="#crunch-programs">See programs and prices</a><a class="btn btn-line" href="#crunch-how">How it works</a></div>
      </div>
      <figure><img src="images/crunch-trio-hero.webp" width="1100" height="1072" alt="Illustration: three Velacore vials" fetchpriority="high" /></figure>
    </div>
    <div class="container cx-facts"><ul><li>Independent licensed clinicians</li><li>Shipped to your door</li><li>Cancel any time</li><li>Not prescribed? Refunded in full</li></ul></div>
    </section>
    <section class="cx-band cx-pick" id="crunch-programs"><div class="container">
      <h2>What are you here for</h2>
      <ul>{tiles}</ul>
    </div></section>
    <section class="cx-band cx-progs on-cream"><div class="container">
      {progs}
      <p class="note">Product images are illustrations. Your medication is prepared and labeled by a licensed pharmacy and may look different.</p>
    </div></section>
    <section class="cx-band cx-dark cx-savings"><div class="container">
      <h2>Save up to <em>{save}</em> on a 3&#8209;month plan</h2>
      <p>The 3&#8209;month plan is 12 weeks. Pay for it up front and each 4 weeks costs less. Every program card shows the exact amount. 12-week plans renew automatically unless you change or cancel before the renewal date.</p>
      <a class="btn btn-primary" href="#crunch-programs">Pick your program</a>
    </div></section>
    <section class="cx-band cx-steps" id="crunch-how"><div class="container">
      <h2>How it works</h2>
      <ol>{steps}</ol>
      <p class="after">Starting a visit is not a guarantee of treatment. Velacore is a telehealth platform and has no say in the clinician's decision.</p>
      <div class="cx-cta"><a class="btn btn-primary" href="#crunch-programs">See programs and prices</a></div>
    </div></section>
    <section class="cx-band cx-know on-cream"><div class="container">
      <div class="cols"><div><h2>Good to know</h2><ul>{know}</ul></div>
      <div><h2>Who we are</h2><p>{WHO}</p></div></div>
      <p class="edu-note">Prescription required. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. Whether any treatment is appropriate for you is decided solely by a licensed clinician.</p>
    </div></section>
    <section class="cx-band cx-dark cx-end"><div class="container">
      {PAIR}
      <h2>Your Crunch, <em>your program</em></h2>
      <a class="btn btn-primary" href="#crunch-programs">See programs and prices</a>
    </div></section>
  </main>"""


def main():
    html = bpg.page(PAGE)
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
    a, b = html.index("<main>"), html.index("</main>") + len("</main>")
    html = html[:a] + body() + html[b:]
    # No search snippets for a hidden page.
    html = re.sub(r'  <script type="application/ld\+json">.*?</script>\n', "", html)
    assert "$" not in str(PAGE) + str(KNOW) + str(STEPS) + WHO, "a price is typed in the copy"
    assert html.count("<h1") == 1
    (PUB / "crunch.html").write_text(html, encoding="utf-8")
    print("wrote public/crunch.html")


if __name__ == "__main__":
    main()

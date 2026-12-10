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
    .cx-save small{{display:block;font-weight:500;font-size:1rem;line-height:1.45;color:#E6E6E6;margin-top:8px;font-family:var(--body)}}
    .cx-cta{{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}}
    .cx-hero figure{{margin:8px -24px 0}}
    .cx-hero figure img{{display:block;width:100%;height:auto;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 14%,#000 82%,transparent 100%);mask-image:linear-gradient(180deg,transparent 0,#000 14%,#000 82%,transparent 100%)}}
    .cx-facts{{border-top:1px solid #333;padding-top:22px;padding-bottom:28px}}
    .cx-facts ul{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:14px 20px}}
    .cx-facts li{{font-weight:600;font-size:1rem;line-height:1.3;color:#fff;padding-left:14px;border-left:3px solid {O}}}
    .cx-pick ul{{list-style:none;margin:26px 0 0;padding:0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}}
    .cx-pick li:first-child{{grid-column:1 / -1}}
    .cx-pick a{{display:flex;flex-direction:column;height:100%;border-radius:20px;overflow:hidden;color:#fff;text-decoration:none;background:var(--c);transition:transform .25s}}
    .cx-pick a:hover{{transform:translateY(-4px)}}
    .cx-pick a:hover img{{transform:scale(1.04)}}
    .cx-pick span{{display:block;padding:18px 18px 0}}
    .cx-pick b{{display:block;font-family:var(--display);font-weight:600;font-size:1.45rem;line-height:1.08;letter-spacing:-.02em}}
    .cx-pick small{{display:block;font-size:.92rem;line-height:1.35;color:#fff;margin-top:6px}}
    .cx-pick img{{display:block;width:100%;flex:1;min-height:0;height:auto;aspect-ratio:3/4;object-fit:contain;object-position:50% 100%;transition:transform .35s}}
    .cx-pick li:first-child a{{position:relative;aspect-ratio:4/5}}
    .cx-pick li:first-child span{{position:relative;z-index:1}}
    .cx-pick li.wide{{grid-column:1 / -1}}
    .cx-pick li.wide a{{position:relative;display:block;height:auto;aspect-ratio:16/9}}
    .cx-pick li.wide span{{position:relative;z-index:1;padding:18px;max-width:48%}}
    .cx-pick li.wide b{{font-size:1.3rem;white-space:nowrap}}
    .cx-pick li.wide img{{position:absolute;top:0;right:0;left:auto;width:auto;height:100%;aspect-ratio:1080/800;object-fit:cover;-webkit-mask-image:linear-gradient(to right,transparent,#000 22%);mask-image:linear-gradient(to right,transparent,#000 22%)}}
    .cx-pick li:first-child img{{position:absolute;inset:0;width:100%;height:100%;aspect-ratio:auto;object-fit:cover;object-position:50% 100%}}
    .cx-progs .lead{{color:var(--ink-soft);font-size:1.08rem;margin:0}}
    .cx-progs .tabs{{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:20px 0 6px}}
    .cx-progs .tabs button{{display:flex;flex-direction:column;justify-content:center;align-items:flex-start;text-align:left;min-height:68px;padding:12px 16px;background:radial-gradient(130% 150% at 100% 0,color-mix(in srgb,var(--c) 20%,#fff) 0,#fff 58%);border:1.5px solid color-mix(in srgb,var(--c) 55%,#fff);border-radius:16px;box-shadow:0 10px 24px -14px color-mix(in srgb,var(--c) 70%,transparent),0 1px 2px rgba(0,0,0,.05);font:600 1.08rem/1.15 var(--display);letter-spacing:-.01em;color:var(--c);cursor:pointer;transition:transform .2s,box-shadow .2s}}
    .cx-progs .tabs button small{{display:block;font:500 .86rem/1.3 var(--body);letter-spacing:0;color:var(--ink-soft);margin-top:4px}}
    .cx-progs .tabs button:last-child:nth-child(odd){{grid-column:1 / -1}}
    .cx-progs .tabs button:hover{{transform:translateY(-2px);box-shadow:0 16px 30px -14px color-mix(in srgb,var(--c) 85%,transparent),0 1px 2px rgba(0,0,0,.05)}}
    .cx-progs .tabs button[aria-selected="true"]{{background:radial-gradient(120% 150% at 100% 0,color-mix(in srgb,var(--c) 62%,#fff) 0,var(--c) 52%,color-mix(in srgb,var(--c) 84%,#000) 100%);border-color:var(--c);color:#fff;box-shadow:0 18px 34px -14px color-mix(in srgb,var(--c) 90%,transparent),0 0 0 4px color-mix(in srgb,var(--c) 18%,transparent)}}
    .cx-progs .tabs button[aria-selected="true"] small{{color:#fff}}
    .cx-progs .tabs button:focus-visible{{outline:3px solid {O};outline-offset:3px}}
    .cx-progs:not(.js) .tabs{{display:none}}
    .cx-progs.js .cx-panel>h3{{display:none}}
    .cx-panel>h3{{font-size:1.5rem;margin:34px 0 0}}
    .cx-panel{{scroll-margin-top:90px}}
    .cx-row{{display:grid;grid-template-columns:72px 1fr;gap:6px 16px;align-items:center;padding:20px 0;border-bottom:1px solid var(--line-strong)}}
    .cx-row .pic{{grid-row:span 2;align-self:start;width:72px;height:96px;border-radius:12px;background:#fff;display:grid;place-items:center;overflow:hidden}}
    .cx-row .pic img{{max-width:60px;max-height:84px;width:auto;height:auto;display:block}}
    .cx-row h3{{font-size:1.3rem;line-height:1.15;margin:0}}
    .cx-row .mech{{margin:3px 0 0;color:var(--ink-soft);font-size:.95rem;line-height:1.4}}
    .cx-row .tcard-price{{display:block;font-size:1.35rem}}
    .cx-row .tcard-price small{{display:inline;font-size:.9rem;margin-left:4px}}
    .cx-row .plan{{margin:3px 0 0;color:var(--ink-soft);font-size:.88rem;line-height:1.4}}
    .cx-row .go{{grid-column:1 / -1;display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin-top:6px}}
    .cx-row .go .btn{{flex:1 1 auto;justify-content:center;text-decoration:none;white-space:nowrap}}
    .cx-row .go .fine{{flex:1 0 100%;order:3;font-size:.8rem;line-height:1.35;color:var(--ink);margin:2px 0 0}}
.cx-row .go .more{{display:inline-flex;align-items:center;min-height:44px;flex:none;color:var(--ink);font-weight:600;font-size:.86rem;white-space:nowrap;text-decoration:underline;text-underline-offset:3px}}
    .cx-progs .note{{color:var(--ink-soft);font-size:.92rem;margin:22px 0 0}}
    .cx-savings p{{color:#E6E6E6;font-size:1.1rem;line-height:1.6;max-width:44rem;margin:0 0 24px}}
    .cx-pick .lead{{color:var(--ink-soft);font-size:1.08rem;margin:8px 0 0}}
    .cx-pick .off{{display:inline-block;margin-top:10px;padding:5px 10px;border-radius:999px;background:#fff;color:var(--c);font-style:normal;font-weight:700;font-size:.82rem;line-height:1.2;white-space:nowrap}}
    @media (max-width:699px){{.cx-pick li:not(:first-child):not(.wide) img{{position:relative;left:6%}}}}
    @media (max-width:359px){{.cx-pick li:not(:first-child):not(.wide) span{{padding:16px 10px 0}}.cx-pick .off{{font-size:.74rem;padding:4px 8px}}}}
    .cx-row .cx-off{{display:inline-block;margin:6px 0 2px;padding:5px 11px;border-radius:999px;background:{O};color:#111;font-weight:700;font-size:.86rem;line-height:1.2;white-space:nowrap}}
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
      .cx-facts ul{{grid-template-columns:repeat(4,auto);justify-content:space-between}}
      .cx-row{{grid-template-columns:84px minmax(0,1.1fr) minmax(0,1.3fr) auto;gap:0 26px;padding:18px 0}}
      .cx-row .pic{{grid-row:auto;width:84px}}
      .cx-row .go{{grid-column:auto;flex-direction:column;align-items:stretch;gap:0;margin:0;min-width:190px}}
      .cx-row .go .btn{{flex:none}}.cx-row .go .more{{justify-content:center}}
      .cx-progs .tabs{{grid-template-columns:repeat(var(--n),1fr);gap:12px;margin:24px 0 10px}}
      .cx-progs .tabs button{{min-height:84px;font-size:1.18rem;padding:14px 18px}}
      .cx-progs .tabs button:last-child:nth-child(odd){{grid-column:auto}}
      .cx-pick ul{{grid-template-columns:1.25fr 1fr 1fr;gap:16px}}
      .cx-pick li:first-child{{grid-column:1;grid-row:1 / span 2}}
      .cx-pick li:first-child a{{aspect-ratio:auto}}
      .cx-pick li:first-child b{{font-size:2.2rem}}.cx-pick li:first-child small{{font-size:1.05rem}}
      .cx-pick li:not(:first-child) a{{flex-direction:row;align-items:stretch}}
      .cx-pick li:not(:first-child) span{{flex:1;padding:22px 0 22px 22px;align-self:center}}
      .cx-pick li:not(:first-child) a{{min-height:300px}}
      .cx-pick li.wide a{{display:flex;flex-direction:row;align-items:center;min-height:0;height:360px;aspect-ratio:auto}}
      .cx-pick li.wide span{{flex:1;max-width:none;padding:0 0 0 32px}}
      .cx-pick li.wide b{{font-size:2.2rem}}.cx-pick li.wide small{{font-size:1.05rem}}
      .cx-pick li.wide img{{right:24px;padding:0}}
      .cx-pick li:not(:first-child):not(.wide) img{{flex:none;width:56%;height:auto;aspect-ratio:auto;object-fit:contain;object-position:50% 50%;padding:14px 10px 14px 0;box-sizing:border-box}}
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
    @media (prefers-reduced-motion:reduce){{.cx-progs .tabs button{{transition:none}}.cx-progs .tabs button:hover{{transform:none}}.cx-pick a,.cx-pick img{{transition:none}}.cx-pick a:hover,.cx-pick a:hover img{{transform:none}}}}
  </style>
"""
PAIR = ('<div class="cx-pair"><img class="cl" src="images/crunch-logo.png" width="258" height="258" alt="Crunch Fitness" />'
        '<span class="x" aria-hidden="true">&#215;</span><span class="vl"><img src="logo-mark.svg" width="119" height="128" alt="" />Velacore Health</span></div>')
STEPS = [("Answer questions online", "Pick a program and complete a secure intake about your health, history and medications."),
         ("A clinician reviews it", "A physician or nurse practitioner licensed in your state reviews your intake and decides whether to prescribe."),
         ("A pharmacy prepares it", "If you are prescribed, a licensed compounding pharmacy prepares your medication and ships it to you.")]
# The refund, cancel and renewal lines are the refund policy's and the Pricing page's own words; vc-reviewer Dec 1 and Dec 8 2026.
KNOW = ["Prices are the same for everyone. Velacore Health is a Crunch Fitness Perks partner.",
        "If the clinician declines for a medical reason, your program payment is refunded in full.",
        "You may cancel at any time, for any reason, by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel.",
        "GLP-1 programs are for adults 18 to 74 to start. Each program page states who the program is for.",
        "3-month plans are charged up front and renew automatically at the end of the 12 weeks unless you change or cancel at least 72 hours before the renewal date.",
        "Most prices are every 4 weeks with no prepay. Sexual Health is priced per pack and Women's HRT is billed every 12 weeks. Each program page lists the full plan options.",
        'Questions about how the service works? <a href="how-it-works.html">How it works</a> and the <a href="faq.html">FAQ</a> answer most of them.']
WHO = ("Velacore Health is a telehealth platform and a Crunch Fitness Perks partner. Crunch Fitness does not provide medical care or prescribe medication, "
       "and does not review or endorse any treatment. Your clinician is an independent licensed physician or nurse practitioner with no tie to Crunch.")


# The background colour of each tile-<group>-on.webp, read from the pictures Dec 8 2026.
TILE_BG = {"weight": "#8A2B7B", "sexual": "#8F3059", "hair": "#AB4D1C", "hormone": "#1A74A4", "vitality": "#5A54BE", "needle": "#127A85"}


def card(slug, allc):
    m = re.search(r'<article class="tcard"[^>]*id="price-' + re.escape(slug) + r'">.*?</article>', allc, re.S)
    assert m, slug
    return m.group(0)


def row(slug, allc):
    """One program as a compact row, every word and price cut out of its Pricing page card, so nothing is typed twice."""
    c = card(slug, allc)
    pic = {"form-microdosing": "microdosing-oral"}.get(slug, slug.replace("form-", ""))
    g = lambda pat: (re.search(pat, c, re.S) or [None, ""])[1]
    name, mech, price, plan = g(r"<h3>(.*?)</h3>"), g(r'<p class="tcard-mech">(.*?)</p>'), g(r'<span class="tcard-price">(.*?)</span><span class="tcard-rx">'), g(r'<p class="tcard-plan">(.*?)</p>')
    more = re.search(r'<a class="tcard-link" href="([^"]+)">(.*?)</a>', c)
    # Dec 8 2026, Dourado chose Start your free visit here. Dec 10 2026: back to Start visit, per the Dec 8 vc-reviewer rule to pull it
    # if the terms differ. OpenLoop's Feb 2026 policy refunds in full only for a medical reason, so free said more than the terms.
    # Restore only if OpenLoop confirms in writing that every case where the clinician does not prescribe is refunded in full.
    btn = re.search(r'<a href="[^"]+" class="btn btn-primary btn-block btn-sm"[^>]*>.*?</a>', c)
    assert name and mech and price and more and btn, slug
    # vc-reviewer Dec 8 2026: free needs its condition beside the button. Labs for Women's HRT are paid by the patient.
    free = ('<small class="fine">No separate visit fee. The program price applies' + (", and labs are extra" if "hrt" in slug else "") + ". Refunded in full if not medically eligible.</small>") if ">Start visit<" in btn.group(0) else ""
    assert (PUB / "images/products" / f"card-{pic}.webp").exists(), slug
    # Dec 9 2026, Dourado: the saving has to show where the member is choosing, not in a band further down. The figure is
    # read off the plan sentence, never typed, and moves out of the sentence into a badge under the price.
    sv = re.search(r" Save \$(\d+) over 12 weeks\.", plan)
    off = ""
    if sv:
        SAVES[slug] = int(sv.group(1))
        plan = plan.replace(sv.group(0), "")
        # vc-reviewer Dec 9 2026: the saving sentence was the only place the row said 12 weeks, and COMPLIANCE.md keeps
        # the plan length in every plan row. It goes back in the way the Hair rows already say it.
        assert plan.startswith("3-month plan " + chr(36)), slug
        plan = plan.replace("3-month plan " + chr(36), "3-month plan, 12 weeks, " + chr(36), 1)
        assert "12 weeks" in plan, slug
        off = f'<span class="cx-off">3-month plan saves {chr(36)}{sv.group(1)}</span>'
    w, h = re.search(r'card-' + re.escape(pic) + r'\.webp" width="(\d+)" height="(\d+)"', PANEL_SRC).groups() if re.search(r'card-' + re.escape(pic) + r'\.webp" width="(\d+)" height="(\d+)"', PANEL_SRC) else ("160", "400")
    return (f'<article class="cx-row" id="price-{slug}"><div class="pic"><img src="images/products/card-{pic}.webp" width="{w}" height="{h}" alt="" loading="lazy" /></div>'
            f'<div><h3>{name}</h3><p class="mech">{mech}</p></div>'
            f'<div><span class="tcard-price">{price}</span>{off}' + (f'<p class="plan">{plan}</p>' if plan else "") + "</div>"
            f'<div class="go">{btn.group(0).replace(" btn-block", "")}{free}<a class="more" href="{more.group(1)}">{more.group(2)}</a></div></article>')


PANEL_SRC = ""
SAVES = {}  # slug -> dollars saved over 12 weeks on the 3-month plan, filled by row()
TABS_JS = """<script>(function(){var w=document.querySelector('.cx-progs');if(!w)return;w.classList.add('js');var tabs=[].slice.call(w.querySelectorAll('[role=tab]')),panels=[].slice.call(w.querySelectorAll('.cx-panel'));var calm=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;function show(k,go){tabs.forEach(function(t){var on=t.getAttribute('data-k')===k;t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;if(on&&t.scrollIntoView&&go)t.scrollIntoView({block:'nearest',inline:'center'})});panels.forEach(function(p){p.hidden=p.getAttribute('data-k')!==k});if(go)w.scrollIntoView({behavior:calm?'auto':'smooth',block:'start'})}tabs.forEach(function(t){t.addEventListener('click',function(){show(t.getAttribute('data-k'))})});[].slice.call(document.querySelectorAll('a[href^="#goal-"]')).forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();show(a.getAttribute('href').slice(6),true)})});var h=location.hash;if(h.indexOf('#goal-')===0)show(h.slice(6),true);else if(h.indexOf('#price-')===0){var el=document.getElementById(h.slice(1));show(el?el.parentNode.getAttribute('data-k'):tabs[0].getAttribute('data-k'))}else show(tabs[0].getAttribute('data-k'))})();</script>"""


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
    # Dec 8 2026, Dourado: "im not seeing the needle free options". The four needle-free forms get their own tile and
    # their own group, cut from the Pricing page's form cards. They are forms of programs already counted above.
    NEEDLE = ("needle", "Needle-free", ["form-semaglutide-oral", "form-nad-nasal", "form-nad-oral", "form-microdosing"])
    n_progs, n_groups = sum(len(sl) for _, _, sl in gs), len(gs)
    gs = gs + [NEEDLE]
    # Dec 8 2026, Dourado: the stacked cards ran too long. One band, the groups as tabs, each program a compact row.
    # With scripts off every group shows, each under its name.
    global PANEL_SRC
    PANEL_SRC = (PUB / "index.html").read_text(encoding="utf-8")
    tabs = "".join(f'<button type="button" role="tab" data-k="{k}" style="--c:{TILE_BG[k]}" aria-controls="goal-{k}" aria-selected="false">{n}<small>{len(sl)} {"option" if k == "needle" else "program"}{"s" if len(sl) > 1 else ""}</small></button>' for k, n, sl in gs)
    progs = (f'<div class="tabs" role="tablist" aria-label="Program groups" style="--n:{len(gs)}">{tabs}</div>'
             + "".join(f'<div class="cx-panel" id="goal-{k}" data-k="{k}" role="tabpanel"><h3>{n}</h3>' + "".join(row(s, allc) for s in sl) + "</div>" for k, n, sl in gs))
    top = max(SAVES.values())
    save = chr(36) + str(top)  # read off the cards, never typed
    # Dec 9 2026, Dourado: say which programs earn the top figure right beside the claim. Forms of a program are skipped.
    top_names = [by[sl]["name"] for _, _, sls in gs for sl in sls if sl in by and SAVES.get(sl) == top]
    assert top_names, "no program earns the top saving"
    save_who = f"{save} on " + (" and ".join(top_names) if len(top_names) < 3 else ", ".join(top_names[:-1]) + " and " + top_names[-1]) + ". Other savings are shown beside the price."
    # Dec 8 2026, Dourado: no label cut-outs, not cookie cutter. The whole product on its own colour, the words set on
    # the colour, the first group large. The colour is the picture's own background, so tile and picture are one piece.
    tiles = ""
    for k, n, sl in gs:
        # The Weight tile is Dourado's own Gemini picture of two filled vials, Dec 8 2026; it fills the whole tile.
        src, w, h, bg = ("images/crunch-weight-duo.webp", 900, 1200, "#8A2B7B") if k == "weight" else (f"images/products/tile-{'needlefree' if k == 'needle' else k}-on.webp", 600, 800, TILE_BG[k])  # the colours also colour the group buttons below
        assert (PUB / src).exists(), src
        if k == "needle":
            src, w, h = "images/crunch-needlefree-group.webp", 1080, 800  # Dourado's Gemini group shot on the teal, Dec 8 2026
        amts = [SAVES[x] for x in sl if x in SAVES]
        chip = (f'<i class="off">Save {"up to " if len(set(amts)) > 1 or len(amts) < len(sl) else ""}{chr(36)}{max(amts)}</i>') if amts else ""
        small = "Oral and nasal forms" if k == "needle" else ", ".join(by[s]["name"] for s in sl).replace("L-C", "L&#8209;C")
        tiles += (f'<li{" class=wide" if k == "needle" else ""}><a href="#goal-{k}" style="--c:{bg}"><span><b>{n.replace("Needle-free", "Needle&#8209;free") if k == "needle" else n}</b><small>{small}</small>{chip}</span>'
                  f'<img src="{src}" width="{w}" height="{h}" alt="" loading="lazy" /></a></li>')
    steps = "".join(f"<li><b>{a}</b><p>{b}</p></li>" for a, b in STEPS)
    know = "".join(f"<li>{x}</li>" for x in KNOW)
    return f"""<main class="cx">
    <section class="cx-dark cx-hero"><div class="container hero-grid">
      <div class="txt">{PAIR}
        <h1>Crunch members <em>meet Velacore Health</em></h1>
        <p class="lede">Pick a program, answer questions online, and an independent licensed clinician decides. Shipped to your door. Prescription required.</p>
        <p class="cx-save">Save up to {save} on a 3&#8209;month plan<small>{save_who}</small></p>
        <div class="cx-cta"><a class="btn btn-primary" href="#crunch-programs">See programs and prices</a><a class="btn btn-line" href="#crunch-how">How it works</a></div>
      </div>
      <figure><img src="images/crunch-trio-hero.webp" width="1100" height="1072" alt="Illustration: three Velacore vials" fetchpriority="high" /></figure>
    </div>
    <div class="container cx-facts"><ul><li>Independent licensed clinicians</li><li>Shipped to your door</li><li>Cancel any time</li><li>Refund if clinician declines medically</li></ul></div>
    </section>
    <section class="cx-band cx-pick" id="crunch-programs"><div class="container">
      <h2>What are you here for</h2>
      <p class="lead">Savings shown are for the 3&#8209;month plan.</p>
      <ul>{tiles}</ul>
    </div></section>
    <section class="cx-band cx-progs on-cream" id="crunch-prices"><div class="container">
      <h2>Programs and prices</h2>
      <p class="lead">{n_progs} programs in {n_groups} groups, plus needle-free options. Pick a group to see its programs.</p>
      {progs}
      <p class="note">Product images are illustrations. Your medication is prepared and labeled by a licensed pharmacy and may look different.</p>
    </div></section>
    <section class="cx-band cx-dark cx-savings"><div class="container">
      <h2>Save up to <em>{save}</em> on a 3&#8209;month plan</h2>
      <p>The 3&#8209;month plan is 12 weeks. Pay for it up front and each 4 weeks costs less. The exact saving is shown beside the price. 3&#8209;month plans renew automatically unless you change or cancel at least 72 hours before the renewal date.</p>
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
  </main>
  """ + TABS_JS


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

"""Puts the slide-in menu and the Treatments dropdown on the hand-written pages. Generated pages get it from their builders.
Run from the repo root after any change to side_panel in build_programs.py:  python -I tools/inject_panel.py
"""
import importlib.util, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("bp", ROOT / "tools" / "build_programs.py")
bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec = importlib.util.spec_from_file_location("launch_swaps", ROOT / "tools" / "launch_swaps.py")
ls = importlib.util.module_from_spec(spec); spec.loader.exec_module(ls)
PAGES = ["index.html", "learn.html", "faq.html", "terms.html", "privacy.html", "telehealth-consent.html", "refund-policy.html"]
TOGGLE = re.compile(r'<button class="nav-toggle" id="navToggle"[^>]*>\s*(?:<span></span>\s*)+</button>')
for name in PAGES:
    f = ROOT / "public" / name; s = f.read_text(encoding="utf-8")
    s = TOGGLE.sub(bp.MENU_BUTTON, s, count=1)
    # Nov 30 2026: the Treatments dropdown too, so a change to mega_menu reaches the hand-written pages
    s, megas = re.subn(r'<div class="nav-item has-mega">.*?</div></div></div>', lambda m: bp.mega_menu(""), s, count=1, flags=re.S)
    panel = bp.side_panel("")
    if "<!-- panel:start -->" in s:
        s = re.sub(r"<!-- panel:start -->.*?<!-- panel:end -->", lambda m: panel, s, count=1, flags=re.S)
    else:
        j = s.index("  </header>") + len("  </header>")
        s = s[:j] + "\n  " + panel + s[j:]
    if name == "index.html":
        # The home program cards are hand-written, but their prices come from the program data, Nov 19 2026.
        slugs = {p["slug"]: p for p in bp.PROGRAMS if any(x["id"] == "monthly" for x in p["plans"])}
        def card(m):
            block = m.group(0)
            st = re.search(r'data-start="([a-z-]+)"', block)
            if not st or st.group(1) not in slugs:
                return block
            new, n = re.subn(r'<span class="tcard-price">.*?</small></span>', lambda _: bp.tcard_price(slugs[st.group(1)]), block, count=1, flags=re.S)
            assert n == 1, st.group(1)
            # Nov 20 2026: the 12-week line under the price comes from the same data; any words after it stay as written.
            new, n = re.subn(r"(?:12-week|3-month) plan \$\d+(?:/mo| per 4 weeks), \$\d+ up front\.(?: Save \$\d+ over 12 weeks\.)?(?: Renews unless cancelled (?:at least 72 hours )?before the renewal date\.)?(?: Oral form \$\d+(?:/mo| every 4 weeks)\.)?", lambda _: bp.week12_line(slugs[st.group(1)]), new, count=1)
            assert n == 1, (st.group(1), "12-week line")
            return new
        # Dec 1 2026: the goal cards of the one chooser, a card per group in bp.GOALS, and a card for each launched draft.
        goals = [(g, n) for g, n, _ in bp.GOALS]
        cols = len(goals) + 1 if len(goals) < 4 else -(-(len(goals) + 1) // 2)
        # Dec 1 2026, Dourado, the Hims order: the first goal and the needle-free tile are the two large tiles, the rest
        # sit in a row under them. Each goal tile carries its program names, shown on the large tile.
        # Later that day: a tile with its own pair of pictures from tools/make_tile_shots.py shows them, the product on
        # white and the same product on the hover colour, faded one to the other, so nothing is cut out. A tile without
        # a pair keeps its cut-out.
        def tile_pic(key, cutout):
            base = ROOT / "public" / "images" / "products"
            if (base / f"tile-{key}.webp").exists() and (base / f"tile-{key}-on.webp").exists():
                return (f'<span class="cat-shot"><img src="images/products/tile-{key}.webp" width="600" height="800" alt="" loading="eager" />'
                        f'<img class="cat-shot-on" src="images/products/tile-{key}-on.webp" width="600" height="800" alt="" loading="eager" /></span>')
            return bp.card_img(cutout, "")
        tiles = [f'<button type="button" class="cat" data-filter="{g}" aria-pressed="false" aria-controls="tgrid"><span>{n}<small>{names}</small></span>{tile_pic(g, bp.GOAL_THUMB[g])}</button>'
                 for g, n, names in bp.GOALS]
        tiles.insert(1, f'<a class="cat cat-link" href="#noneedle"><span>Needle‑free options<small>Oral and nasal forms</small></span>{tile_pic("needlefree", "semaglutide-oral")}</a>')
        cats = "".join(tiles)
        anchors = "".join(f'<span id="goals-{g}"></span>' for g, n in goals)
        cats = (f'<!-- cats:start -->{anchors}\n        <div class="cats" role="group" aria-label="Choose a goal" style="--n:{cols}">{cats}</div>\n'
                f'        <p class="cats-all"><button type="button" class="filter is-active" data-filter="all" aria-pressed="true" aria-controls="tgrid">Show all programs</button></p>\n        <!-- cats:end -->')
        s, n = re.subn(r"<!-- cats:start -->.*?<!-- cats:end -->", lambda m: cats, s, count=1, flags=re.S); assert n == 1, "goal cards"
        def draft_card(p):
            sq = ROOT / "public" / "images" / "products" / "sq" / f'{p["slug"]}-1200.webp'
            if sq.exists():
                media = f'<img class="tcard-photo" src="images/products/sq/{p["slug"]}-1200.webp" width="1200" height="1200" alt="Illustration: {p["name"]}" loading="lazy" />'
            elif (ROOT / "public" / "images" / p["image"]).exists():
                wi, he = bp.img_size(p["image"])
                media = f'<img class="tcard-photo" src="images/{p["image"]}" width="{wi}" height="{he}" alt="Illustration: {p["name"]}" loading="lazy" />'
            else:
                media = '<img class="brand-tile" src="logo-mark.svg" alt="" width="119" height="128" loading="lazy" />'
            if any(x["id"] == "monthly" for x in p["plans"]):
                price, plan = bp.tcard_price(p), bp.week12_line(p)
            else:
                line = bp.price_line(p); big, small = line.split(", ", 1) if ", billed " in line else (line, "")
                price, plan = f'<span class="tcard-price">{big} <small>{small}</small></span>', ""
            return (f'<article class="tcard" data-cat="{bp.goal_key(bp.group_of(p))}"><div class="tcard-media"><span class="tcard-cat">{p["cat"]}</span>{media}</div>'
                    f'<div class="tcard-body"><h3>{p["name"]}</h3><p class="tcard-mech">{p["chips"][1]}. {p["chips"][2]}.</p>'
                    f'<div class="tcard-meta">{price}<span class="tcard-rx">Rx only</span></div>'
                    + (f'<p class="tcard-plan">{plan}</p>' if plan else "") +
                    f'<a class="tcard-link" href="programs/{p["slug"]}.html">Learn more about this program</a>'
                    f'<a href="start/{p["slug"]}.html" class="btn btn-primary btn-block btn-sm" data-start="{p["slug"]}">Choose your plan</a></div></article>')
        dc = "<!-- draftcards:start -->" + "".join(draft_card(p) for p in bp.LIVE_DRAFTS) + "<!-- draftcards:end -->"
        s, n = re.subn(r"<!-- draftcards:start -->.*?<!-- draftcards:end -->", lambda m: dc, s, count=1, flags=re.S); assert n == 1, "draft cards"
        drafts = [d["slug"] for d in bp.LIVE_DRAFTS]
        def card(m, _card=card):
            return m.group(0) if any(f'data-start="{x}"' in m.group(0) for x in drafts) else _card(m)
        s, cards = re.subn(r'<article class="tcard".*?</article>', card, s, flags=re.S)
        print("home cards checked:", cards)
        # The Tired of needles tiles carry a short monthly price line too, from the same source.
        def tile(m):
            li = m.group(0)
            h = re.search(r'href="programs/([a-z-]+)\.html', li)
            if not h or h.group(1) not in slugs:
                return li
            # An oral tile is priced by its form, not by the program it links to: its whole line is the program's Oral form line.
            if "data-oral" in li[:40]:
                line = next(f[2] for f in slugs[h.group(1)]["forms"] if f[0] == "Oral")
                new, n = re.subn(r"(<b>[^<]+</b><p>)[^<]*(</p>)", lambda m: m.group(1) + line + m.group(2), li, count=1)
                assert n == 1, "oral tile line"
                return new
            then = bp.monthly_price(slugs[h.group(1)])
            return re.sub(r'(?:<s class="was">.*?</s> )?\$\d+ (?:first month(?:, then \$\d+/mo)?|a month|every 4 weeks)\.',
                          lambda _: f"{then} {bp.PERIOD}.", li, count=1)
        s, tiles = re.subn(r'<li[^>]*><a href="programs/[^"]+"><img [^>]*>.*?</li>', tile, s, flags=re.S)
        print("needle-free tiles checked:", tiles)
        # The hero price line, Nov 20 2026: it sits in the weight band, so it is the lowest month to month price among the
        # weight programs only, per vc-reviewer, from the same source.
        low = min(int(bp.monthly_price(q).lstrip("$")) for q in slugs.values() if q["cat"].startswith("Weight"))
        s, n = re.subn(r'<p class="hero-price">.*?</p>', f'<p class="hero-price">From ${low} {bp.PERIOD}. Shipping included.</p>', s, count=1, flags=re.S)
        assert n <= 1, "hero price line"  # Dec 1 2026: the weight band that carried it is gone from the home page
    if name in ("learn.html", "faq.html"):
        band = bp.goal_band("")
        if "<!-- goalband:start -->" in s:
            s = re.sub(r"<!-- goalband:start -->.*?<!-- goalband:end -->", lambda m: band, s, count=1, flags=re.S)
        else:
            j = s.index("    <!-- Please note -->")
            s = s[:j] + band + "\n\n" + s[j:]
    # Dec 1 2026: the lines that are true only for the first six programs follow LIVE, see tools/launch_swaps.py
    if name == "index.html":
        s = ls.swap(s, ls.INDEX, bool(bp.LIVE_DRAFTS), name)
    if name == "faq.html":
        s = ls.swap(s, ls.FAQ, bool(bp.LIVE_DRAFTS), name)
    f.write_text(s, encoding="utf-8")
    print("panel on", name)

"""Velacore full site audit. Read-only toward the site; writes only to _audit/<date>/.

Run from the repo root:
    python -I .claude/skills/vc-site-audit/scripts/audit.py            full audit
    python -I .claude/skills/vc-site-audit/scripts/audit.py --no-live  local files only
    python -I .claude/skills/vc-site-audit/scripts/audit.py --no-render skip screenshots

Target model: velacorehealth.com serves the static site in public/, and each treatment's
Start visit button links to that treatment's Start page. The Shopify stopgap store was closed and its
files removed Nov 13 2026; the live check still flags it if a Shopify page ever answers again.

Never prints a restricted product name: unapproved items are reported by position only.
"""
import argparse
import csv
import datetime as dt
import html
import importlib.util
import io
import json
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE.parent / "audit-config.json").read_text(encoding="utf-8"))
PUBLIC = ROOT / "public"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) VelacoreSiteAudit/1.0"
STATES = ["Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut", "Delaware",
          "District of Columbia", "Florida", "Georgia", "Hawaii", "Idaho", "Illinois", "Indiana", "Iowa", "Kansas",
          "Kentucky", "Louisiana", "Maine", "Maryland", "Massachusetts", "Michigan", "Minnesota", "Mississippi",
          "Missouri", "Montana", "Nebraska", "Nevada", "New Hampshire", "New Jersey", "New Mexico", "New York",
          "North Carolina", "North Dakota", "Ohio", "Oklahoma", "Oregon", "Pennsylvania", "Rhode Island",
          "South Carolina", "South Dakota", "Tennessee", "Texas", "Utah", "Vermont", "Virginia", "Washington",
          "West Virginia", "Wisconsin", "Wyoming"]

sections = {}  # title -> list of (level, msg)
cur = None


def section(title):
    global cur
    cur = title
    sections.setdefault(title, [])


def add(level, msg):
    sections[cur].append((level, msg))


def norm_product(name):
    n = name.lower()
    for p in CFG["approved_products"]:
        if p.rstrip("+") in n:
            return p
    return None


def load_check_module():
    path = ROOT / ".claude/skills/vc-compliance-check/scripts/check.py"
    spec = importlib.util.spec_from_file_location("vc_check", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:  # network down, DNS, TLS
        return None, url, str(e)


def visible_text(page):
    chk = load_check_module()
    return chk.strip_markup(page)


# ---------------------------------------------------------------- compliance
def audit_compliance():
    section("1. Compliance scan of the repo")
    r = subprocess.run([sys.executable, "-I", str(ROOT / ".claude/skills/vc-compliance-check/scripts/check.py")],
                       capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
    for line in r.stdout.splitlines():
        if line.startswith("FAIL:"):
            add("FAIL", line[5:].strip())
        elif line.startswith("Summary:"):
            add("PASS" if r.returncode == 0 else "FAIL", "vc-compliance-check " + line[8:].strip())


# ---------------------------------------------------------------- local site
def parse_cards(page):
    cards = []
    for m in re.finditer(r'<article class="tcard[^"]*"[^>]*>(.*?)</article>', page, re.S):
        body = m.group(1)
        name = re.search(r"<h3>(.*?)</h3>", body, re.S)
        # Nov 19 2026: the price slash nests spans inside tcard-price, so read up to the closing small tag first.
        price = re.search(r'class="tcard-price">(.*?</small>)</span>', body, re.S) or re.search(r'class="tcard-price">(.*?)</span>', body, re.S)
        # Nov 20 2026: a program card's button reads Choose your plan, since the Start page opens with the plan picker.
        link = re.search(r'<a href="([^"]*)"[^>]*>\s*(Start[^<]*|Choose your plan)</a>', body)
        cards.append({
            "name": html.unescape(re.sub(r"<[^>]+>", "", name.group(1))).replace("\u2019", "'").strip() if name else "",  # Dec 3 2026: pages now use curly apostrophes, names are matched with a straight one
            "price": re.sub(r"<[^>]+>", " ", price.group(1)).split() if price else [],
            "href": link.group(1) if link else "",
            "line": page.count("\n", 0, m.start()) + 1,
        })
    return cards


def audit_local():
    section("2. Local static site, public/")
    index = (PUBLIC / "index.html").read_text(encoding="utf-8")
    pages = {p.relative_to(PUBLIC).as_posix(): p.read_text(encoding="utf-8") for p in PUBLIC.rglob("*.html")}

    # treatment cards: approved names, intake links, prices
    seen = set()
    for i, c in enumerate(parse_cards(index), 1):
        prod = norm_product(c["name"])
        if prod is None:
            if c["href"] and "start" in c["name"].lower() or "not sure" in c["name"].lower():
                continue  # the generic "Not sure where to start" card
            add("FAIL", f"treatment card #{i} at public/index.html:{c['line']} is not one of the five approved treatments")
            continue
        seen.add(prod)
        # Since Nov 13 2026 every card's Start visit goes to the program's Start page, and the Start page's
        # Continue button carries the intake link. See docs/funnel-plan.md.
        slug = "nad" if prod == "nad+" else CFG.get("product_slugs", {}).get(prod, prod)
        want_page = f"start/{slug}.html"
        if c["href"] != want_page:
            add("FAIL", f"{c['name']}: Start visit goes to '{c['href']}', expected its Start page {want_page}")
            continue
        sp = PUBLIC / want_page
        if not sp.exists():
            add("FAIL", f"{c['name']}: Start page {want_page} is missing")
            continue
        m = re.search(r'<a[^>]*href="([^"]*)"[^>]*data-intake=', sp.read_text(encoding="utf-8"))
        got = m.group(1) if m else ""
        want = CFG["intake_links"].get(prod, "")
        if want:
            if got == want:
                add("PASS", f"{c['name']}: card goes to its Start page, which continues to its intake link")
            else:
                add("FAIL", f"{c['name']}: Start page continues to '{got}', expected its intake link {want}")
        else:
            add("REVIEW", f"{c['name']}: card goes to {want_page}. No intake link set yet in audit-config.json, so its Continue button is a placeholder")
    for p in CFG["approved_products"]:
        if p not in seen:
            add("REVIEW", f"no treatment card found for {p}")

    # internal links and anchors
    ids = {n: set(re.findall(r'id="([^"]+)"', t)) for n, t in pages.items()}
    broken = []
    for n, t in pages.items():
        for href in re.findall(r'href="([^"]+)"', t):
            if href.startswith(("http", "mailto:", "tel:", "//")):
                continue
            path, _, frag = href.partition("#")
            base = (PUBLIC / n).parent
            if path.startswith("/"):
                full = PUBLIC / path.lstrip("/")
                if full.is_dir() or path == "/":
                    full = full / "index.html"
            else:
                full = base / path
            if path and full.exists():
                target = full.resolve().relative_to(PUBLIC.resolve()).as_posix()
            else:
                target = n if not path else path
            if path and not full.exists():
                broken.append(f"{n} -> {href}")
            elif frag and target in ids and frag not in ids[target] and frag != "top":
                broken.append(f"{n} -> {href} (missing anchor)")
            elif href == "#":
                broken.append(f"{n} -> # (placeholder link)")
    add("FAIL" if broken else "PASS", "internal links: " + ("; ".join(sorted(set(broken))) if broken else "all resolve"))

    # sitemap
    sm = (PUBLIC / "sitemap.xml").read_text(encoding="utf-8") if (PUBLIC / "sitemap.xml").exists() else ""
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    def sitemap_file_exists(u):
        rel = urllib.parse.urlparse(u).path.strip("/") or "index.html"
        # Vercel cleanUrls: /programs/nad serves programs/nad.html
        return any((PUBLIC / c).exists() for c in (rel, rel + ".html", rel + "/index.html"))
    missing = [u for u in locs if not sitemap_file_exists(u)]
    add("FAIL" if missing else "PASS", f"sitemap lists {len(locs)} URLs" + (f"; no file for: {', '.join(missing)}" if missing else ", all map to files"))
    for legal in ("privacy.html", "terms.html", "refund-policy.html", "telehealth-consent.html"):
        if legal not in pages:
            add("FAIL", f"legal page missing: {legal}")
        elif f'href="{legal}"' not in index:
            add("FAIL", f"legal page not linked from index.html: {legal}")
    add("PASS", "all four legal pages exist and are linked from the home page") if all(
        l in pages and f'href="{l}"' in index for l in ("privacy.html", "terms.html", "refund-policy.html", "telehealth-consent.html")) else None

    # wording tied to the old platform
    level = "FAIL" if CFG["platform"] == "openloop" else "REVIEW"
    for term in CFG["legacy_model_terms"]:
        hits = {n: t.lower().count(term.lower()) for n, t in pages.items() if term.lower() in t.lower()}
        if hits:
            add(level, f"old-model wording '{term}': " + ", ".join(f"{n} x{c}" for n, c in sorted(hits.items()))
                + (" (rewrite for OpenLoop)" if level == "REVIEW" else ""))
    for term in CFG["placeholder_terms"]:
        hits = {n: t.count(term) for n, t in pages.items() if term in t}
        if hits:
            add("REVIEW", f"placeholder '{term}': " + ", ".join(f"{n} x{c}" for n, c in sorted(hits.items())))

    # states directory
    tc = visible_text(pages.get("telehealth-consent.html", ""))
    found = [s for s in STATES if re.search(r"\b" + re.escape(s) + r"\b", tc)]
    # "Virginia" also matches inside "West Virginia" via \b? no: "West Virginia" contains " Virginia" with a boundary
    add("PASS" if len(found) == 51 else "REVIEW",
        f"telehealth-consent.html names {len(found)} of 51 states plus DC" + ("" if len(found) == 51 else
        "; missing: " + ", ".join(s for s in STATES if s not in found)))


# ---------------------------------------------------------------- prices
def site_prices():
    out = {}
    for c in parse_cards((PUBLIC / "index.html").read_text(encoding="utf-8")):
        p = norm_product(c["name"])
        # the last dollar figure is the recurring price; the first may be an intro month
        found = re.findall(r"\$(\d+)", " ".join(c["price"]))
        if p and found:
            out[p] = int(found[-1])
    return out



# ---------------------------------------------------------------- live
def audit_live(live):
    section("3. Live site, " + CFG["live_base"])
    status, final, page = fetch(CFG["live_base"] + "/")
    if status is None:
        add("REVIEW", f"could not reach the live site: {page[:120]}")
        return
    add("PASS" if status == 200 else "FAIL", f"home page answers {status} at {final}")
    title = re.search(r"<title>(.*?)</title>", page, re.S | re.I)
    title = html.unescape(title.group(1)).strip() if title else ""
    is_shopify = "Shopify.shop" in page or "cdn.shopify.com" in page
    theme = re.search(r'Shopify\.theme = \{"name":"([^"]+)"', page)
    live["platform"] = "Shopify" if is_shopify else "static or other"
    add("REVIEW" if is_shopify else "PASS",
        f"live platform: {live['platform']}" + (f", theme '{theme.group(1)}'" if theme else "")
        + (". Target is the static public/ site with OpenLoop intake links; this store is the stopgap" if is_shopify else ""))
    add("PASS" if CFG["expected_store_name"].lower() in title.lower() else "FAIL",
        f"page title is '{title}'" + ("" if CFG["expected_store_name"].lower() in title.lower() else
                                      f"; should include '{CFG['expected_store_name']}'"))
    if re.search(r'<form[^>]*action="[^"]*/password', page) or "/password" in final:
        add("FAIL", "storefront password page is up; LegitScript needs the site public")
    if re.search(r"LegitScript\s+Certified", page, re.I):
        add("FAIL", "'LegitScript Certified' text is live; only allowed after certification")

    # words on the live page
    chk = load_check_module()
    text = chk.strip_markup(page)
    for m in chk.DRUGLIKE.finditer(text):
        w = m.group(0).lower().split("-")[-1]
        if not (w in chk.APPROVED or w.rstrip("s") in chk.APPROVED or w in chk.GENERIC_OK):
            add("FAIL", "live home page shows a drug-like word that is not one of the five (name withheld)")
            break
    if chk.COACHING.search(text):
        add("FAIL", "live home page uses coaching language")
    claims = []
    for pat, label in chk.CLAIMS:
        for m in re.finditer(pat, text, re.I):
            ctx = chk.context(text, m)
            if not chk.SAFE_CONTEXT.search(ctx):
                claims.append(f"'{label}': ...{ctx}...")
    for c in sorted(set(claims))[:10]:
        add("REVIEW", "live claim word " + c)

    # same-site links from the home page
    host = urllib.parse.urlparse(final).netloc
    links = set()
    for href in re.findall(r'href="([^"#]+)', page):
        u = urllib.parse.urljoin(final, html.unescape(href))
        pu = urllib.parse.urlparse(u)
        if pu.netloc == host and not re.search(r"\.(css|js|png|jpe?g|webp|svg|ico|woff2?)(\?|$)", pu.path) \
                and not pu.path.startswith(("/cdn", "/cart")):
            links.add(u.split("?")[0])
    bad = []
    for u in sorted(links)[:40]:
        s, _, _ = fetch(u)
        if s != 200:
            bad.append(f"{urllib.parse.urlparse(u).path} ({s})")
    add("FAIL" if bad else "PASS", f"checked {min(len(links), 40)} same-site links" + (": broken " + ", ".join(bad) if bad else ", all answer 200"))

    # Shopify-only: products and product pages
    if is_shopify:
        s, _, body = fetch(CFG["live_base"] + "/products.json")
        if s == 200:
            prods = json.loads(body).get("products", [])
            live["prices"] = {}
            for i, p in enumerate(prods, 1):
                key = norm_product(p["title"])
                if key is None:
                    add("FAIL", f"live store product #{i} is not one of the five approved treatments (name withheld)")
                    continue
                live["prices"][key] = int(float(p["variants"][0]["price"]))
                ps, _, pp = fetch(f"{CFG['live_base']}/products/{p['handle']}")
                ok = ps == 200 and re.search(r"not\s+FDA[\s-]approved", pp, re.I)
                add("PASS" if ok else "FAIL", f"live product page {p['title']}: " + ("answers 200 with the FDA disclaimer" if ok else f"status {ps}, disclaimer {'found' if pp and 'FDA' in pp else 'missing'}"))
                live.setdefault("first_product", f"{CFG['live_base']}/products/{p['handle']}")

    # the Netlify site, which public/ deploys to; the domain moves to it after OpenLoop
    fu = CFG.get("foundation_url")
    if fu:
        s, f, body = fetch(fu + "/")
        t = re.search(r"<title>(.*?)</title>", body or "", re.S | re.I)
        t = html.unescape(t.group(1)).strip() if t else ""
        ok = s == 200 and CFG["expected_store_name"].lower() in t.lower()
        add("PASS" if ok else "FAIL", f"foundation site {fu} answers {s}, title '{t}'")
        local_h1 = re.search(r"<h1[^>]*>(.*?)</h1>", (PUBLIC / "index.html").read_text(encoding="utf-8"), re.S)
        if local_h1 and body and re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", local_h1.group(1))).strip() not in re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", body)):
            add("REVIEW", f"foundation site headline differs from public/index.html; Netlify may be behind the repo")

    # configured intake links answer
    for prod, url in CFG["intake_links"].items():
        if url:
            s, f, _ = fetch(url)
            add("PASS" if s == 200 else "FAIL", f"{prod} intake link answers {s}" + ("" if CFG["intake_host_hint"] in f.lower() else f", lands on {f}"))


def audit_prices(live):
    section("4. Prices across every surface")
    surfaces = {"public/ site": site_prices()}
    if live.get("prices"):
        surfaces["live store"] = live["prices"]
    surfaces["planned"] = {k: v for k, v in CFG["planned_prices"].items() if v}
    rows = ["| Treatment | " + " | ".join(surfaces) + " |", "|---" * (len(surfaces) + 1) + "|"]
    for p in CFG["approved_products"]:
        vals = [surfaces[s].get(p) for s in surfaces]
        rows.append(f"| {p} | " + " | ".join(f"${v}" if v else "-" for v in vals) + " |")
        stopgap = set(CFG.get("stopgap_surfaces", []))
        live_s = {s: d for s, d in surfaces.items() if s != "planned" and s not in stopgap}
        current = {v for d in live_s.values() for v in [d.get(p)] if v}
        if len(current) > 1:
            add("FAIL", f"{p}: live surfaces disagree on price: " + ", ".join(f"{s} ${d.get(p)}" for s, d in live_s.items() if d.get(p)))
        stop_vals = {s: d.get(p) for s, d in surfaces.items() if s in stopgap and d.get(p)}
        if stop_vals and current and set(stop_vals.values()) != current:
            add("REVIEW", f"{p}: stopgap surfaces show " + ", ".join(f"{s} ${v}" for s, v in stop_vals.items()) + f"; public/ shows ${'/$'.join(map(str, sorted(current)))}. Expected until the store is retired")
        plan = CFG["planned_prices"].get(p)
        if plan and current and current != {plan}:
            add("FAIL", f"{p}: shows ${'/$'.join(map(str, sorted(current)))}, OpenLoop's fixed month to month price is ${plan}")
    live["price_table"] = "\n".join(rows)



# ---------------------------------------------------------------- render
RENDER_JS = r"""() => {
  const vis = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    if (el.closest('[aria-hidden="true"]')) return false;
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && parseFloat(cs.opacity) > 0; };
  const parse = c => { const m = c.match(/[\d.]+/g) || []; return m.length >= 3 ? [+m[0], +m[1], +m[2], m.length > 3 ? +m[3] : 1] : null; };
  const lum = ([r,g,b]) => { const f = v => { v /= 255; return v <= .03928 ? v/12.92 : Math.pow((v+.055)/1.055, 2.4); }; return .2126*f(r)+.7152*f(g)+.0722*f(b); };
  const bgOf = el => { let n = el; while (n && n !== document.documentElement) { const c = parse(getComputedStyle(n).backgroundColor);
      if (c && c[3] > .9) return c; if (getComputedStyle(n).backgroundImage !== 'none') return null; n = n.parentElement; } return [255,255,255,1]; };
  const contrast = [];
  for (const el of document.querySelectorAll('body *')) {
    if (!vis(el)) continue;
    const text = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join('');
    if (text.length < 3) continue;
    const cs = getComputedStyle(el); let fg = parse(cs.color); const bg = bgOf(el);
    if (!fg || !bg) continue;
    let op = fg[3]; for (let n = el; n && n !== document.documentElement; n = n.parentElement) op *= parseFloat(getComputedStyle(n).opacity);
    if (op < 1) fg = [0,1,2].map(i => fg[i]*op + bg[i]*(1-op));
    const L1 = lum(fg), L2 = lum(bg); const ratio = (Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
    const px = parseFloat(cs.fontSize); const bold = parseInt(cs.fontWeight) >= 700;
    const need = (px >= 24 || (px >= 18.66 && bold)) ? 3 : 4.5;
    if (ratio < need) contrast.push(`${el.tagName.toLowerCase()}${el.className ? '.' + String(el.className).split(' ')[0] : ''} "${text.slice(0,28)}" ${ratio.toFixed(2)}:1`);
    if (contrast.length > 40) break;
  }
  const taps = [];
  for (const el of document.querySelectorAll('a[href], button, summary, input, label.plan-option')) {
    if (!vis(el)) continue;
    const cs = getComputedStyle(el); const inline = cs.display === 'inline' && el.closest('p, li, dd, figcaption');
    if (inline || (el.tagName === 'INPUT' && el.closest('label'))) continue;
    const r = el.getBoundingClientRect();
    if (r.height < 44 || r.width < 44) taps.push(`${el.tagName.toLowerCase()}${el.className ? '.' + String(el.className).split(' ')[0] : ''} "${(el.innerText||el.getAttribute('aria-label')||'').trim().slice(0,22)}" ${Math.round(r.width)}x${Math.round(r.height)}`);
  }
  return {
    overflow: document.documentElement.scrollWidth - window.innerWidth,
    broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0 && i.src).map(i => i.src.split('/').pop().slice(0,60)),
    h1: (document.querySelector('h1')||{}).innerText || '',
    contrast, taps
  };
}"""


def audit_render(outdir, live, use_live):
    section("6. Rendered pages, desktop and phone")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        add("REVIEW", "Playwright for Python is not installed; render checks skipped")
        return
    targets = [("local-home", (PUBLIC / "index.html").as_uri()),
               ("local-program", (PUBLIC / "programs" / "tirzepatide.html").as_uri())]
    if use_live:
        targets.append(("live-home", CFG["live_base"] + "/"))
        if CFG.get("foundation_url"):
            targets.append(("netlify-home", CFG["foundation_url"] + "/"))
        if live.get("first_product"):
            targets.append(("live-product", live["first_product"]))
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, url in targets:
            for vp, (w, h) in CFG["viewports"].items():
                ctx = browser.new_context(viewport={"width": w, "height": h}, user_agent=UA,
                                          is_mobile=vp == "phone", has_touch=vp == "phone")
                page = ctx.new_page()
                errors = []
                page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                page.on("pageerror", lambda e: errors.append(str(e)))
                try:
                    page.goto(url, wait_until="networkidle", timeout=45000)
                except Exception as e:
                    add("REVIEW", f"{name} {vp}: page did not settle: {str(e)[:100]}")
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                page.wait_for_timeout(800)
                info = page.evaluate(RENDER_JS)
                shot = outdir / f"{name}-{vp}.png"
                page.screenshot(path=str(shot), full_page=True)
                problems = []
                if info["overflow"] > 2:
                    problems.append(f"sideways scroll of {info['overflow']}px")
                if info["broken"]:
                    problems.append("broken images: " + ", ".join(info["broken"][:5]))
                if info["contrast"]:
                    problems.append(f"low contrast text ({len(info['contrast'])}): " + "; ".join(info["contrast"][:4]))
                if vp == "phone" and info["taps"]:
                    problems.append(f"tap targets under 44px ({len(info['taps'])}): " + "; ".join(info["taps"][:5]))
                errs = [e for e in errors if "favicon" not in e][:3]
                if errs:
                    problems.append("console errors: " + " | ".join(x[:90] for x in errs))
                add("REVIEW" if problems else "PASS", f"{name} {vp}: " + ("; ".join(problems) if problems else "renders clean") + f". Screenshot {shot.relative_to(ROOT).as_posix()}")
                ctx.close()
        browser.close()


# ---------------------------------------------------------------- main
def audit_seo(use_live):
    """Nov 19 2026, Dourado: every build must stay SEO'd and indexable. Indexable pages need a title, a meta
    description, a canonical on the clean URL the host serves, Open Graph and Twitter tags, one h1, alt on every image,
    and a sitemap entry. Funnel pages are noindex on purpose and must stay out of the sitemap."""
    section("5. SEO tags and indexing")
    site = CFG["live_base"].rstrip("/")
    sm = set(re.findall(r"<loc>([^<]+)</loc>", (PUBLIC / "sitemap.xml").read_text(encoding="utf-8")))
    clean, seen_t, seen_d = 0, {}, {}
    for f in sorted(PUBLIC.rglob("*.html")):
        rel = f.relative_to(PUBLIC).as_posix()
        s = f.read_text(encoding="utf-8")
        head = s[:s.find("</head>")]
        def meta(pat):
            m = re.search(pat, head, re.S | re.I)
            return html.unescape(m.group(1)).strip() if m else ""
        title, desc = meta(r"<title>(.*?)</title>"), meta(r'<meta name="description" content="([^"]*)"')
        canon, robots = meta(r'<link rel="canonical" href="([^"]*)"'), meta(r'<meta name="robots" content="([^"]*)"')
        url = site + "/" if rel == "index.html" else site + "/" + rel[:-5]
        noindex = "noindex" in robots
        fails, reviews = [], []
        if not title: fails.append("no title")
        elif len(title) > 60: reviews.append(f"title is {len(title)} characters, over 60")
        if rel == "404.html":
            if not noindex: fails.append("404 page is not noindex")
        elif noindex:
            if url in sm: fails.append("noindex page is listed in the sitemap")
        else:
            if not desc: fails.append("no meta description")
            elif not 70 <= len(desc) <= 160: reviews.append(f"meta description is {len(desc)} characters")
            if canon != url: fails.append(f"canonical is '{canon or 'missing'}', should be {url}")
            for k in ("og:title", "og:description", "og:url", "og:image"):
                if not meta(rf'<meta property="{k}" content="([^"]*)"'): fails.append(f"no {k}")
            if meta(r'<meta property="og:url" content="([^"]*)"') not in ("", url): reviews.append("og:url differs from the canonical")
            if not meta(r'<meta name="twitter:card" content="([^"]*)"'): reviews.append("no twitter:card")
            if url not in sm: fails.append("indexable page missing from the sitemap")
        h1s = len(re.findall(r"<h1[\s>]", s))
        if h1s != 1: reviews.append(f"{h1s} h1 tags")
        if re.search(r"<img(?![^>]*\balt=)[^>]*>", s): fails.append("an image has no alt attribute")
        for x in fails: add("FAIL", f"{rel}: {x}")
        for x in reviews: add("REVIEW", f"{rel}: {x}")
        clean += not fails and not reviews
        if not noindex and rel != "404.html":
            seen_t.setdefault(title, []).append(rel)
            seen_d.setdefault(desc, []).append(rel)
    for label, seen in (("title", seen_t), ("meta description", seen_d)):
        for text, pages in seen.items():
            if text and len(pages) > 1:
                add("REVIEW", f"same {label} on {', '.join(pages)}")
    for loc in sorted(sm):
        path = loc[len(site):].strip("/")
        if path and not (PUBLIC / (path + ".html")).exists():
            add("FAIL", f"sitemap lists {loc} but no page exists")
    if use_live:
        # A sitemap URL must answer 200 itself; one that redirects first is flagged by Search Console.
        bad = []
        for loc in sorted(sm):
            code, final, _ = fetch(loc)
            if code != 200 or final.rstrip("/") != loc.rstrip("/"):
                bad.append(f"{loc} ({code}, ends at {final})")
        add("FAIL" if bad else "PASS", f"live sitemap URLs that do not answer 200 directly: {', '.join(bad)}" if bad else f"all {len(sm)} sitemap URLs answer 200 on the live site with no redirect")
    add("PASS", f"{clean} pages have complete SEO tags and the right indexing")


BASE_SLUGS = ["tirzepatide", "semaglutide", "microdosing", "nad", "glutathione", "sermorelin"]


def audit_coverage():
    """Nov 20 2026, Dourado: when a hidden program launches, every section that lists programs must carry it. Checks each
    live program, the six plus any slug switched on in tools/draft_programs.py LIVE, on every surface that lists programs.
    The full launch list, including the parts a script cannot judge, is docs/launch-sexual-health-hrt.md."""
    section("2b. Every live program on every surface")
    spec = importlib.util.spec_from_file_location("draft_programs", ROOT / "tools" / "draft_programs.py")
    dp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(dp)
    slugs = BASE_SLUGS + [s for s in dp.LIVE if s not in BASE_SLUGS]
    read = lambda rel: (PUBLIC / rel).read_text(encoding="utf-8") if (PUBLIC / rel).exists() else ""
    index, pricing, script, sitemap = read("index.html"), read("pricing.html"), read("script.js"), read("sitemap.xml")
    m = re.search(r'id="tgrid".*?</section>', index, re.S)
    row = m.group(0) if m else ""
    # Dec 1 2026: the home chooser is a goal card per group that filters the program cards. A program is in the chooser
    # when its home card carries a group that has a goal card.
    goal_cards = set(re.findall(r'class="cat" data-filter="([a-z]+)"', index))
    def in_chooser(s):
        c = re.search(r'<article class="tcard" data-cat="([a-z]+)"(?:(?!</article>).)*data-start="' + re.escape(s) + '"', row, re.S)
        return bool(c) and c.group(1) in goal_cards
    m = re.search(r'<div class="mega">(.*?)</div></div></div>', index, re.S)
    mega = m.group(1) if m else ""
    checks = [
        ("program page", lambda s: (PUBLIC / "programs" / f"{s}.html").exists()),
        ("Start page", lambda s: (PUBLIC / "start" / f"{s}.html").exists()),
        ("pricing card", lambda s: f'id="price-{s}"' in pricing),
        ("home program row", lambda s: f'data-start="{s}"' in row),
        ("program chooser", in_chooser),
        ("Treatments menu", lambda s: f"programs/{s}.html" in mega),
        ("sitemap", lambda s: f"programs/{s}" in sitemap),
        ("footer", lambda s: f"programs/{s}.html" in pricing.split("<footer", 1)[-1]),
        ("product photo", lambda s: (PUBLIC / "images" / "products" / f"{s}.webp").exists() and (PUBLIC / "images" / "products" / f"{s}-800.webp").exists()),
        ("menu thumbnail", lambda s: (PUBLIC / "images" / "products" / "thumbs" / f"{s}.webp").exists()),
        ("home row square photo", lambda s: (PUBLIC / "images" / "products" / "sq" / f"{s}-800.webp").exists()),
    ]
    gaps = []
    for s in slugs:
        miss = [name for name, ok in checks if not ok(s)]
        if miss:
            gaps.append(f"{s}: missing from {', '.join(miss)}")
    add("FAIL" if gaps else "PASS", f"{len(slugs)} live programs checked on {len(checks)} surfaces" + (": " + "; ".join(gaps) if gaps else ", every one present"))
    if dp.LIVE:
        add("REVIEW", "a hidden program is live: work through docs/launch-sexual-health-hrt.md, including the parts no script checks, "
                      "such as program counts in the copy, the goal tiles, the meta descriptions and the Learn and FAQ pages")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-live", action="store_true")
    ap.add_argument("--no-render", action="store_true")
    a = ap.parse_args()
    stamp = dt.datetime.now().strftime("%Y-%m-%d_%H%M")
    outdir = ROOT / "_audit" / stamp
    outdir.mkdir(parents=True, exist_ok=True)
    live = {}

    audit_compliance()
    audit_local()
    audit_coverage()
    if not a.no_live:
        audit_live(live)
    audit_prices(live)
    audit_seo(not a.no_live)
    if not a.no_render:
        audit_render(outdir, live, not a.no_live)

    counts = {k: sum(1 for s in sections.values() for lv, _ in s if lv == k) for k in ("FAIL", "REVIEW", "PASS")}
    lines = [f"# Velacore site audit, {stamp.replace('_', ' ')}", "",
             f"**{counts['FAIL']} fail, {counts['REVIEW']} review, {counts['PASS']} pass.** "
             f"Live platform: {live.get('platform', 'not checked')}.", ""]
    for title, items in sections.items():
        lines += [f"## {title}", ""]
        for level in ("FAIL", "REVIEW", "PASS"):
            lines += [f"- **{level}** {msg}" for lv, msg in items if lv == level]
        if title.startswith("4.") and live.get("price_table"):
            lines += ["", live["price_table"]]
        lines.append("")
    report = "\n".join(lines)
    (outdir / "report.md").write_text(report, encoding="utf-8")
    print(report)
    print(f"Report saved to {(outdir / 'report.md').relative_to(ROOT).as_posix()}")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

"""Wording that depends on whether the newer programs are on the site.

Dec 1 2026. Some lines on the hand-written pages and in tools/pages.py are true only for the first six programs:
the site title, the shipping and one price lines, the count of needle-free programs, the FAQ age and labs answers.
vc-copy drafted the wording for the day the newer programs launch and vc-reviewer ruled on it, see
docs/launch-wording-dec1.md. Each pair below is the text with the first six only, then the text with the newer
programs live. The builders pick the side that matches LIVE in tools/draft_programs.py, in both directions, so
switching the newer programs off and rebuilding puts the first wording back.

Used by tools/inject_panel.py for public/index.html and public/faq.html, and by tools/build_pages.py for the
pages in tools/pages.py. Never edit these lines by hand in public/.
"""

import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("draft_programs", Path(__file__).resolve().parent / "draft_programs.py")
_dp = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_dp)
# Dec 1 2026, Dourado: assume the newer programs are treated the same way as the first six. With SAME the launch side
# keeps shipping included and the compounding pharmacy line for every program. Without it those lines are held back,
# the wording vc-reviewer ruled on the same day. Either way it is checked against the signed agreement before a push.
SAME = _dp.SAME_TERMS

TITLE = ("Velacore Health | GLP-1 and Peptide Telehealth",
         "Velacore Health | Telehealth for Weight, Hair and Hormones")
DESC = ("Online visits for Tirzepatide, Semaglutide, Microdosing GLP-1, NAD+, Glutathione and Sermorelin. A licensed clinician decides. Prescription required.",
        "Online visits for GLP-1 weight, sexual health, hair, hormone support and vitality programs. A licensed clinician decides. Prescription required.")

INDEX = [
    TITLE,
    DESC,
    # Shipping is not confirmed in writing for the newer programs, so the launch side does not state it.
    ('<span>No consultation fee.</span> <span>Shipping included.</span> <a',
     '<span>No consultation fee.</span> <span>Shipping included.</span> <a' if SAME else '<span>No consultation fee.</span> <a'),
    ("Prices are the full program cost. Shipping is included and there is no separate consultation or physician fee. "
     "Prepaid plans of 12 weeks or longer are charged up front and ship every 4 weeks. All medications are prescription only, "
     "prepared by a licensed compounding pharmacy to a clinician's prescription.",
     "Each program's price is shown on its page. Shipping is included and there is no separate consultation or physician fee. "
     "Prepaid plans of 12 weeks or longer are charged up front. All medications are prescription only, "
     "prepared by a licensed compounding pharmacy to a clinician's prescription." if SAME else
     "Each program's price is shown on its page. There is no separate consultation or physician fee. "
     "Prepaid plans of 12 weeks or longer are charged up front. All medications are prescription only "
     "and are dispensed by a licensed pharmacy to a clinician's prescription."),
    ("Three programs come in forms without one.", "Some programs come in forms without one."),
]

FAQ = [
    # Each answer is on the page twice, once to read and once in the page data.
    ("The microdosing program is for adults 18 to 74 with a BMI over 20. The clinician makes",
     "The microdosing program is for adults 18 to 74 with a BMI over 20. The Sexual Health program is for adults 21 and over. The clinician makes"),
    ("at your next check-in. For other programs the clinician will tell you if labs are recommended.",
     "at your next check-in. For the Women's HRT program, the clinician orders labs when they are merited. Those labs are not in the program price and you pay for them. "
     "For other programs the clinician will tell you if labs are recommended."),
]

# The fees answer is on the home page and the FAQ, to read and in the page data. Wording from vc-reviewer, Dec 1 2026.
FEES = ("No. The price you see is the whole program price. The one exception is an optional medication a clinician may prescribe for pickup at a local pharmacy, "
        "which you pay for there. There is no separate consultation or physician fee, shipping is included, and for the semaglutide and tirzepatide programs "
        "baseline labs at a national laboratory are included too when the clinician orders them.",
        "There is no separate consultation or physician fee on any program. Two costs can fall outside the program price. An optional medication a clinician may "
        "prescribe for pickup at a local pharmacy is paid for there. Labs for the Women's HRT program are paid by the patient. "
        + ("Shipping is included on every program, " if SAME else
           "On the Tirzepatide, Semaglutide, Microdosing GLP-1, NAD+, Glutathione and Sermorelin programs, shipping is included, ")
        + "and for the semaglutide and tirzepatide programs baseline labs at a national laboratory are included too when the clinician orders them.")
INDEX.append(FEES)
FAQ.append(FEES)

# The line under the Pricing heading is typed in tools/build_pages.py, which picks the side itself.
PRICING_SUB = ("One price per program, shown before you start. No consultation fee, no physician fee, shipping included. Prescription required.",
               "Every program's price is shown before you start. No consultation fee, no physician fee, shipping included. Prescription required." if SAME else
               "Every program's price is shown before you start. No consultation fee and no physician fee. Prescription required.")

PAGES = [
    ("GLP-1 and Peptide Program Prices", "Program Prices: Weight, Hair and Hormones"),
    ("Programs from {{low_then}} every 4 weeks. One price covers medication, clinician reviews and shipping. No consultation fee. Prescription required.",
     "Every program's price, shown before you start. No separate consultation fee. A licensed clinician decides. Prescription required."),
    ("Each program has one price, shown before you start.", "Every program's price is shown before you start."),
    ("The program price covers the parts of the service that would otherwise be billed one by one.",
     "On the Tirzepatide, Semaglutide, Microdosing GLP-1, NAD+, Glutathione and Sermorelin programs, the price covers the parts of the service listed here. "
     "For every other program, see its own page."),
    # vc-reviewer Dec 1 2026: several newer program pages do not say what the price includes, so the launch side drops the promise.
    ("There is no separate consultation fee and no separate physician fee. Each program page lists exactly what its price includes.",
     "There is no separate consultation fee and no separate physician fee."),
    # vc-reviewer Dec 1 2026: a 24-week plan is in writing for the first six and B12 MIC only.
    ("A 24-week plan is also offered, and a 52-week plan on some programs.", "24-week and 52-week plans are also offered on some programs."),
    ("Each program offers two plan types.",
     "Most programs offer two plan types. Sexual Health is priced per pack, and Women's HRT is billed every 12 weeks."),
]
ABOUT_SIX = "Six programs: "


def _curly(x):
    return x.replace("'", "\u2019")


def _find(x, s):
    """The form of x that sits in s: straight, or curly after tools/typo_quotes.py has run."""
    return x if x in s else (_curly(x) if _curly(x) in s else None)


def swap(s, pairs, live, where):
    """Put each pair on the side that matches live. Safe to run again and again, with straight or curly apostrophes."""
    for six, twelve in pairs:
        tw, sx = _find(twelve, s), _find(six, s)
        if live and tw is None:
            assert sx is not None, (where, "line not found", six[:60])
            s = s.replace(sx, twelve if sx == six else _curly(twelve))
        elif not live and tw is not None:
            s = s.replace(tw, six if tw == twelve else _curly(six))
        assert _find(twelve if live else six, s) is not None, (where, "line not found", six[:60])
    return s


def pages(data, bp):
    """tools/pages.py always holds the first wording. With the newer programs live, return a copy with the launch wording."""
    if not bp.LIVE_DRAFTS:
        return data
    groups = [f'<a href="index.html#goals-{g}">{name}</a>' for g, name, _ in bp.GOALS]
    about = f'Programs in these groups: {", ".join(groups[:-1])} and {groups[-1]}. Every program is prescription only. Prescription required.'
    seen = set()

    def walk(x):
        if isinstance(x, str):
            if x.startswith(ABOUT_SIX):
                seen.add(ABOUT_SIX)
                return about
            for six, twelve in PAGES:
                if six in x:
                    seen.add(six)
                    x = x.replace(six, twelve)
            return x
        if isinstance(x, dict):
            return {k: walk(v) for k, v in x.items()}
        if isinstance(x, (list, tuple)):
            return type(x)(walk(v) for v in x)
        return x

    out = walk(data)
    missing = [six[:50] for six, _ in PAGES if six not in seen] + ([] if ABOUT_SIX in seen else [ABOUT_SIX])
    assert not missing, ("launch wording: lines not found in tools/pages.py", missing)
    return out

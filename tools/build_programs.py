"""Builds one page per program into public/programs/<slug>.html from the data below.

Run from the repo root after any change to prices, wording or the template:
    python -I tools/build_programs.py

Prices are the partner's fixed prices, recorded in docs/HANDOFF.md and checked by the site audit against
audit-config.json. Facts come from docs/openloop-proposal-notes.md. Nothing here may make an outcome claim.
"""
import html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "programs"
START_OUT = ROOT / "public" / "start"
# Agile intake links, one per program, kept in one place: the site audit config. Empty until OpenLoop sends them.
INTAKE = json.loads((ROOT / ".claude/skills/vc-site-audit/audit-config.json").read_text(encoding="utf-8"))["intake_links"]


# The line under every What it does in the body section. Same on every program page.
DOES_NOTE = ("This is how the molecule works in the body. It is not a promise of what a compounded medication will do "
             "for you. Whether it is appropriate for you is the clinician's decision. Prescription required.")

def img_size(rel):
    """Real width and height of a public image, read with ffprobe, so the page tags match the file."""
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0",
                              str(ROOT / "public" / "images" / rel)], capture_output=True, text=True, check=True)
        w, h = out.stdout.strip().split(",")[:2]
        return int(w), int(h)
    except Exception:
        return 760, 950

PROGRAMS = [
    {
        "slug": "tirzepatide", "name": "Tirzepatide", "cat": "Weight", "image": "products/tirzepatide.webp",
        "title": "Compounded Tirzepatide, Online Visit",
        "meta": "Compounded tirzepatide injection. A licensed clinician decides. $249 every 4 weeks. Shipping included. Prescription required.",
        "lede": "A dual GIP and GLP-1 receptor agonist, prepared as an injection by a licensed compounding pharmacy and prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Injection, 5 dose levels", "Ships every 4 weeks"],
        "plans": [
            {"id": "monthly", "label": "Month to month", "price": "$249", "unit": "/4 wks", "note": "$249 every 4 weeks. Cancel any time."},
            {"id": "12week", "label": "3-month plan", "price": "$239", "unit": "/4 wks", "note": "$717 charged up front, shipped every 4 weeks."},
        ],
        "what_h": "What tirzepatide is",
        "what": [
            "Tirzepatide is a peptide that acts on two receptors, GIP and GLP-1, both involved in blood sugar regulation and appetite signaling. It is given as a small injection under the skin.",
            "The compounded version is prepared by a licensed compounding pharmacy to your clinician's prescription. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy.",
        ],
        "does": "After you eat, your gut sends out two hormone signals, called GIP and GLP-1. Both tell your body to release insulin when your blood sugar goes up. GLP-1 also slows how fast your stomach empties and acts on the parts of the brain involved in appetite. Tirzepatide is one molecule built to switch on both signals.",
        "facts": ["Switches on two gut hormone receptors, GIP and GLP-1", "Five dose levels, 8.5 mg to 44.5 mg per 4-week cycle", "Injection supplies and written instructions included", "Clinician review before every dose change", "Baseline labs included when your clinician orders them", "Optional nausea medication, if prescribed, paid for at your local pharmacy"],
        "journey": [
            ("Online intake", "You answer questions about your health, history and goals. A licensed clinician in your state reviews it, usually without a live appointment. A video visit is available on request and required for the first prescription in a few states."),
            ("First prescription", "If appropriate, the clinician prescribes the starting dose. Labs are not required before your first prescription. The clinician orders them only if they decide labs are needed. When the clinician orders baseline labs, they are done at a national laboratory at no cost to you."),
            ("Monthly reviews", "Each month you update a short intake. The clinician reviews it with any lab results and decides whether to hold or raise the dose. Nothing changes without that review."),
            ("Steady dose, quarterly reviews", "Once your dose is steady, reviews move to every three months. For refills, changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 to 74 with a body mass index of 27 or above, or 25 or above with a related health condition. The clinician makes the final decision on every intake.",
        "faq": [
            ("Is this the same as a brand-name medication?", "No. This is a compounded medication prepared by a licensed pharmacy to your clinician's prescription. Compounded medications are not FDA approved. Your clinician will discuss what that means for you."),
            ("How is the dose decided?", "Your clinician sets your starting level and reviews a short update from you each month before any increase. There are five levels. You never move up without a review."),
            ("What does the price include?", "The medication, injection supplies, clinician reviews, baseline labs at a national laboratory when your clinician orders them, shipping, and patient support around the clock. There is no separate consultation or physician fee."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
    },
    {
        "slug": "semaglutide", "name": "Semaglutide", "cat": "Weight", "image": "products/semaglutide.webp",
        "title": "Compounded Semaglutide, Online Visit",
        "meta": "Compounded semaglutide. A licensed clinician decides. Injection $209 every 4 weeks; oral $259 every 4 weeks. Prescription required.",
        "lede": "A GLP-1 receptor agonist, prepared as an injection or an oral form by a licensed compounding pharmacy and prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Injection or oral", "Ships every 4 weeks"],
        "plans": [
            {"id": "monthly", "label": "Injection, month to month", "price": "$209", "unit": "/4 wks", "note": "$209 every 4 weeks. Cancel any time."},
            {"id": "12week", "label": "Injection, 3-month plan", "price": "$199", "unit": "/4 wks", "note": "$597 charged up front, shipped every 4 weeks."},
            {"id": "oral", "label": "Oral, month to month", "price": "$259", "unit": "/4 wks", "note": "$259 every 4 weeks for the oral form, taken by mouth daily. Cancel any time."},
            # Dec 8 2026, Dourado: "Yes, add it". Nov 12 Agile proposal, docs/openloop-proposal-notes.md: oral, 12 week plan,
            # $239 per 4 weeks, $717 up front. "of" names the month to month plan of the same form.
            {"id": "oral12", "of": "oral", "label": "Oral, 3-month plan", "price": "$239", "unit": "/4 wks", "note": "$717 charged up front, shipped every 4 weeks."},
        ],
        "what_h": "What semaglutide is",
        "what": [
            "Semaglutide is a peptide that acts on the GLP-1 receptor, a pathway involved in blood sugar regulation and appetite signaling. It is given as a small injection under the skin, or taken by mouth daily in the oral form.",
            "The compounded version is prepared by a licensed compounding pharmacy to your clinician's prescription. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy.",
        ],
        "does": "GLP-1 is a hormone signal your gut sends out after you eat. It tells your body to release insulin when your blood sugar goes up, slows how fast your stomach empties, and acts on the parts of the brain involved in appetite. Your body clears the natural signal within minutes. Semaglutide is built to switch on the same signal and to last much longer in the body.",
        "facts": ["Switches on the GLP-1 receptor, a gut hormone pathway", "Injection: five dose levels, 0.8 mg to 8.96 mg per 4 weeks", "Oral: 5 mg or 10 mg a day", "Clinician review before every dose change", "Baseline labs included when your clinician orders them", "Optional nausea medication, if prescribed, paid for at your local pharmacy"],
        "forms": [("Injection", "products/semaglutide.webp", "A small self-injection under the skin. Supplies included. $209 every 4 weeks."),
                  ("Oral", "products/semaglutide-oral.webp", "Taken by mouth daily. No needle. $259 every 4 weeks.")],
        "journey": [
            ("Online intake", "You answer questions about your health, history and goals. A licensed clinician in your state reviews it, usually without a live appointment. A video visit is available on request and required for the first prescription in a few states."),
            ("First prescription", "If appropriate, the clinician prescribes the starting dose. Labs are not required before your first prescription. The clinician orders them only if they decide labs are needed. When the clinician orders baseline labs, they are done at a national laboratory at no cost to you."),
            ("Monthly reviews", "Each month you update a short intake. The clinician reviews it with any lab results and decides whether to hold or raise the dose. Nothing changes without that review."),
            ("Steady dose, quarterly reviews", "Once your dose is steady, reviews move to every three months. For refills, changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 to 74 with a body mass index of 27 or above, or 25 or above with a related health condition. The clinician makes the final decision on every intake.",
        "faq": [
            ("Is this the same as a brand-name medication?", "No. This is a compounded medication prepared by a licensed pharmacy to your clinician's prescription. Compounded medications are not FDA approved. Your clinician will discuss what that means for you."),
            ("How is the dose decided?", "Your clinician sets your starting level and reviews a short update from you each month before any increase. The injection has five levels and the oral form two daily doses. You never move up without a review."),
            ("What does the price include?", "The medication, any supplies your form needs, clinician reviews, baseline labs at a national laboratory when your clinician orders them, shipping, and patient support around the clock. There is no separate consultation or physician fee."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
    },
    {
        "slug": "microdosing", "name": "Microdosing GLP-1", "cat": "Weight, entry tier", "image": "products/microdosing.webp",
        "title": "Microdosing GLP-1 Program Online",
        "meta": "Low-dose GLP-1 with vitamins or amino acids, oral or injection. A licensed clinician decides. $179 every 4 weeks. Prescription required.",
        "lede": "A low dose of a GLP-1 medication combined with NAD+, B12 or amino acids, in an oral or injectable form, prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Oral or injection, 7 formulations", "Ships every 4 weeks"],
        # Dec 8 2026, Dourado: the Start page must show the needle-free side. The clinician picks the form here, so it is a line, not a button.
        "start_form_note": "This program has oral options with no needle, and injection options. Your clinician picks the form.",
        "plans": [
            {"id": "monthly", "label": "Month to month", "price": "$179", "unit": "/4 wks", "note": "$179 every 4 weeks. Cancel any time."},
            {"id": "12week", "label": "3-month plan", "price": "$169", "unit": "/4 wks", "note": "$507 charged up front, shipped every 4 weeks."},
        ],
        "what_h": "What the microdosing program is",
        "what": [
            "The program uses a GLP-1 medication at a lower dose than the standard weight programs, combined in one preparation with ingredients such as NAD+, B12, L-carnitine, inositol, methionine, choline, magnesium or L-theanine. There are seven formulations, in oral or injectable form, and your clinician picks the one that fits your intake.",
            "Each preparation is compounded by a licensed pharmacy to your clinician's prescription. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. Ingredient availability can vary by state and pharmacy.",
        ],
        "does": "The GLP-1 medication in this program switches on the same signal as GLP-1, a hormone your gut sends out after you eat. That signal tells your body to release insulin when your blood sugar goes up, slows how fast your stomach empties, and acts on the parts of the brain involved in appetite. The other ingredients, such as NAD+, B12 and amino acids, are things your body already makes or gets from food. The GLP-1 dose here is lower than in the standard programs, and your clinician chooses the formulation.",
        "facts": ["A low dose of a GLP-1 receptor agonist, with vitamins or amino acids", "Seven formulations, oral or injection", "Clinician consults, unlimited, at no extra cost", "Async review on a 12-week cycle, video any time", "Supplies and written instructions included", "Patient support 24 hours a day"],
        "journey": [
            ("Online intake", "You answer questions about your health, history and goals. A licensed clinician in your state reviews it, usually without a live appointment. A video visit is available on request and required for the first prescription in a few states."),
            ("First prescription", "If appropriate, the clinician chooses the formulation and form and prescribes a 4-week supply."),
            ("12-week reviews", "Every 12 weeks you update a short intake and the clinician reviews it. You can ask patient support for a video visit at any time."),
            ("Ongoing", "Refills ship every 4 weeks. For changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 to 74 with a body mass index over 20. The clinician makes the final decision on every intake.",
        "faq": [
            ("How is this different from the standard semaglutide or tirzepatide programs?", "The GLP-1 dose is lower, it is combined with other ingredients in one preparation, there are oral options, and the clinician reviews on a 12-week cycle rather than monthly. The clinician decides which program fits your intake."),
            ("Which formulation will I get?", "Your clinician chooses from seven, based on your intake. Options include oral and injectable forms with NAD+, B12, L-carnitine, inositol, magnesium, L-theanine, methionine or choline."),
            ("What does the price include?", "The medication, supplies, unlimited clinician consults, shipping, and patient support around the clock. There is no separate consultation or physician fee."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
    },
    {
        "slug": "nad", "name": "NAD+", "cat": "Vitality", "image": "products/nad.webp",
        "title": "NAD+ Online Visit: Injection, Nasal, Oral",
        "meta": "NAD+ injection, nasal spray or oral dropper. A licensed clinician decides. $229 every 4 weeks. Shipping included. Prescription required.",
        "lede": "Nicotinamide adenine dinucleotide, a coenzyme found in every cell, prepared as an injection, nasal spray or oral dropper by a licensed compounding pharmacy and prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Injection, nasal or oral", "Ships every 4 weeks"],
        "plans": [
            {"id": "monthly", "label": "Month to month", "price": "$229", "unit": "/4 wks", "note": "$229 every 4 weeks. Cancel any time."},
            {"id": "12week", "label": "3-month plan", "price": "$179", "unit": "/4 wks", "note": "$537 charged up front, shipped every 4 weeks."},
        ],
        "what_h": "What NAD+ is",
        "what": [
            "NAD+ is a coenzyme the body makes and uses in cellular energy metabolism. In this program it is prepared by a licensed compounding pharmacy as an injection, a nasal spray or an oral dropper, at a dose your clinician sets.",
            "Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. Whether NAD+ is appropriate for you is the clinician's decision.",
        ],
        "does": "NAD+ is a helper molecule found in all living things. As your cells break down sugars and fats, NAD+ picks up high-energy electrons and carries them to a part of the cell that makes usable energy. Then it goes back for more, so the same molecule is used again and again. Your body makes its own NAD+ from vitamin B3 and from tryptophan, an amino acid in food.",
        "facts": ["A helper molecule found in all living things", "Injection, nasal spray or oral dropper", "50 mg to 200 mg per dose, set by your clinician", "Supplies and written instructions included", "Clinician review at each refill", "Video visit on request, at no extra cost", "Patient support 24 hours a day"],
        "forms": [("Injection", "products/nad.webp", "A small self-injection under the skin. Supplies included."),
                  ("Nasal spray", "products/nad-nasal.webp", "A nasal spray. No needle."),
                  ("Oral dropper", "products/nad-oral.webp", "Drops taken by mouth. No needle.")],
        "journey": [
            ("Online intake", "You answer questions about your health, history and goals. A licensed clinician in your state reviews it, usually without a live appointment. A video visit is available on request and required for the first prescription in a few states."),
            ("First prescription", "If appropriate, the clinician prescribes a 4-week supply in the form that fits you."),
            ("Refill review at 3 to 4 weeks", "You update a short intake and the clinician reviews it before writing a 12-week refill."),
            ("12-week reviews", "Reviews continue every 12 weeks. Refills ship every 4 weeks. For changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 and over, per our Terms of Service. The clinician makes the final decision on every intake.",
        "faq": [
            ("Which form should I choose?", "Your clinician decides the form and dose from your intake. The injection, nasal spray and oral dropper deliver different amounts per dose."),
            ("Do I need labs?", "Not as a rule. Your clinician will tell you if labs are recommended for you."),
            ("What does the price include?", "The medication, supplies, clinician reviews, shipping, and patient support around the clock. There is no separate consultation or physician fee."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
    },
    {
        "slug": "glutathione", "name": "Glutathione", "cat": "Vitality", "image": "products/glutathione.webp",
        "title": "Compounded Glutathione, Online Visit",
        "meta": "Glutathione injection, a peptide of three amino acids. A licensed clinician decides. $145 every 4 weeks. Shipping included. Prescription required.",
        "lede": "Glutathione, a peptide made of three amino acids, prepared as an injection by a licensed compounding pharmacy and prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Injection", "Ships every 4 weeks"],
        "plans": [
            {"id": "monthly", "label": "Month to month", "price": "$145", "unit": "/4 wks", "note": "$145 every 4 weeks. Cancel any time."},
            {"id": "12week", "label": "3-month plan", "price": "$129", "unit": "/4 wks", "note": "$387 charged up front, shipped every 4 weeks."},
        ],
        "what_h": "What glutathione is",
        "what": [
            "Glutathione is a peptide made of three amino acids: glutamate, cysteine and glycine. The body makes it and uses it as an antioxidant inside cells. In this program it comes as an injection. Your clinician sets the dose, and a licensed compounding pharmacy prepares it to that prescription.",
            "Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. Whether glutathione is appropriate for you is the clinician's decision.",
        ],
        "does": "Glutathione is an antioxidant inside your cells. When cells make energy, they also release reactive molecules, even under normal conditions, and glutathione is one of the molecules that neutralizes them. The cell then recycles the used glutathione so it can work again. Your body makes its own glutathione from three amino acids.",
        "facts": ["An antioxidant your body makes inside its own cells", "Injection, with the dose set by your clinician", "Injection supplies and written instructions included", "Clinician review at each refill", "Video visit on request, at no extra cost", "Patient support 24 hours a day"],
        "journey": [
            ("Online intake", "You answer questions about your health, history and goals. A licensed clinician in your state reviews it, usually without a live appointment. A video visit is available on request and required for the first prescription in a few states."),
            ("First prescription", "If appropriate, the clinician prescribes a 4-week supply."),
            ("Refill review at 3 to 4 weeks", "You update a short intake and the clinician reviews it before writing a 12-week refill."),
            ("12-week reviews", "Reviews continue every 12 weeks. Refills ship every 4 weeks. For changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 and over, per our Terms of Service. The clinician makes the final decision on every intake.",
        "faq": [
            ("What form does it come in?", "An injection. Your clinician sets the dose from your intake, and the licensed pharmacy prepares it to that prescription. Your written instructions cover how to use it."),
            ("Do I need labs?", "Your clinician will tell you if labs are recommended for you."),
            ("What does the price include?", "The medication, clinician reviews, shipping, and patient support around the clock. There is no separate consultation or physician fee."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
    },
    {
        "slug": "sermorelin", "name": "Sermorelin", "cat": "Hormone support", "image": "products/sermorelin.webp",
        "title": "Compounded Sermorelin, Online Visit",
        "meta": "Compounded sermorelin injection. A licensed clinician decides. $229 every 4 weeks. Shipping included. Prescription required.",
        "lede": "A growth hormone-releasing hormone analog, prepared as an injection by a licensed compounding pharmacy and prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Injection", "Ships every 4 weeks"],
        "plans": [
            {"id": "monthly", "label": "Month to month", "price": "$229", "unit": "/4 wks", "note": "$229 every 4 weeks. Cancel any time."},
            {"id": "12week", "label": "3-month plan", "price": "$179", "unit": "/4 wks", "note": "$537 charged up front, shipped every 4 weeks."},
        ],
        "what_h": "What sermorelin is",
        "what": [
            "Sermorelin is a peptide analog of growth hormone-releasing hormone, the signal the body uses to prompt its own growth hormone release. It is given as a small injection under the skin at a dose your clinician sets.",
            "The compounded version is prepared by a licensed compounding pharmacy to your clinician's prescription. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy.",
        ],
        "does": "Your brain makes a hormone, called GHRH, whose job is to tell a gland at the base of the brain to release growth hormone. Sermorelin is a copy of the first 29 of that hormone's 44 amino acids. It attaches to receptors on that gland.",
        "facts": ["A copy of part of the hormone that signals growth hormone release", "500 to 600 mcg per dose, set by your clinician", "Injection supplies and written instructions included", "Clinician review at each refill", "Video visit on request, at no extra cost", "Patient support 24 hours a day"],
        "journey": [
            ("Online intake", "You answer questions about your health, history and goals. A licensed clinician in your state reviews it, usually without a live appointment. A video visit is available on request and required for the first prescription in a few states."),
            ("First prescription", "If appropriate, the clinician prescribes a 4-week supply."),
            ("Refill review at 3 to 4 weeks", "You update a short intake and the clinician reviews it before writing a 12-week refill."),
            ("12-week reviews", "Reviews continue every 12 weeks. Refills ship every 4 weeks. For changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 and over, per our Terms of Service. The clinician makes the final decision on every intake.",
        "faq": [
            ("Is sermorelin the same as growth hormone?", "No. Sermorelin is an analog of the releasing hormone, not growth hormone itself. Whether it is appropriate for you is the clinician's decision."),
            ("Do I need labs?", "Not as a rule. Your clinician will tell you if labs are recommended for you."),
            ("What does the price include?", "The medication, injection supplies, clinician reviews, shipping, and patient support around the clock. There is no separate consultation or physician fee."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
    },
]

# Nov 18 2026: sexual health and women's HRT. Their data lives in tools/draft_programs.py and joins the live site only
# when the slug is listed in draft_programs.LIVE. While LIVE is empty this build writes exactly what it did before.
def _load_drafts():
    import importlib.util
    spec = importlib.util.spec_from_file_location("draft_programs", ROOT / "tools" / "draft_programs.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_dp = _load_drafts()
LIVE_DRAFTS = [d for d in _dp.DRAFTS if d["slug"] in _dp.LIVE]
PROGRAMS += LIVE_DRAFTS

# The forms that need no injection, Nov 17 2026: (link, name, thumb, line). Used by the Treatments dropdown and the side panel.
NEEDLE_FREE = [("semaglutide.html#forms", "Semaglutide oral", "images/products/thumbs/semaglutide-oral.webp", "Taken by mouth daily"),
               ("nad.html#forms", "NAD+ nasal spray", "images/products/thumbs/nad-nasal.webp", "A nasal spray"),
               ("nad.html#forms", "NAD+ oral dropper", "images/products/thumbs/nad-oral.webp", "Drops taken by mouth"),
               ("microdosing.html", "Microdosing GLP‑1", "images/products/thumbs/microdosing-oral.webp", "Oral options, clinician picks")]

# The Treatments dropdown, one list per column; a column can hold more than one group.
# Needle-free added Nov 17 2026 at Dourado's request: the oral and nasal forms, each linking to its program.
MENU = [
    [("Weight", [("tirzepatide", "Tirzepatide", "images/products/thumbs/tirzepatide.webp", "Dual GIP / GLP-1 injection"),
                 ("semaglutide", "Semaglutide", "images/products/thumbs/semaglutide.webp", "GLP-1, injection or oral"),
                 ("microdosing", "Microdosing GLP‑1", "images/products/thumbs/microdosing.webp", "Low dose, oral or injection")])],
    [("Vitality", [("nad", "NAD+", "images/products/thumbs/nad.webp", "Injection, nasal or oral"),
                   ("glutathione", "Glutathione", "images/products/thumbs/glutathione.webp", "Injection")]),
     ("Hormone support", [("sermorelin", "Sermorelin", "images/products/thumbs/sermorelin.webp", "GHRH analog injection")])],
    [("Needle-free", NEEDLE_FREE)],
]
# Nov 25 2026: a launched draft joins its own section. A group already in the menu, such as Vitality, gets the program
# added to its list; a new group goes to the column in NEW_GROUP_COLUMN, which keeps the three columns about even.
NEW_GROUP_COLUMN = {"Hair": 0, "Sexual and women's health": 2}
for d in LIVE_DRAFTS:
    item = (d["slug"], d["name"], f"images/products/thumbs/{d['slug']}.webp", d["chips"][1])
    group = d.get("group", "Sexual and women's health")
    found = [items for column in MENU for name, items in column if name == group]
    if found:
        found[0].append(item)
    else:
        MENU[NEW_GROUP_COLUMN[group]].append((group, [item]))


# Billing period, Nov 20 2026. The partner's prices are per 4 weeks: a 3-month plan is 3 charges' worth and a 52-week plan 13,
# so a month to month plan is charged 13 times a year. One place for the words, so no page says "a month".
PERIOD = "every 4 weeks"
PERIOD_NB = "every 4&nbsp;weeks"
CHARGES_PER_YEAR = 13


def monthly_price(p):
    """The month to month price, read from the monthly plan so it is never typed twice. It is charged every 4 weeks,
    13 times a year, per the partner's proposal, so every label says "every 4 weeks", never "a month" (Nov 20 2026). Nov 20 2026: OpenLoop wrote that
    Agile prices are fixed and partners cannot change them, so the site shows OpenLoop's price only, with no first month
    price and no price slash. Dourado's OK the same day."""
    return next(x for x in p["plans"] if x["id"] == "monthly")["price"]


def from_(p):
    """Nov 25 2026: a program whose month to month price depends on the option prescribed, such as hair, marks its plans
    with "from", and every price line then reads From $65. Returns the word with its space, or nothing."""
    m = next((x for x in p["plans"] if x["id"] == "monthly"), None)
    return "From " if m and m.get("from") else ""


def price_line(p):
    """One short price line for menus and cards, read from the plan data so no price is typed twice. Monthly programs
    show the month to month price. A single plan billed every few weeks shows the month and the charge, per vc-reviewer
    Nov 18 2026. Programs sold by the pack show the lowest pack price."""
    if any(x["id"] == "monthly" for x in p["plans"]):
        return f"{from_(p)}{monthly_price(p)} {PERIOD}"
    first = p["plans"][0]
    m = re.match(r"^(\$\d+) charged every (\d+ weeks)", first["note"])
    if len(p["plans"]) == 1 and m:
        return f'{first["price"]} per 4 weeks, billed {m.group(1)} every {m.group(2)}'
    assert all(x["unit"] == "/pack" for x in p["plans"]), p["slug"]
    return f'From ${min(int(x["price"].lstrip("$")) for x in p["plans"])} a pack'


def prepaid(pl):
    """A plan charged up front for 12 weeks: the program's own, or a form's own such as Semaglutide oral."""
    return pl["id"] == "12week" or bool(pl.get("of"))


def saving(p, pl=None):
    """Nov 20 2026, Dourado: what the 3-month plan saves against month to month over the same 12 weeks, in whole
    dollars: three month to month charges minus the up-front charge. None when a program lacks either plan or the
    3-month plan costs no less. Shown in dollars, not a percentage: the dollar figure is the larger number on every
    program, and it is exact."""
    m = next((x for x in p["plans"] if x["id"] == (pl["of"] if pl and pl.get("of") else "monthly")), None)
    w = pl if pl and pl.get("of") else next((x for x in p["plans"] if x["id"] == "12week"), None)
    up = w and re.match(r"^\$(\d+) charged up front", w["note"])
    if not (m and up):
        return None
    n = 3 * int(m["price"].lstrip("$")) - int(up.group(1))
    return n if n > 0 else None


def save_line(p, basis=False, pl=None):
    """The words that go with the saving. The cards use the short line, where the month to month price sits right
    above it; the Start page row and the program page note name the basis, as vc-reviewer advised Nov 20 2026."""
    n = saving(p, pl)
    if not n:
        return ""
    return f"Save ${n} over 12 weeks compared with month to month." if basis else f"Save ${n} over 12 weeks."


RENEWS = "Renews unless cancelled at least 72 hours before the renewal date."  # vc-reviewer Dec 8 2026: the renewal sits in the plan's own note


def week12_note(pl):
    """Dec 8 2026, Dourado: the plan is named the 3-month plan, so its note says first that it is 12 weeks, as
    COMPLIANCE.md asks wherever the plan is sold. A note that already opens with 12 weeks is left as written."""
    if not prepaid(pl) or pl["note"].startswith("12 weeks"):
        return pl["note"]
    return "12 weeks. " + pl["note"]


def best_value(p, pl):
    """Dec 8 2026, Dourado asked for a Best value badge or something like it on the 3-month plan. vc-reviewer blocked
    Best value the same day, since the 24 and 52 week plans shown at intake cost less per 4 weeks, so the badge states the
    saving from the plan data instead."""
    return f' <em class="plan-badge">Save ${saving(p, pl)}</em>' if prepaid(pl) and saving(p, pl) else ""


def best_value_start(p, pl):
    """On a Start page every plan shown is for one form, so that form's 3-month plan carries the badge."""
    return best_value(p, pl)


def plan_note(p, pl):
    """A plan's note for the program page price box; the 3-month plan's note ends with what it saves."""
    return week12_note(pl) + (f" {RENEWS}" if prepaid(pl) else "") + (f" {save_line(p, True, pl)}" if prepaid(pl) and save_line(p, True, pl) else "")


def week12_line(p, oral=True):
    """The 3-month plan line on program cards, read from the plan data, plus the oral form price where there is one."""
    w = next(x for x in p["plans"] if x["id"] == "12week")
    if w.get("from"):
        return f'3-month plan, 12 weeks, from {w["price"]} per 4 weeks, from {p["tiers"][0][2]} up front. {RENEWS}'
    up = re.match(r"^(\$\d+) charged up front", w["note"]).group(1)
    return f'3-month plan {w["price"]} per 4 weeks, {up} up front.' + (f" {save_line(p)}" if save_line(p) else "") + f" {RENEWS}" + ("".join(f' Oral form {x["price"]} {PERIOD}.' for x in p["plans"] if x["id"] == "oral") if oral else "")


def form12_line(p, of):
    """Dec 8 2026: the 3-month plan line for a form with its own prices, such as Semaglutide oral, read from its plan."""
    w = next((x for x in p["plans"] if x.get("of") == of), None)
    if not w:
        return ""
    up = re.match(r"^(\$\d+) charged up front", w["note"]).group(1)
    return f'3-month plan {w["price"]} per 4 weeks, {up} up front.' + (f" {save_line(p, pl=w)}" if save_line(p, pl=w) else "") + f" {RENEWS}"


def injection(p):
    """Semaglutide has an oral form at a different price, so its injection prices say injection."""
    return ", injection" if any(x["id"] == "oral" for x in p["plans"]) else ""


def price_html(p):
    """price_line with the price slash, for the menu cards."""
    if any(x["id"] == "monthly" for x in p["plans"]):
        return f"{from_(p)}{monthly_price(p)} {PERIOD_NB}{injection(p)}"
    return price_line(p)


def tcard_price(p):
    """The price on a program card, home page and pricing page alike."""
    return f'<span class="tcard-price">{from_(p)}{monthly_price(p)} <small>{PERIOD}{injection(p)}</small></span>'


def prod_srcset(rel, prefix, sizes):
    """Nov 17 2026: product photos come in a sharpened 1200 master and an 800 copy, both made from the full-size
    original in assets-in. The browser picks the smaller one on small screens so no card is soft from heavy scaling."""
    stem = rel[:-5] if rel.endswith(".webp") else rel
    if not (ROOT / "public" / "images" / f"{stem}-800.webp").exists():
        return ""
    w = img_size(f"{stem}.webp")[0]
    return f' srcset="{prefix}images/{stem}-800.webp 800w, {prefix}images/{stem}.webp {w}w" sizes="{sizes}"'


# Home tiles show at about 250 px wide; program page tiles at up to 370 px.
TILE_SIZES = "(max-width:700px) 40vw, 260px"
TILE_SIZES_WIDE = "(max-width:700px) 40vw, 380px"


def tile_img(rel, prefix, sizes=TILE_SIZES):
    """Nov 18 2026: form tiles use photos already cropped and sized for the tile, made by tools/prepare_images.py, so the
    browser never zooms or shrinks them hard. Returns the src, srcset, sizes, width and height attributes."""
    stem = rel[:-5].split("/")[-1]
    base = f"{prefix}images/products/tiles/{stem}"
    if not (ROOT / "public" / "images" / "products" / "tiles" / f"{stem}-600.webp").exists():
        w, h = img_size(rel)
        return f'src="{prefix}images/{rel}"{prod_srcset(rel, prefix, sizes)} width="{w}" height="{h}"'
    return (f'src="{base}-600.webp" srcset="{base}-300.webp 300w, {base}-450.webp 450w, {base}-600.webp 600w, {base}-900.webp 900w" '
            f'sizes="{sizes}" width="600" height="800"')


PRODUCT_NOTE = "Product images are illustrations. Your medication is prepared and labeled by a licensed pharmacy and may look different."


def art_photo(rel, alt, prefix="", eager=False, note=""):
    """A wide photo for an article or page, Nov 17 2026. rel is the image path under public/images without .webp.
    Returns nothing until the file exists, so a slot can wait for its Gemini image. A -800 copy, when present, serves phones."""
    if not (ROOT / "public" / "images" / f"{rel}.webp").exists():
        return ""
    w, h = img_size(f"{rel}.webp")
    small = (ROOT / "public" / "images" / f"{rel}-800.webp").exists()
    srcset = f' srcset="{prefix}images/{rel}-800.webp 800w, {prefix}images/{rel}.webp {w}w" sizes="(max-width:800px) 92vw, 760px"' if small else ""
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    cap = f'<figcaption class="img-note">{note}</figcaption>' if note else ""
    return f'<figure class="art-photo"><img src="{prefix}images/{rel}.webp"{srcset} width="{w}" height="{h}" alt="{alt}" {load} decoding="async" />{cap}</figure>'


MENU_BUTTON = '<button class="menu-btn" id="menuBtn" aria-controls="sidePanel" aria-expanded="false"><span class="menu-btn-bars" aria-hidden="true"><span></span><span></span></span>Menu</button>'

GOALS = [("weight", "Weight", "Tirzepatide, Semaglutide, Microdosing GLP-1"),
         ("vitality", "Vitality", "NAD+, Glutathione"),
         ("hormone", "Hormone support", "Sermorelin")]


GOAL_THUMB = {"weight": "tirzepatide", "vitality": "nad", "hormone": "sermorelin"}  # Nov 17 2026: one vial fills the small tile


# Dec 1 2026: the home page is one chooser, a card per group that filters the program cards under it. A launched draft
# brings its group with it, so the home cards, the slide-in menu and the goal band all read the groups from here.
# With no live drafts nothing below changes the three groups above.
def goal_key(name):
    """Weight -> weight, Hormone support -> hormone, Sexual and women's health -> sexual."""
    return re.split(r"[^a-z]+", name.lower())[0]


def group_of(p):
    """The group a program is listed under: its own "group", or the first word group of its "cat"."""
    first = p["cat"].split(",")[0].strip()
    return p.get("group") or (first if first in ("Weight", "Vitality", "Hormone support") else "Sexual and women's health")


for _d in LIVE_DRAFTS:
    _g = group_of(_d)
    if _g not in [name for _, name, _ in GOALS]:
        GOALS.append((goal_key(_g), _g, ""))
        GOAL_THUMB[goal_key(_g)] = _d["slug"]
    # Dec 1 2026: a goal's small picture comes from the first program in the group that has one. Sexual Health has no
    # picture for now, so its group shows the Women's HRT one.
    elif not (ROOT / "public" / "images" / "products" / "thumbs" / f"{GOAL_THUMB[goal_key(_g)]}.webp").exists():
        GOAL_THUMB[goal_key(_g)] = _d["slug"]
# Dec 1 2026, Dourado, from the Hims home page: weight first, then sexual health, hair, hormone support, then the rest.
GOAL_ORDER = ["weight", "sexual", "hair", "hormone", "vitality"]
GOALS.sort(key=lambda t: GOAL_ORDER.index(t[0]) if t[0] in GOAL_ORDER else len(GOAL_ORDER))
if LIVE_DRAFTS:
    GOALS = [(g, name, ", ".join(p["name"] for p in PROGRAMS if group_of(p) == name)) for g, name, _ in GOALS]


def panel_thumb(p, prefix):
    """The program's small photo, or the logo mark until that photo exists."""
    if (ROOT / "public" / "images" / "products" / "thumbs" / f"{p['slug']}.webp").exists():
        return f'<img src="{prefix}images/products/thumbs/{p["slug"]}.webp" width="216" height="216" alt="" loading="lazy" />'
    return f'<img class="panel-logo" src="{prefix}logo-mark.svg" width="119" height="128" alt="" loading="lazy" />'


def card_img(name, prefix):
    """A product cut-out from tools/make_card_cutouts.py, clear around the product, or the logo mark until one exists."""
    f = ROOT / "public" / "images" / "products" / f"card-{name}.webp"
    if not f.exists():
        return f'<img class="panel-logo" src="{prefix}logo-mark.svg" width="119" height="128" alt="" loading="lazy" />'
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(f)],
                         capture_output=True, text=True).stdout.strip().split(",")
    return f'<img src="{prefix}images/products/card-{name}.webp" width="{out[0]}" height="{out[1]}" alt="" loading="lazy" />'


def side_panel(prefix):
    """The slide-in menu. Nov 30 2026, second pass the same night: Dourado saw that a row per program would crowd once
    more programs launch. So the menu lists categories, one row each with a product cut-out, and a category opens in
    place to show its programs and prices; only one is open at a time. A program appears under the category named
    first in its "cat", so a new program joins the menu from the program data alone. Needle-free is one row. The same
    on every page; prefix is '' at the root and '../' one level down."""
    cats = []
    for g, name, sub in GOALS:
        mine = [p for p in PROGRAMS if group_of(p) == name]
        rows = "".join(f'<a class="panel-row" href="{prefix}programs/{p["slug"]}.html">{card_img(p["slug"], prefix)}'
                       f'<span><b>{p["name"]}</b><small>{price_html(p)}</small></span></a>' for p in mine)
        cats.append(f'<details class="panel-cat" name="panel-cat"><summary>{card_img(GOAL_THUMB[g], prefix)}'
                    f'<span><b>{name}</b><small>{sub}</small></span><i aria-hidden="true"></i></summary>'
                    f'<div class="panel-rows">{rows}</div></details>')
    links = [("how-it-works.html", "How it works"), ("pricing.html", "Pricing"), ("learn.html", "Learn"), ("clinicians.html", "Clinicians"),
             ("faq.html", "FAQ"), ("about.html", "About"), ("contact.html", "Contact")]
    more = "".join(f'<a href="{prefix}{h}">{t}</a>' for h, t in links)
    return (f'<!-- panel:start -->\n  <div class="panel-overlay" id="panelOverlay" hidden></div>\n'
            f'  <aside class="panel" id="sidePanel" role="dialog" aria-modal="true" aria-label="Menu" aria-hidden="true" hidden>\n'
            f'    <div class="panel-head"><span class="panel-title">Menu</span><button type="button" class="panel-close" id="panelClose" aria-label="Close menu">&#215;</button></div>\n'
            f'    <a href="/#goals" class="btn btn-primary btn-block panel-find" data-find>Find your program</a>\n'
            f'    <p class="panel-kicker">Programs</p><div class="panel-cats">{"".join(cats)}'
            f'<a class="panel-cat-link" href="/#noneedle">{card_img("nad-nasal", prefix)}<span><b>Needle-free options</b><small>Oral and nasal forms</small></span></a></div>\n'
            f'    <p class="panel-kicker">More</p><nav class="panel-links" aria-label="Pages">{more}</nav>\n'
            f'    <div class="panel-foot">'
            f'<p>Prescription required. A licensed clinician reviews your intake and decides what is appropriate for you.</p>'
            f'<p>{PRODUCT_NOTE}</p></div>\n'
            f'  </aside>\n  <!-- panel:end -->')


def goal_band(prefix):
    """The chooser's first question at the foot of a page, Nov 17 2026: three goal rows that open step 2 of the home
    chooser, and one button for the rest. Not on the home page, which has the chooser itself, and not on legal pages."""
    goals = "".join(
        f'<li><a href="/#goals-{g}" data-pick-goal="{g}"><img src="{prefix}images/products/thumbs/{GOAL_THUMB[g]}.webp" width="216" height="216" alt="" loading="lazy" />'
        f'<span><b>{name}</b><small>{sub}</small></span><i aria-hidden="true"></i></a></li>' for g, name, sub in GOALS)
    return (f'<!-- goalband:start -->\n    <section class="section goal-band on-cream" aria-labelledby="goalBandTitle">\n      <div class="container">\n'
            f'        <h2 id="goalBandTitle">What are you here for?</h2>\n'
            f'        <p class="goal-band-sub">Pick a goal to see its programs and prices. A licensed clinician decides what is appropriate.</p>\n'
            f'        <ol class="hero-menu goal-band-menu" aria-label="Choose a goal">{goals}</ol>\n'
            f'        <a href="/#goals" class="btn btn-ghost" data-find>Not sure? Find your program</a>\n'
            f'      </div>\n    </section>\n    <!-- goalband:end -->')


def mega_menu(prefix):
    """The Treatments dropdown. prefix is '' on the home page and '../' on program pages."""
    cols = []
    for column in MENU:
        groups = []
        for cat, items in column:
            rows = []
            for slug, name, img, sub in items:
                href = slug if slug.endswith(".html") or ".html#" in slug else f"{slug}.html"
                # Nov 30 2026: the product cut-out, as in the slide-in menu, where one exists; the square photo until then
                cut = ROOT / "public" / "images" / "products" / f"card-{Path(img).stem}.webp" if img else None
                thumb = card_img(Path(img).stem, prefix).replace("<img ", '<img class="mega-cut" ') if cut and cut.exists() else f'<img src="{prefix}{img}" alt="" width="54" height="54" loading="lazy" />' if img and (ROOT / "public" / img).exists() else f'<img class="mega-tile" src="{prefix}logo-mark.svg" alt="" width="119" height="128" loading="lazy" />'
                rows.append(f'<a class="mega-item" href="{prefix}programs/{href}">{thumb}<span><b>{name}</b><small>{sub}</small></span></a>')
            groups.append(f'<h4>{cat}</h4>{"".join(rows)}')
        cols.append(f'<div class="mega-col">{"".join(groups)}</div>')
    # Nov 19 2026: a plain disclosure, not role="menu"; script.js keeps aria-expanded true to what is shown and closes it on Escape.
    return (f'<div class="nav-item has-mega"><a href="/#treatments" aria-expanded="false">Treatments</a>'
            f'<div class="mega">{"".join(cols)}'
            f'<div class="mega-col mega-cta"><h4>Not sure?</h4><p>Pick a goal to see its programs and prices. A licensed clinician reviews your intake and decides what is appropriate.</p>'
            f'<a class="btn btn-primary btn-sm" href="/#goals">Find your program</a><p class="mega-note">{PRODUCT_NOTE}</p></div></div></div>')


GA = """  <script async src="https://www.googletagmanager.com/gtag/js?id=G-B2PQL4DLF8"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-B2PQL4DLF8');
  </script>"""

GLYPH = """<svg class="node-glyph" style="width:150px;height:150px" viewBox="0 0 80 80" fill="none" stroke="#0C8F72" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="40" cy="40" r="22"/><circle cx="40" cy="40" r="5" fill="#57D9B6" stroke="none"/><path d="M40 18v6M40 56v6M18 40h6M56 40h6"/><circle cx="24" cy="24" r="2.6" fill="#57D9B6" stroke="none"/><circle cx="56" cy="24" r="2.6" fill="#57D9B6" stroke="none"/><circle cx="24" cy="56" r="2.6" fill="#57D9B6" stroke="none"/><circle cx="56" cy="56" r="2.6" fill="#57D9B6" stroke="none"/></svg>"""

TRUST = """    <div class="trust-bar">
      <div class="container trust-items">
        <span>Licensed clinicians in all 50 states</span>
        <span>Licensed compounding pharmacies</span>
        <span>Secure intake on our partner's platform</span>
        <span>Shipping included, no hidden fees</span>
      </div>
    </div>"""

DISCLAIMER = "Prescription required. Starting a visit is not a guarantee of treatment. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. Individual results vary. Not appropriate for everyone. Your clinician decides whether this program is appropriate for you."


def intake_key(p):
    return "nad+" if p["slug"] == "nad" else p["slug"]


# What the patient picks, Nov 19 2026, Dourado: "they need to be able to select what they want because it goes to that
# link of what they want." Each form card opens its own Start page, and each Start page carries its own intake link
# key, so when OpenLoop sends one link per form it drops straight in. Suffix "" is the program's own Start page.
# Values: the Start page suffix, the words for "You told us you prefer ...", and the plan whose price that page shows.
FORM_CHOICES = {
    # The program's own Start page carries no "You told us you prefer" line: most visitors reach it without picking a form,
    # per vc-reviewer Nov 19 2026, so only the pages a real choice leads to name the choice.
    "semaglutide": {"Injection": ("", "", "monthly"), "Oral": ("oral", "the oral form", "oral")},
    "nad": {"Injection": ("", "", "monthly"), "Nasal spray": ("nasal", "the nasal spray", "monthly"),
            "Oral dropper": ("oral", "the oral dropper", "monthly")},
}


def start_slug(p, suffix=""):
    return p["slug"] + (f"-{suffix}" if suffix else "")


def choices(p):
    """(suffix, words, plan id, image) for every form of a program that has form choices, the default form first."""
    out = []
    for name, img, _ in p.get("forms", []):
        suffix, words, plan = FORM_CHOICES[p["slug"]][name]
        out.append((suffix, words, plan, img))
    return out


def pb_thumb(p):
    """Nov 19 2026: the small product photo beside the price, shown on phones only so the first screen carries
    the product, the price and the Start button. The large photo further down keeps the alt text and the image note."""
    # Nov 19 2026, Dourado: the whole product, not a label crop, since the price box has the height for it.
    if (ROOT / "public" / "images" / "products" / "thumbs" / f"{p['slug']}-full.webp").exists():
        return f'<img class="pb-thumb" src="../images/products/thumbs/{p["slug"]}-full.webp" width="312" height="416" alt="" />'
    return ""


def plan_thumb(p, pl):
    """A plan with its own form photo, such as Semaglutide oral, swaps the phone thumbnail when it is chosen."""
    thumbs = ROOT / "public" / "images" / "products" / "thumbs"
    if not (thumbs / f"{p['slug']}-full.webp").exists():
        return ""
    own = f"{p['slug']}-{pl.get('of', pl['id'])}-full.webp"
    return f' data-thumb="../images/products/thumbs/{own if (thumbs / own).exists() else p["slug"] + "-full.webp"}"'


def plan_bar(p, pl):
    """What the phone bar shows when this plan is selected, Nov 20 2026: the bar follows the plan, so a patient comparing
    plans never sees the month to month price beside a 12-week choice. Every figure is read from the plan."""
    forms = {plan: label for suffix, label, plan, _ in choices(p) if suffix and plan != p["plans"][0]["id"]}
    if pl["id"] in forms:
        inner = f'<b>{pl["price"]} {PERIOD_NB}</b><small>{p["name"]}, {pl["label"].split(",")[0].lower()} form</small>'
    elif prepaid(pl) and pl.get("from"):
        inner = f'<b>From {pl["price"]} per 4&nbsp;weeks</b><small>3-month plan, charged up front</small>'
    elif prepaid(pl) and re.match(r"^(\$\d+) charged up front", pl["note"]):
        up = re.match(r"^(\$\d+) charged up front", pl["note"]).group(1)
        inner = f'<b>{pl["price"]} per 4&nbsp;weeks</b><small>{"Oral, " if pl.get("of") == "oral" else ""}3-month plan, {up} up front</small>'
    else:
        s = mcta_price(p)
        inner = s[len('<span class="mcta-price">'):-len("</span>")]
    return f' data-bar="{html.escape(inner, quote=True)}"'


def start_plans(p, suffix="", plan_id=None):
    """Nov 20 2026, Dourado: the plans a patient picks between on a Start page. A plan tied to another form, such as
    Semaglutide oral, is left out because that form has its own Start page, and that form's page has no picker since
    it has one plan. A form sold at the program's own plans, such as the NAD+ nasal spray, gets the same picker; the
    pricing page already lists the 3-month plan on those form cards."""
    if p.get("no_pick"):
        return []
    # Dec 8 2026: a form with its own plans, such as Semaglutide oral with its 3-month plan, gets a picker of those.
    if suffix and plan_id not in (None, p["plans"][0]["id"]):
        out = [pl for pl in p["plans"] if plan_id in (pl["id"], pl.get("of"))]
        return out if len(out) > 1 else []
    tied = {plan for sfx, _, plan, _ in choices(p) if sfx and plan != p["plans"][0]["id"]}
    out = [pl for pl in p["plans"] if pl["id"] not in tied and pl.get("of") not in tied]
    return out if len(out) > 1 else []


def plan_row(pl):
    """The price words and the note for one plan row on a Start page, both read from the plan. Nov 25 2026: a plan
    marked from, such as hair, prints From and keeps its whole note."""
    if pl.get("from"):
        return f'From {pl["price"]} {"per 4&nbsp;weeks" if pl["id"] == "12week" else PERIOD_NB}', pl["note"]
    if prepaid(pl) and re.match(r"^\$\d+ charged up front", pl["note"]):
        return f'{pl["price"]} per 4&nbsp;weeks', pl["note"]
    lead = f'{pl["price"]} {PERIOD}. '
    if pl["note"].startswith(lead):
        return f'{pl["price"]} {PERIOD_NB}', pl["note"][len(lead):]
    # Dec 8 2026: a form's month to month note, "$259 every 4 weeks for the oral form, taken by mouth daily. ...".
    form = f'{pl["price"]} {PERIOD} for the oral form, '
    if pl["note"].startswith(form):
        rest = pl["note"][len(form):]
        return f'{pl["price"]} {PERIOD_NB}', rest[0].upper() + rest[1:]
    return f'{pl["price"]}{pl["unit"]}', pl["note"]


def price_tiers(p, tag="h2", pick=False):
    """Dec 1 2026, Dourado found the hair prices confusing: four prices in one sentence and nothing saying what moves
    the price. This is the plain list: one row per price, the options at that price under it, read from the program's
    "tiers". Programs with one price have no tiers and get nothing."""
    if not p.get("tiers"):
        return ""
    # Dec 1 2026, Dourado: on the Start page the plan picker and the list did not line up, the picker said From $65 while
    # the list showed every price for both plans. With pick, each row carries both plans' prices and the page shows the
    # one for the plan picked above it, by a style rule, no script.
    def price(m, w, up):
        if pick:
            return (f'<div class="tier-m"><b>{m}</b> <span>{PERIOD_NB}</span><small>Month to month</small></div>'
                    f'<div class="tier-w"><b>{w}</b> <span>per 4&nbsp;weeks</span><small>3-month plan, {up} charged up front</small></div>')
        return f'<b>{m}</b> <span>{PERIOD_NB}</span><small>3-month plan: {w} per 4&nbsp;weeks, {up} up front</small>'
    rows = "".join(
        f'<li><div class="tier-price">{price(m, w, up)}</div>'
        f'<div class="tier-what">{f"<b>{label}</b>" if label else ""}<ul>{"".join(f"<li>{o}</li>" for o in opts)}</ul></div></li>'
        for m, w, up, label, opts in p["tiers"])
    return (f'<div class="tiers{" tiers-pick" if pick else ""}"><{tag}>What sets your price</{tag}>'
            f'<p class="tiers-lede">Your price depends on the option your clinician prescribes. Each option is listed below under its price.</p>'
            f'<ul class="tier-list">{rows}</ul>'
            + (f'<p class="tiers-note">{p["tiers_note"]}</p>' if p.get("tiers_note") else "") + '</div>')


def plan_param(p, pl):
    """A plan the Start page can show as picked gets its id carried there in the link, so a plan chosen on the program
    page is the one selected on the Start page. The first plan is the default and needs nothing."""
    picks = start_plans(p)
    return f' data-plan-param="{pl["id"]}"' if pl in picks[1:] or pl.get("of") else ""


def plan_start(p, pl):
    """A plan tied to its own form, such as Semaglutide oral, sends every Start button on the page to that form's
    Start page, and the phone bar shows that plan's price. Other programs get nothing extra."""
    forms = {plan: suffix for suffix, _, plan, _ in choices(p) if suffix and plan != p["plans"][0]["id"]}
    if not forms:
        return ""
    suffix = forms.get(pl.get("of", pl["id"]), "")
    return f' data-start-href="../start/{start_slug(p, suffix)}.html"'


def pb_points(p):
    """Nov 19 2026: three short answers under the Start button, the most common worry first, each line taken from
    copy already on the site. Draft programs keep only the clinician line until OpenLoop confirms refund and shipping."""
    pts = ["One price with shipping. No consultation fee.",
           "A licensed clinician decides what is appropriate.",
           "Full refund if not medically eligible."]
    sw = p.get("swaps") or []
    # a line drops only when a swap actually removes that wording, vc-reviewer Nov 25 2026
    if any("hipping" in a and "hipping" not in b for a, b in sw):
        pts = [x for x in pts if "shipping" not in x]
    if any("efund" in a and "efund" not in b for a, b in sw):
        pts = [x for x in pts if "refund" not in x]
    return '<ul class="pb-points">' + "".join(f'<li><span class="check" aria-hidden="true">✓</span> {x}</li>' for x in pts) + "</ul>"


def start_button(p, cls="btn btn-primary", prefix="../"):
    """Every Start your visit button leads to the program's Start page, never straight to the intake."""
    return f'<a class="{cls}" href="{prefix}start/{p["slug"]}.html" data-start="{p["slug"]}">Start your visit</a>'


def mcta_price(p):
    """Phone bar price: two short lines so the full price always shows."""
    first = p["plans"][0]
    if first["id"] == "monthly":
        return f'<span class="mcta-price"><b>{from_(p)}{first["price"]} {PERIOD_NB}</b><small>{p["name"]}{injection(p)}</small></span>'
    line = price_line(p)
    if ", billed " in line:
        a, b = line.split(", ", 1)
        return f'<span class="mcta-price"><b>{a}</b><small>{b}</small></span>'
    if line.startswith("From "):
        return f'<span class="mcta-price"><b>{line}</b><small>{p["name"]}</small></span>'
    return f'<span class="mcta-price"><b>{first["price"]}{first["unit"]}</b><small>{p["name"]}</small></span>'


def render(p):
    """The finished program page: the template, then the program's line swaps, then its safety block when it has one."""
    s = page(p)
    for a, b in p.get("swaps", []):
        s = s.replace(a, b)
    if p.get("safety"):
        block = f'''    <section class="section blk" id="safety">
      <div class="container">
        <div class="blk-card blk-card-mint">
          <h2>Important safety information</h2>
          <p>{p["safety"]}</p>
        </div>
      </div>
    </section>

'''
        assert s.count('    <section class="please-note">') == 1
        s = s.replace('    <section class="please-note">', block + '    <section class="please-note">', 1)
    return s


def render_start(p, choice=None):
    """The finished Start page, with the program's line swaps."""
    s = start_page(p, choice)
    for a, b in p.get("swaps", []):
        s = s.replace(a, b)
    return s


# Top of each program page, Nov 30 2026, the layered style Dourado approved: one picture end to end, the program name in
# spaced capitals between the backdrop and the product. Pictures come from tools/make_program_hero.py. The number is
# the width of the name in capitals, in ems of the headline font, measured in the browser; the page uses it to size
# and space the name so it runs across the picture. A program without pictures keeps the older two-column top.
HERO_W = {"tirzepatide": 6.01, "semaglutide": 6.97, "microdosing": 10.68, "nad": 2.81, "glutathione": 6.92, "sermorelin": 6.46}
# Dec 1 2026: the six newer programs, measured the same way, so their pages carry the same top as the first six.
HERO_W.update({"sexual-health": 7.76, "womens-hrt": 7.09, "b12": 3.78, "l-carnitine": 6.38, "hair-men": 8.54, "hair-women": 10.41})


# Forms picture per program: where the row of products starts and ends, in percent of the width, and the height of
# the phone picture, all printed by tools/make_needlefree_hero.py.
FORMS_SPAN = {"semaglutide": (29.42, 70.58, 1320), "nad": (22.40, 77.60, 1016)}


APOS_TUCK = 0.26   # must match .phero .apos in public/styles.css: .14em on the left, .12em on the right; tightened twice Dec 1 2026


def hero_stage(p, tag="h1", pic=None):
    """tag: h1 on a program page. A Start page has its own h1, so there the name is a p with the same look."""
    # pic: a form's own picture, such as semaglutide-oral on its Start page; the name and its width stay the program's
    slug = p["slug"]; shot = pic or slug
    img = ROOT / "public" / "images" / "products"
    if slug not in HERO_W or not (img / f"phero-{shot}-1600-front.webp").exists():
        return ""
    def pic(suffix, alt, extra):
        return (f'<picture><source media="(max-width:700px)" srcset="../images/products/phero-{shot}-phone-800{suffix}.webp" width="800" height="800" />'
                f'<img src="../images/products/phero-{shot}-1600{suffix}.webp" width="1600" height="640" alt="{alt}"{extra} /></picture>')
    # NAD+ is centred on its A, so the plus sign hangs to the right; the page balances it with room on the left
    lead = " lead-plus" if p["name"].endswith("+") else ""
    width = HERO_W[slug] + (0.642 if lead else 0)
    # Dec 1 2026, Dourado: the apostrophe in WOMEN'S stood in a wide gap. The style sheet pulls its neighbours in by
    # APOS_TUCK ems in all, so the name is that much narrower and the measured width drops with it.
    apos = p["name"].count("'")
    width -= APOS_TUCK * apos
    name = p["name"].replace("'", '<span class="apos">\'</span>')
    return (f'<div class="phero{lead}" style="--w:{width:.2f};--n:{len(p["name"]) + (1 if lead else 0)}">'
            + pic("", f'Illustration: {p.get("image_alt", p["name"])}', ' fetchpriority="high"')
            + (f'<h1>{name}</h1>' if tag == "h1" else f'<p class="phero-name">{name}</p>')
            + pic("-front", "", ' aria-hidden="true"') + '</div>'
            + '<div class="container"><p class="img-note phero-note">Product images on this page are illustrations. Your medication is prepared and labeled by a licensed pharmacy and may look different.</p></div>')


def page(p):
    stage = hero_stage(p)
    media = f'<img class="tcard-photo" src="../images/{p["image"]}"{prod_srcset(p["image"], "../", "(max-width:900px) 92vw, 560px")} width="{img_size(p["image"])[0]}" height="{img_size(p["image"])[1]}" alt="Illustration: {p["name"]}" fetchpriority="high" />' if p["image"] and (ROOT / "public" / "images" / p["image"]).exists() else '<img class="brand-tile" src="../logo-mark.svg" alt="" width="119" height="128" />'
    plans = "\n".join(
        f'''          <label class="plan-option">
            <input type="radio" name="plan" value="{pl["id"]}" data-price="{"From " if pl.get("from") else ""}{pl["price"]}" data-unit="{pl["unit"]}" data-note="{plan_note(p, pl)}"{plan_thumb(p, pl)}{plan_start(p, pl)}{plan_bar(p, pl)}{plan_param(p, pl)}{" checked" if i == 0 else ""} />
            <span class="plan-name">{pl["label"]}{best_value(p, pl)}</span><span class="plan-amt">{"From " if pl.get("from") else ""}{pl["price"]}{pl["unit"]}</span>
          </label>''' for i, pl in enumerate(p["plans"]))
    first = p["plans"][0]
    chips = "".join(f'<li class="chip"><span class="dot"></span> {c}</li>' for c in p["chips"])
    facts = "".join(f'<li><span class="check">✓</span> {f}</li>' for f in p["facts"])
    journey = "".join(
        f'''            <li><span class="hiw-num">{i}</span><div><b>{h}</b><p>{t}</p></div></li>''' for i, (h, t) in enumerate(p["journey"], 1))
    faq = "".join(
        f'''          <details class="faq-item">
            <summary>{q}</summary>
            <div class="faq-body"><p>{a}</p></div>
          </details>''' for q, a in p["faq"])
    what = "".join(f"<p>{x}</p>" for x in p["what"])
    # What it does in the body, Nov 30 2026. Wording and sources: docs/what-it-does-drafts-nov30.md, passed by
    # vc-reviewer on wording and sources. Physiology of the molecule only, never an outcome for the patient.
    does = ""
    if p.get("does"):
        does = f'''
    <section class="section blk prog-does">
      <div class="container">
        <div class="blk-card prog-does-card">
          <h2>What it does in the body</h2>
          <p>{p["does"]}</p>
          <p class="prog-does-note">{p.get("does_note", DOES_NOTE)}</p>
        </div>
      </div>
    </section>
'''
    tiers_section = f'    <section class="section blk prog-tiers" id="prices"><div class="container"><div class="blk-card blk-card-mint">{price_tiers(p)}</div></div></section>\n' if p.get("tiers") else ""
    forms = ""
    if p.get("forms"):
        tiles = "".join(
            f'<li><a href="../start/{start_slug(p, FORM_CHOICES[p["slug"]][name][0])}.html" data-start="{p["slug"]}" data-form-pick>'
            f'<img {tile_img(img, "../", TILE_SIZES_WIDE)} alt="Illustration: {p["name"]} {name.lower()}" loading="lazy" /><div><b>{name}</b><p>{line}</p></div></a></li>'
            for name, img, line in p["forms"] if (ROOT / "public" / "images" / img).exists())
        forms_old = f'''
    <!-- Forms, Nov 17 2026: one card, one photo per form. Shown only where the program data lists forms. -->
    <section class="section blk prog-forms" id="forms">
      <div class="container">
        <div class="blk-card blk-card-mint">
          <div class="section-head">
            <h2>{ {2: "Two", 3: "Three", 4: "Four"}.get(len(p["forms"]), str(len(p["forms"]))) } forms, one program</h2>
            <p class="section-sub">Choose the form you prefer to start your visit with. An independent, licensed clinician reviews your intake and decides whether to prescribe, and the form and the dose.</p>
          </div>
          <ul class="form-tiles form-tiles-links form-tiles-{len(p["forms"])}">{tiles}</ul>
        </div>
      </div>
    </section>
'''
        # Nov 30 2026, Dourado: this section in the layered style, edge to edge like the home page. One picture with the
        # forms side by side, the heading behind them, a line of text under each. Pictures and the spans, where the row
        # of products starts and ends across the picture, come from tools/make_needlefree_hero.py.
        span = FORMS_SPAN.get(p["slug"])
        if span and (ROOT / "public" / "images" / "products" / f'forms-{p["slug"]}-1600-front.webp').exists():
            count = {2: "Two", 3: "Three", 4: "Four"}.get(len(p["forms"]), str(len(p["forms"])))
            names = ", ".join(f'{p["name"]} {n.lower()}' for n, _, _ in p["forms"])
            def fpic(suffix, alt, extra):
                return (f'<picture{extra}><source media="(max-width:700px)" srcset="../images/products/forms-{p["slug"]}-phone-800{suffix}.webp" width="800" height="{span[2]}" />'
                        f'<img src="../images/products/forms-{p["slug"]}-1600{suffix}.webp" width="1600" height="696" alt="{alt}" loading="lazy" decoding="async" /></picture>')
            forms = f'''
    <!-- Forms, Nov 30 2026: one picture end to end, the forms side by side, the heading behind them. -->
    <section class="section prog-forms" id="forms">
      <div class="pforms" style="--a:{span[0]}%;--b:{100 - span[1]:.2f}%;--n:{len(p["forms"])}">
        <div class="pforms-stage">
          {fpic("", "Illustration: " + names, "")}
          <h2>{count} forms <span>one program</span></h2>
          {fpic("-front", "", ' aria-hidden="true"')}
        </div>
        <ul class="form-tiles form-tiles-links pforms-list">{tiles}</ul>
        <p class="section-sub pforms-sub">Choose the form you prefer to start your visit with. An independent, licensed clinician reviews your intake and decides whether to prescribe, and the form and the dose.</p>
      </div>
    </section>
'''
        else:
            forms = forms_old
    faq_ld = ",".join('{"@type":"Question","name":"%s","acceptedAnswer":{"@type":"Answer","text":"%s"}}' % (q.replace('"', "'"), a.replace('"', "'")) for q, a in p["faq"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{GA}
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{p["title"]} | Velacore Health</title>
  <meta name="description" content="{p["meta"]}" />
  <meta name="theme-color" content="#15302A" />
  <meta property="og:title" content="{p["title"]} | Velacore Health" />
  <meta property="og:description" content="{p["meta"]}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://www.velacorehealth.com/programs/{p["slug"]}" />
  <meta property="og:image" content="https://www.velacorehealth.com/images/og.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:site_name" content="Velacore Health" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{p["title"]} | Velacore Health" />
  <meta name="twitter:description" content="{p["meta"]}" />
  <meta name="twitter:image" content="https://www.velacorehealth.com/images/og.jpg" />
  <link rel="canonical" href="https://www.velacorehealth.com/programs/{p["slug"]}" />
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{faq_ld}]}}
  </script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700&family=Hanken+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../styles.css" />
  <link rel="icon" href="../logo-mark.png" />
</head>
<body class="prog-{p["slug"]}">
  <div class="topbar"><span>A telehealth platform. An independent licensed clinician reviews your health history. Prescription required.</span></div>
  <header class="site-header" id="top">
    <div class="container nav">
      <a href="/" class="brand" aria-label="Velacore Health home">
        <img class="brand-mark" src="../logo-mark.svg" width="119" height="128" alt="Velacore Health" /><span class="brand-name">Velacore <span class="brand-accent">Health</span></span>
      </a>
      <nav class="nav-links" id="navLinks" aria-label="Primary">
        {mega_menu("../")}
        <a href="../how-it-works.html">How it works</a>
        <a href="../learn.html">Learn</a>
        <a href="../clinicians.html">Clinicians</a>
        <a href="../faq.html">FAQ</a>
        <a href="../start/{p["slug"]}.html" class="btn btn-primary btn-sm" data-start="{p["slug"]}">Start your visit</a>
      </nav>
      {MENU_BUTTON}
    </div>
  </header>
  {side_panel("../")}

  <main>
    <section class="prog-hero{" has-stage" if stage else ""}">
      {stage}
      <div class="container">
        <p class="crumbs"><a href="/">Home</a> / <a href="/#treatments">Treatments</a> / {p["name"]}</p>
        <div class="prog-grid">
          <div class="prog-copy">
            {"" if stage else "<h1>" + p["name"] + "</h1>"}
            <p class="prog-cat"><span class="tcard-cat">{p["cat"]}</span></p>
            <p class="hero-lede">{p["lede"]}</p>
            <ul class="hero-chips">{chips}</ul>
            <ul class="facts">{facts}</ul>
          </div>
          <div class="prog-side">
            {"" if stage else '<div class="tcard prog-media"><div class="tcard-media">' + media + '</div></div>'}
            {"" if stage else '<p class="img-note">Product images on this page are illustrations. Your medication is prepared and labeled by a licensed pharmacy and may look different.</p>'}
            <div class="price-box" id="priceBox">
              <div class="pb-head">{pb_thumb(p)}<div class="pb-price">
              <div class="price-top">
                <span class="price-big" id="planPrice">{"From " if first.get("from") else ""}{first["price"]}<small id="planUnit">{first["unit"]}</small></span>
                <span class="tcard-rx">Rx only</span>
              </div>
              <p class="price-note" id="planNote">{first["note"]}</p>
              </div></div>
              <div class="plan-select" role="radiogroup" aria-label="Choose a plan">
{plans}
              </div>
              {start_button(p, "btn btn-primary btn-block")}
              <p class="price-fine">{DISCLAIMER}</p>
              {pb_points(p)}
            </div>
          </div>
        </div>
      </div>
    </section>

{TRUST}
{tiers_section}{forms}
    <!-- Program cards, Nov 17 2026: what it is, who it is for, the four steps, each one card -->
    <section class="section blk prog-blocks">
      <div class="container prog-two">
        <div class="blk-card blk-card-mint">
          <h2>{p["what_h"]}</h2>
          <div class="prog-text">{what}</div>
        </div>
        <div class="blk-card blk-card-jade prog-who">
          <h2>Who this program is for</h2>
          <p>{p["eligibility"]}</p>
          <p>Every program is prescription only. Velacore coordinates access and education; the licensed clinician decides; a licensed pharmacy fills.</p>
          {start_button(p, "btn btn-primary")}
        </div>
      </div>
    </section>
{does}
    <section class="section blk">
      <div class="container">
        <div class="blk-card blk-card-mint">
          <div class="section-head">
            <h2>A review before every change, not just a refill</h2>
            <p class="section-sub">Velacore coordinates each step. A licensed clinician makes every prescribing decision.</p>
          </div>
          <ol class="hiw-rows">
{journey}
          </ol>
          <div class="blk-actions">{start_button(p, "btn btn-primary")}<a href="../how-it-works.html" class="btn btn-ghost">See every step</a></div>
        </div>
      </div>
    </section>

    <section class="section on-cream" id="faq">
      <div class="container faq-wrap">
        <div class="section-head center">
                    <h2>{p["name"]} questions, answered</h2>
        </div>
        <div class="faq" id="faqList">
{faq}
        </div>
        <p class="edu-note">More answers on the <a href="../faq.html">main FAQ</a>, the <a href="../refund-policy.html">refund policy</a> and the <a href="../telehealth-consent.html">telehealth consent</a>.</p>
      </div>
    </section>

    <section class="section" id="start">
      <div class="container cta-grid">
        <div class="cta-copy">
                    <h2>Start your {p["name"]} visit.</h2>
          <p>You complete a secure intake on our telehealth services partner's pages, a licensed clinician reviews it, and if treatment is appropriate your medication ships to your door.</p>
          <ul class="cta-points">
            <li><span class="dot"></span> A licensed clinician makes the prescribing decision</li>
            <li><span class="dot"></span> Refunded in full if not medically eligible</li>
            <li><span class="dot"></span> Filled by a licensed pharmacy, shipping included</li>
            <li><span class="dot"></span> Cancel any time through patient support</li>
          </ul>
        </div>
        <div class="intake-card intake-list">
          {start_button(p, "btn btn-primary btn-block")}
          <a class="btn btn-ghost btn-block" href="/#treatments">See all programs</a>
          <p class="intake-fine">{DISCLAIMER}</p>
        </div>
      </div>
    </section>

    <section class="please-note">
      <div class="container">
        <p><b>Please note:</b> Velacore Health is a telehealth platform. We do not provide, guarantee, or facilitate any medical services, prescriptions, or treatments. Our platform coordinates access to licensed clinicians and compounding pharmacies. All medical decisions are made solely by the independent clinician. All medications are prescription only and require a valid prescription. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy.</p>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container footer-grid">
      <div class="footer-brand">
        <a href="/" class="brand" aria-label="Velacore Health home"><img class="brand-mark" src="../logo-mark.svg" width="119" height="128" alt="Velacore Health" /><span class="brand-name">Velacore <span class="brand-accent">Health</span></span></a>
        <p>A telehealth platform coordinating access to licensed clinicians and compounding pharmacies.</p>
      </div>
      <nav class="footer-col" aria-label="Programs"><h3>Programs</h3>
        {"".join(f'<a href="{q["slug"]}.html">{q["name"]}</a>' for q in PROGRAMS)}</nav>
      <nav class="footer-col" aria-label="More"><h3>More</h3>
        <a href="../how-it-works.html">How it works</a><a href="../learn.html">Learn</a><a href="../faq.html">FAQ</a><a href="../pricing.html">Pricing</a><a href="../about.html">About</a><a href="../information-standards.html">Information standards</a><a href="../contact.html">Contact</a></nav>
      <nav class="footer-col" aria-label="Legal"><h3>Legal</h3>
        <a href="../privacy.html">Privacy Policy</a><a href="../terms.html">Terms of Service</a><a href="../telehealth-consent.html">Telehealth Consent</a><a href="../refund-policy.html">Refund Policy</a></nav>
    </div>
    <div class="container footer-legal">
      <p class="states-served">Velacore Health telehealth services are available in all 50 US states and the District of Columbia. Every prescription requires review by a clinician licensed for your state. Prescription required.</p>
      <p class="disclaimer"><b>Important:</b> Velacore Health does not provide, guarantee, or facilitate any medical services, prescriptions, or treatments. The platform coordinates access to licensed clinicians and compounding pharmacies; all medical decisions are made solely by the independent clinician. All medications are prescription only. Compounded medications are not FDA approved. Content on this site is for general informational purposes only and is not medical advice. Always consult a qualified healthcare provider.</p>
      <div class="footer-bottom"><p>© <span id="year"></span> Velacore Health, First Venture Group LLC.</p>
      <nav aria-label="Legal"><a href="../privacy.html">Privacy</a><a href="../terms.html">Terms</a><a href="../telehealth-consent.html">Telehealth consent</a><a href="../refund-policy.html">Refund policy</a></nav></div>
    </div>
  </footer>

  <div class="mobile-cta mobile-cta--price" id="mobileCta" aria-hidden="false">{mcta_price(p)}<a href="../start/{p["slug"]}.html" class="btn btn-primary" data-start="{p["slug"]}">Start your visit</a></div>
  <script src="../script.js"></script>
</body>
</html>
"""


# Start page copy. Drafted by vc-copy in docs/funnel-copy.md; tokens are filled per program.
START = {
    "title": "Start your {Program} visit",
    "meta": "A short online intake on our partner's secure site, then a licensed clinician decides. Full refund if not medically eligible. Prescription required.",
    "h1": "Before you start your {Program} visit",
    "price": "{note} Shipping included.",
    # The intake length is not confirmed by OpenLoop in writing, so this says "a few minutes".
    "steps": [
        "You fill in a secure online intake. It takes a few minutes.",
        "A licensed clinician in your state reviews it and decides whether {Program} is appropriate for you. In a few states the first review is a live video visit.",
        "If you are prescribed, a licensed pharmacy fills your order and ships it to you. If the clinician declines for a medical reason, your payment is refunded in full.",
    ],
    "handoff": "The next page is our telehealth services partner's secure site, so you will see their name there instead of ours. You choose your plan there, and you may be asked again for other choices you made here.",
    # Nov 20 2026: on a Start page with a plan picker. The partner's intake link cannot carry a choice, so this says
    # two facts in plain words: the choice here is not sent, and the plan chosen there is the one billed. Wording
    # accepted by vc-reviewer after it blocked a shorter line that could be read as the plan already being set.
    "handoff_pick": "The next page is our telehealth services partner's secure site, so you will see their name there instead of ours. Your choice on this page is not sent to them. You choose your plan again at the end of their intake, and the plan you choose there is the one you are charged for. You may also be asked again for other choices you made here.",
    # From the refund policy's Prepaid plans section, so the 12-week row carries its cancel term beside the saving.
    "prepaid_cancel": "It renews at the end of its term unless you change or cancel it at least 72 hours before the renewal date. If you cancel partway, the plan is not refunded and your program continues to the end of the term.",
    "plans_legend": "Choose your plan",
    "forms_legend": "Choose your form",
    "plans_ship": "Shipping included.",
    "other_forms": "Prefer a form without a needle?",
    "other_forms_link": "See the other forms",
    "other_form_link": "See the other form",
    "button": "Continue to secure intake",
    "back": "Back to {Program}",
    "pending": "The online visit for {Program} opens soon. In the meantime, email hello@velacorehealth.com with any questions.",
}


def start_page(p, choice=None):
    suffix, words, plan_id, form_img = choice or ("", "", None, None)
    plan = next((x for x in p["plans"] if x["id"] == plan_id), p["plans"][0])
    fill = lambda s: s.replace("{Program}", p["name"]).replace("{note}", plan["note"])
    key = intake_key(p) + (f"-{suffix}" if suffix else "")
    # One link per program is what Dourado expects from OpenLoop; a form's own link wins only if OpenLoop gives one.
    link = INTAKE.get(key, "") or INTAKE.get(intake_key(p), "")
    chose = f'\n        <p class="sp-choice">You told us you prefer {words}. You may be asked for that choice again inside the secure intake. An independent, licensed clinician reviews your intake and decides whether to prescribe, and the form and the dose.</p>' if words else ""
    image = form_img or p["image"]
    picks = start_plans(p, suffix, plan_id)
    # Dec 8 2026, Dourado: "i dont see the needle free options". A program sold in more than one form shows the forms
    # as buttons at the top of every one of its Start pages; each opens that form's own Start page. Names come from
    # the program's "forms", so nothing is typed twice.
    form_pick = ""
    if p.get("start_form_note"):
        form_pick = f'<div class="sp-forms"><p class="sp-forms-legend">Oral or injection</p><p class="sp-forms-note">{p["start_form_note"]}</p></div>'
    if p.get("forms"):
        CURRENT = ' aria-current="true"'
        links = "".join(
            f'<a class="sp-form{" is-on" if sfx == suffix else ""}" href="{start_slug(p, sfx)}.html"{CURRENT if sfx == suffix else ""}>'
            f'<b>{name}</b><small>{"With a needle" if not sfx else "No needle"}</small></a>'
            for (name, _, _), (sfx, _, _, _) in zip(p["forms"], choices(p)))
        form_pick = f'<div class="sp-forms" role="group" aria-label="{START["forms_legend"]}"><p class="sp-forms-legend">{START["forms_legend"]}</p><div class="sp-forms-row">{links}</div></div>'
    if picks:
        rows = "".join(
            f'<label class="sp-plan"><input type="radio" name="plan" value="{pl["id"]}"{" checked" if i == 0 else ""} />'
            f'<span class="sp-plan-name">{pl["label"]}{best_value_start(p, pl)}</span><span class="sp-plan-price">{plan_row(pl)[0]}</span>'
            f'<span class="sp-plan-note">{"12 weeks. " if prepaid(pl) and not plan_row(pl)[1].startswith("12 weeks") else ""}{plan_row(pl)[1]}{" " + START["prepaid_cancel"] if prepaid(pl) else ""}</span>'
            + (f'<span class="sp-plan-save">{save_line(p, True, pl)[:-1]}</span>' if prepaid(pl) and save_line(p, True, pl) else "")
            + '</label>' for i, pl in enumerate(picks))
        other = ""
        price_block = (f'<fieldset class="sp-plans"><legend>{START["plans_legend"]}</legend>{rows}</fieldset>{other}\n'
                       f'        <p class="sp-price">{START["plans_ship"]}</p>{price_tiers(p, pick=True)}')
        handoff = START["handoff_pick"]
    else:
        price_block = f'<p class="sp-price">{fill(START["price"])}</p>'
        handoff = START["handoff"]
    # A program that is not a single medication, such as hair, says "whether a prescription is appropriate".
    what = p.get("start_what")
    steps = "".join(f'<li><span class="sp-num" aria-hidden="true">{i}</span><p>{fill(s.replace("whether {Program} is", f"whether {what} is") if what else s)}</p></li>' for i, s in enumerate(START["steps"], 1))
    if link:
        button = f'<a class="btn btn-primary btn-block" href="{link}" data-intake="{key}" rel="noopener">{fill(START["button"])}</a>'
        pending = ""
    else:
        button = f'<a class="btn btn-primary btn-block" href="#" data-intake="{key}" aria-disabled="true">{fill(START["button"])}</a>'
        pending = f'<p class="sp-pending">{fill(START["pending"]).replace("hello@velacorehealth.com", "<a href=\"mailto:hello@velacorehealth.com\">hello@velacorehealth.com</a>")}</p>'
    media = f'<img src="../images/{image}"{prod_srcset(image, "../", "(max-width:700px) 80vw, 400px")} width="{img_size(image)[0]}" height="{img_size(image)[1]}" alt="" />' if image and (ROOT / "public" / "images" / image).exists() else ""
    # Dec 1 2026, Dourado: the Start page should open like the program page, the name in capitals behind the product.
    # A form's own Start page, such as Semaglutide oral, shows the form's picture under the program's name.
    stage = hero_stage(p, tag="p", pic=start_slug(p, suffix) if suffix else None)
    side = "" if stage else f'<div class="sp-side"><div class="sp-media" aria-hidden="true">{media}</div><p class="img-note">Illustrative image. Your medication is prepared and labeled by a licensed pharmacy and may look different.</p></div>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <!-- No analytics on Start pages until Dourado makes the health-privacy call, per vc-reviewer Nov 13 2026. -->
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{fill(START["title"])} | Velacore Health</title>
  <meta name="description" content="{fill(START["meta"])}" />
  <meta name="robots" content="noindex" />
  <meta name="theme-color" content="#15302A" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700&family=Hanken+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../styles.css" />
  <link rel="icon" href="../logo-mark.png" />
</head>
<body class="start-page prog-{p["slug"]}">
  <header class="site-header sp-header">
    <div class="container nav">
      <a href="/" class="brand" aria-label="Velacore Health home">
        <img class="brand-mark" src="../logo-mark.svg" width="119" height="128" alt="Velacore Health" /><span class="brand-name">Velacore <span class="brand-accent">Health</span></span>
      </a>
      <a class="sp-back" href="../programs/{p["slug"]}.html{'#forms' if suffix else ''}">Back<span class="sp-back-name"> to {p["name"]}</span></a>
    </div>
  </header>
  <main class="section sp-main{" sp-staged" if stage else ""}">
    {stage}
    <div class="container sp-grid">
      <div class="sp-card">
        <h1>{fill(START["h1"])}</h1>{chose}
        {form_pick}{price_block}
        <ol class="sp-steps">{steps}</ol>
        <p class="sp-handoff">{fill(handoff)}</p>
        {button}
        {pending}
        <p class="price-fine">{DISCLAIMER}</p>
      </div>
      {side}
    </div>
  </main>
  <footer class="site-footer sp-footer">
    <div class="container footer-legal">
      <p class="disclaimer"><b>Important:</b> Velacore Health does not provide, guarantee, or facilitate any medical services, prescriptions, or treatments. The platform coordinates access to licensed clinicians and compounding pharmacies; all medical decisions are made solely by the independent clinician. All medications are prescription only. Compounded medications are not FDA approved.</p>
      <div class="footer-bottom"><p>© <span id="year"></span> Velacore Health, First Venture Group LLC.</p>
      <nav aria-label="Legal"><a href="../privacy.html">Privacy</a><a href="../terms.html">Terms</a><a href="../telehealth-consent.html">Telehealth consent</a><a href="../refund-policy.html">Refund policy</a></nav></div>
    </div>
  </footer>
  <script src="../script.js"></script>
</body>
</html>
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for p in PROGRAMS:
        (OUT / f"{p['slug']}.html").write_text(render(p), encoding="utf-8")
        print("wrote", f"public/programs/{p['slug']}.html")
    START_OUT.mkdir(parents=True, exist_ok=True)
    for p in PROGRAMS:
        for c in choices(p) or [None]:
            name = start_slug(p, c[0] if c else "")
            (START_OUT / f"{name}.html").write_text(render_start(p, c), encoding="utf-8")
            print("wrote", f"public/start/{name}.html")


if __name__ == "__main__":
    main()

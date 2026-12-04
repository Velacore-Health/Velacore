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
FINE_NO_PHOTO = ("Prescription required. For adults 18 and over. An independent licensed clinician decides whether a program is "
                 "appropriate for you. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy.")
FINE = ("Prescription required. For adults 18 and over. An independent licensed clinician decides whether a program is "
        "appropriate for you. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or "
        "efficacy. Product images are illustrations. Your medication is prepared and labeled by a licensed pharmacy "
        "and may look different.")

# Nov 30 2026, fourth set. Dourado rejected the service jokes and the dark green. vc-reviewer blocked his GPS idea, and any
# "isn't cheating" line, as an implied outcome claim. These answer the four hesitations found in industry surveys:
# embarrassment about asking, fear of being brushed off, not knowing the price, not knowing where to start. Lines by vc-copy.
# Not usable, checked against the site and OpenLoop's terms: no blood work, discreet, no pharmacy counter, shipping included.
STATE = "GLP-1 programs. A licensed clinician in your state decides."
# "A clinician decides" rather than "No consultation fee": the fee line waits for the signed agreement, vc-reviewer.
PRICED = f"GLP-1 programs {PRICE[0].lower() + PRICE[1:]}. A clinician decides."
# Nov 30 2026, fifth set, from docs/gym-ads-research-nov30.md. vc-reviewer passed these four lines as copy and ruled
# out any Velacore-labelled vial on a gym screen. Pictures as ruled: a plain phone outline holding the QR code, and a
# paper price tag that reads the whole price line, no sale styling. Mint, since a competitor's ad on the screens is purple.
ONLINE = "GLP-1 programs online. A licensed clinician decides."
PRICED_PLAIN = f"GLP-1 programs {PRICE[0].lower() + PRICE[1:]}."
PRICED_APP = f"GLP-1 programs {PRICE[0].lower() + PRICE[1:]}.<br>velacorehealth.com/gym"  # Dec 1: the address on its own line, so the price line never breaks
# Nov 30 2026, Dourado: "I'd like to put our vials on these images for the gyms. I don't think we have any problems
# there." His decision as owner, made after seeing vc-reviewer's ruling against a labelled vial on gym screens and the
# FDA letters behind it. So every poster carries the vial trio card, with the illustration note in the fine print.
LINES = [("price-first", "You checked the price first."), ("just-look", "It's okay to just look."),
         ("no-dumb-questions", "There are no dumb questions."), ("step-one", "Step one fits on your phone.")]
# Dec 1 2026, Dourado: two vial versions of each line. "glp", the three GLP-1 vials, all in frame; "five", the GLP-1
# vials with NAD+ and Sermorelin, so the second line names those two with their own price.
FIVE_SUB = (f"{PRICED_PLAIN}<br>NAD+ and Sermorelin from ${min(PRICES['nad+'], PRICES['sermorelin'])} every 4 weeks.")
# Dec 1 2026, Dourado's Hims-style picture from Gemini, docs/gemini-gym-hero-vials-dec1.md: one Tirzepatide vial
# floating and tilted. The vial shown is Tirzepatide, so the price line is Tirzepatide's own, not the GLP-1 "from".
HERO = ROOT / "assets-in" / "gym" / "hero-tirzepatide-float.jpg"
HERO_SUB = f"Tirzepatide is ${PRICES['tirzepatide']} every 4 weeks."  # one month-to-month price, so no "from", vc-reviewer
# Dec 1 2026, Dourado's second Gemini picture: Semaglutide, Tirzepatide and NAD+ floating. Each price is that
# program's own month-to-month price; Semaglutide says "from" since its oral form costs more, Tirzepatide and NAD+ are
# one price at every form and dose.
TRIO = ROOT / "assets-in" / "gym" / "hero-glp-nad-float.jpg"
TRIO_SUB = (f"Semaglutide from ${PRICES['semaglutide']}. Tirzepatide ${PRICES['tirzepatide']}.<br>"
            f"NAD+ ${PRICES['nad+']}. All every 4 weeks.")
FINEPX = 24  # vc-reviewer Dec 1 2026: 24 px is the smallest it passes; an unreadable disclosure counts as none
# The shortest fine print vc-reviewer passes on the TV ad, Dec 1 2026; the rest lives on /gym. The illustration note
# stays because the labelled-vial decision was made on that condition.
# vc-reviewer's headline ruling the same day: the poster must still name the independent clinician.
FINE_BIG = ("Prescription required. 18+. An independent licensed clinician decides. Compounded medications are not FDA "
            "approved. Product images are illustrations.")
# Ninth set, Dec 1 2026: Dourado wanted edgier lines. vc-copy wrote 15 in docs/gym-ads-edgy-dec1.md; vc-reviewer
# passed 11 and named these four to build first. Big layout, each on the floating trio and on the floating Tirzepatide.
# Dourado Dec 1: "on a TV" fails in the Crunch app, so the line becomes "right here", true on both; "Your phone won't
# judge you." is not edgy enough, dropped. The price lines must stay the second-largest thing, vc-reviewer.
EDGY = [("price-right-here", "Yes, we put the price right here."), ("not-admitting", "Asking isn't admitting anything."),
        ("show-price", "Fine. We'll show you the price.")]
# Dourado Dec 1: the one-sentence price line looked busy. Three columns that line up with the three vials: the name
# small, the price large, "Every 4 weeks" once below. Prices from the program data, as before.
TRIO_GRID = ('<span class="pgrid">'
             f'<span><i>Semaglutide</i><b><small>from </small>${PRICES["semaglutide"]}</b></span>'
             f'<span><i>Tirzepatide</i><b>${PRICES["tirzepatide"]}</b></span>'
             f'<span><i>NAD+</i><b>${PRICES["nad+"]}</b></span></span>'
             '<span class="pnote">All every 4 weeks. Cancel any time.</span>')  # Dourado Dec 1; OpenLoop terms: cancel any time, in writing  # "All", so it reads as every price, vc-reviewer
# Dourado Dec 1: the single vial must match the trio, liquid and all, so this one is the trio's own Tirzepatide vial
# with the other two taken out in Gemini.
HERO_LIQUID = ROOT / "assets-in" / "gym" / "hero-tirzepatide-liquid.jpg"
# Dourado Dec 1 picked the trio for the gym; the single-vial posters are not built. HERO_LIQUID stays for later.
# Tenth set, Dec 1 2026: vc-copy's out-of-the-box concepts, docs/gym-ads-concepts-dec1.md, with Dourado's telehealth
# angle. vc-reviewer passed 17 of 20 and named these five to build first. Second lines cut to about 40 characters at
# vc-reviewer's note, and the cuts passed Dec 1 2026; the one fine print line carries "independent".
CONCEPTS = [
    ("who-decides", "Who decides if you get this?", "A licensed clinician does. Not us."),
    ("cant-just-buy", "Sorry, you can't just buy these.", "A licensed clinician decides first."),
    ("phone-waiting-room", "Your phone is the waiting room.", "Most reviews need no live appointment."),
    ("comes-to-door", "This one comes to your door.", "Ships to you if a clinician prescribes."),
    # "The clinician can say no." dropped Dec 1 2026, Dourado: too negative, he wants the least friction possible.
]
# Eleventh set, Dec 1 2026: Dourado wants convenience and discretion, the least friction possible, nothing negative.
# vc-copy wrote 15 in docs/gym-ads-easy-dec1.md; vc-reviewer passed 14 and named these five, with its change on 7.
# Number 6 replaces "This one comes to your door." in any rotation, not next to it. Each: slug, headline, TV line, app line.
EASY = [
    # The break keeps "wait." off a line of its own.
    ("save-for-later", "Save it for later.<br>It'll wait.", "Scan it, then look whenever you like.", "Tap it, then look whenever you like."),
    ("keeps-your-hours", "This form keeps your hours.", "Open it on your phone, any time of day.", None),
    ("typing-not-talking", "Start with typing, not talking.", "Then a licensed clinician reviews it.", None),
    ("pajamas", "Start it in your pajamas.", "Answer the intake questions online.", None),
    ("front-door", "Your front door does the pickup.", "If prescribed, a licensed pharmacy ships.", None),
]
# Twelfth set, Dec 1 2026: Dourado asked for direct, edgy calls to action "on the border of crossing the line".
# vc-copy wrote 15 in docs/gym-ads-bold-dec1.md; vc-reviewer passed 13, recorded in docs/plan-crunch-gym-screens.md, and named these five, with its change on 12.
# Each: slug, TV headline, TV line, app headline, app line ("scan" becomes "tap" in the app).
BOLD = [
    ("ghost-clipboard", "Ghost the clipboard. Scan this.", "The intake is a form on your phone.", "Ghost the clipboard. Tap this.", None),
    ("your-move", "We showed our prices. Your move.", "Scan it to see the steps.", None, "Tap it to see the steps."),
    ("call-for-pricing", "Call for pricing? Nah. Scan it.", "The program prices are right there.", "Call for pricing? Nah. Tap it.", None),
    ("dont-make-us-beg", "Don't make us beg. Scan it.", "It only opens the prices and steps.", "Don't make us beg. Tap it.", None),
    ("double-dare", "This QR code double dares you.", "It opens the prices and the steps.", "This button double dares you.", None),
    # Dourado's picks from the same file, Dec 1 2026, all passed by vc-reviewer; 9 with its changed second line.
    ("waiting-rooms", "Waiting rooms are overrated. Scan.", "A licensed clinician still reviews it.", "Waiting rooms are overrated. Tap.", None),
    ("bold-move", "Point your phone here. Bold move.", "See the prices and steps on one page.", "Tap right here. Bold move.", None),
    ("phone-out", "Phone's already out. Scan it.", "Step one is a form, any hour.", "Phone's already out. Tap it.", None),
    ("you-looked", "You looked. Might as well scan.", "A licensed clinician reads your form.", "You looked. Might as well tap.", None),
]
# Thirteenth set, Dec 1 2026: naming GLP-1s out loud and owning the scan, docs/gym-ads-elephant-dec1.md. vc-reviewer
# passed 9 of 15 and named these five, all true on the trio picture because none calls the whole screen "GLP-1".
ELEPHANT = [
    ("glp1-opinion", "Everyone's got a GLP-1 opinion.", "Ours is a price list. Scan it.", None, "Ours is a price list. Tap it."),
    ("we-said-it", "GLP-1.<br>There, we said it.", "And the prices. Scan for the steps.", None, "And the prices. Tap for the steps."),
    ("heard-about", "You've heard about GLP-1s.", "Here are the program prices. Scan.", None, "Here are the program prices. Tap."),
    ("own-the-place", "Scan it like you own the place.", "It's only a page of prices and steps.", "Tap it like you own the place.", None),
    ("not-news", "Scanning a price list isn't news.", "So scan it. Prices and steps inside.", "Tapping a price list isn't news.", "So tap it. Prices and steps inside."),
]
# Dec 1 2026: a GLP-1-only picture, the trio with NAD+ removed in Gemini, so a line may call the screen "a GLP-1 ad".
# vc-reviewer's edgiest pass of Dourado's "You're literally looking at a GLP-1 ad at the gym": no gym, two price columns.
DUO = ROOT / "assets-in" / "gym" / "hero-glp-duo-float.jpg"
DUO_GRID = ('<span class="pgrid">'
            f'<span><i>Semaglutide</i><b><small>from </small>${PRICES["semaglutide"]}</b></span>'
            f'<span><i>Tirzepatide</i><b>${PRICES["tirzepatide"]}</b></span></span>'
            '<span class="pnote">Both every 4 weeks. Cancel any time.</span>')
# Fourteenth set, Dec 1 2026: "Yep" lines true of all three vials and more envelope pushers, docs/gym-ads-trio-yep-dec1.md.
# vc-reviewer passed 12 of 15 and named these five; 9 with its change "walk into an ad", since "walk in" means the gym.
TRIO_YEP = [
    ("those-are", "Yep. Those are GLP-1s and NAD+.", "Prices are right there. Scan it.", "Prices are right there. Tap it."),
    ("rx-ad", "Yep. You're looking at an Rx ad.", "All three need a prescription. Scan it.", "All three need a prescription. Tap it."),
    ("compounded", "Yep. All three are compounded.", "By a licensed pharmacy. Scan it.", "By a licensed pharmacy. Tap it."),
    ("not-a-dirty-word", "Prescription isn't a dirty word.", "Neither is GLP-1. Or NAD+. Scan it.", "Neither is GLP-1. Or NAD+. Tap it."),
    ("walk-into-an-ad", "GLP-1s and NAD+ walk into an ad.", "No punchline. Just prices. Scan it.", "No punchline. Just prices. Tap it."),
]
VERSIONS = []
for _slug, _head, _tv, _app in TRIO_YEP:
    VERSIONS += [(f"trioyep-{_slug}", _head, f'<span class="line2">{_tv}</span>' + TRIO_GRID, "poster clean vials trio big"),
                 (f"trioyep-{_slug}-app", _head, f'<span class="line2">{_app}</span>' + TRIO_GRID, "poster clean app vials trio big")]
# Dourado Dec 1 2026: the GLP-1 ad on the two-vial picture, with the other programs named in one quiet line instead of
# more vials, so the eye stays on the hero shot. /gym lists all three.
ALSO = '<span class="also">Also: NAD+, Glutathione and Sermorelin programs.</span>'
# Flipped app strips, Dec 1 2026, from Dourado's screenshots of the Crunch Deals tab: the app lays "days left" over the
# top left, the red offer tag over the bottom left and a bookmark over the top right, which is why other ads keep their
# key words on the right. So the vials go left, under the tags, and the words go right, clear of the bookmark.
VERSIONS += [
    ("trioyep-rx-ad-appflip", "Yep. You're looking<br>at an Rx ad.", '<span class="line2">All three need a prescription. Tap it.</span>' + TRIO_GRID, "poster clean app vials trio big flip"),
    ("duo-yep-glp1-ad-also-appflip", "Yep. You're looking<br>at a GLP-1 ad.", '<span class="line2">Prices are right there. Tap it.</span>' + DUO_GRID + ALSO, "poster clean app vials duo big flip"),
]
# Dec 1 2026, from Dourado's girlfriend's note: lead with peptides, since the gym crowd wants more than GLP-1, and drop
# "Prices are right there." The trio picture relabeled in Gemini: Sermorelin, Tirzepatide, Glutathione, all peptides.
# NAD+ is a coenzyme, not a peptide, so it stays off this ad. No second line, the price grid sits under the headline.
PEPTIDE = ROOT / "assets-in" / "gym" / "hero-peptide-trio-float.jpg"
PEPTIDE_GRID = ('<span class="pgrid">'
                f'<span><i>Sermorelin</i><b>${PRICES["sermorelin"]}</b></span>'
                f'<span><i>Tirzepatide</i><b>${PRICES["tirzepatide"]}</b></span>'
                f'<span><i>Glutathione</i><b>${PRICES["glutathione"]}</b></span></span>'
                '<span class="pnote">All every 4 weeks. Cancel any time.</span>')
# Dourado Dec 1: say there are other options in the open space under the prices, and make the web address much bigger,
# centred and lower. The three named here are the rest of /gym's list.
# Dec 2 2026, Dourado: the app and listing pictures show the web address as plain text, "Visit", no QR code.
# Dec 3 2026, Dourado: "Programs starting at $65". $65 is the hair programs' month to month From price, read from the
# program data so it is never typed twice. The GLP-1 From price is the Microdosing GLP-1 program. Each number carries
# its own label, so $65 cannot read as a GLP-1 price beside GLP-1 vials.
import draft_programs  # noqa: E402
HAIR_FROM = next(pl["price"] for d in draft_programs.NEW_DRAFTS if d["slug"] == "hair-men" for pl in d["plans"] if pl["id"] == "monthly")
FROM_GRID = ('<span class="pgrid">'
             f'<span><i>Hair programs</i><b><small>from </small>{HAIR_FROM}</b></span>'
             f'<span><i>GLP-1 programs</i><b><small>from </small>${PRICES["microdosing"]}</b></span></span>'
             '<span class="pnote">Every 4 weeks. Cancel any time.</span>')
NOPLAN_GRID = ('<span class="pgrid">'
               f'<span><i>Semaglutide</i><b><small>from </small>${PRICES["semaglutide"]}</b></span>'
               f'<span><i>Tirzepatide</i><b>${PRICES["tirzepatide"]}</b></span></span>'
               '<span class="pnote">Both every 4 weeks. No prepay.</span>')
VISIT = '<span class="visit">Visit <b>velacorehealth.com/gym</b></span>'
# vc-reviewer Dec 3 2026: an ad that calls itself a peptide ad may name only peptides, and NAD+ is a coenzyme, so NAD+
# is out of this line. NAD+ stays on /gym.
PEPTIDE_ALSO = '<span class="also">Also: Semaglutide and Microdosing GLP-1 programs.</span>'
VERSIONS += [
    ("peptide-yep-ad", "Yep. You're looking<br>at a peptide ad.", PEPTIDE_GRID + PEPTIDE_ALSO, "poster clean vials trio big peptide"),
    # Dec 3 2026, Dourado: Cancel any time comes off the TV price note too. Same words as the passed mini listing note.
    ("peptide-yep-ad-nocancel", "Yep. You're looking<br>at a peptide ad.", PEPTIDE_GRID.replace("All every 4 weeks. Cancel any time.", "All every 4 weeks. No prepay.") + PEPTIDE_ALSO, "poster clean vials trio big peptide"),
    ("peptide-yep-ad-app", "Yep. You're looking<br>at a peptide ad.", PEPTIDE_GRID + PEPTIDE_ALSO, "poster clean app vials trio big peptide"),
    # Crunch Deals listing picture, 1080 by 600 PNG, the size in Matt Wood's Nov 30 2026 email from the gym's marketing
    # team. Same words as the app strip, laid out for the narrower picture.
    ("peptide-yep-ad-crunchdeal", "Yep. You're looking at a peptide ad.", PEPTIDE_GRID + PEPTIDE_ALSO, "poster clean app vials trio big peptide deal"),
    # Dec 3 2026, Dourado: the word prescription is out of every gym ad headline, title and badge. The rx-yep versions
    # built Dec 2 are removed; the small legal line is a separate matter, decided by COMPLIANCE.md and vc-reviewer.
    # Dec 3 2026, Dourado sent the live Crunch Deals list. The app cuts the 1080 by 600 picture to a centred 2.52 to 1
    # strip, rows 87 to 514, and lays three things over it: the days-left chip, x 52 to 358, y 139 to 226; the red offer
    # badge, x 52 to about 470, y 376 to 463; the bookmark, x 909 to 1027, y 139 to 240. Measured from his screenshot.
    # So the card layout puts the vials on the left, under the chips, as the other advertisers do, and every word on
    # the right inside rows 92 to 472, clear of the bookmark.
    # Dec 3 2026, Dourado: compete with the GLP-1 listing above ours in the Crunch Deals list. vc-ads option 1,
    # docs/crunch-listing-vs-thrive-dec3.md: lead with the one true edge, no 3-month plan to sign, on the two GLP-1 vials.
    # vc-reviewer Dec 3: "No 3-month plan." alone is false, a 12-week plan is sold; "needed" makes it true.
    ("noplan-dealcard", "No 3-month<br>plan needed.<br>Cancel any time.", NOPLAN_GRID + VISIT, "poster clean app vials duo big deal card noplan"),
    # Dec 3 2026, Dourado: the competitor's picture is minimalist, ours was busy. Same reviewed words, far fewer of
    # them: the headline, one price, one short line. The address and the second price live in the listing text.
    ("noplan-mini-dealcard", "No 3-month<br>plan needed.", '<span class="bigprice">Semaglutide from <b>$' + str(PRICES["semaglutide"]) + '</b></span><span class="pnote">Every 4 weeks. Cancel any time.</span>', "poster clean app vials duo big deal card mini"),
    ("noplan-from-dealcard", "No 3-month<br>plan needed.", FROM_GRID, "poster clean app vials duo big deal card mini"),
    # Dec 3 2026: Dourado does not like the no 3-month plan headline. The labeled prices are the hero; the headline is
    # the listing title's own words, which vc-reviewer passed.
    ("start-from-dealcard", "Start online.<br>Cancel any time.", FROM_GRID.replace("Every 4 weeks. Cancel any time.", "Every 4 weeks. No prepay."), "poster clean app vials duo big deal card mini"),
    # Dec 3 2026, Dourado picked the peptide headline for the app listing and dislikes Cancel any time: minimal layout, the
    # three peptide prices only (hair is not a peptide), no Also line, no address, no footnote, note line without Cancel.
    ("peptide-mini-dealcard", "Yep. You're looking<br>at a peptide ad.", PEPTIDE_GRID.replace("All every 4 weeks. Cancel any time.", "All every 4 weeks. No prepay."), "poster clean app vials trio big peptide deal card mini peptidemini"),
    ("peptide-yep-ad-dealcard", "Yep. You're looking<br>at a peptide ad.", PEPTIDE_GRID + VISIT + PEPTIDE_ALSO, "poster clean app vials trio big peptide deal card"),
    # Dec 3 2026, Dourado, third time: "Programs starting at $65" is what he wants to say. His words as the headline, the
    # price read from the hair program data, one note line. Built for him to see; vc-reviewer rules on it before it goes out.
    ("from65-mini-dealcard", f"Programs<br>starting at <b>{HAIR_FROM}</b>", '<span class="pnote">Every 4 weeks. No prepay.</span>', "poster clean app vials duo big deal card mini"),
    # Dec 3 2026, Dourado: variations that list the categories, not too busy. Names are the site's own: Hair, Sexual Health,
    # Women's HRT, GLP-1, Peptides. Every 4 weeks stays, never a month. Prices below are read from the data.
    ("from65-cats-a", f"Programs<br>starting at <b>{HAIR_FROM}</b>", '<span class="catline">Hair. Sexual Health. Women&#8217;s HRT.<br>GLP-1. Peptides.</span><span class="pnote" style="margin-top:12px">Every 4 weeks. Cancel any time.</span>', "poster clean app vials duo big deal card mini cats"),
    ("from65-cats-b", f"Programs<br>starting at <b>{HAIR_FROM}</b>", '<span class="catlist"><span><b>' + HAIR_FROM + '</b>Hair</span><span><b>$' + str(PRICES["glutathione"]) + '</b>Peptides</span><span><b>$' + str(PRICES["microdosing"]) + '</b>GLP-1</span><span><b>Sexual Health, Women&#8217;s HRT</b></span></span><span class="pnote" style="margin-top:12px">Every 4 weeks. Cancel any time.</span>', "poster clean app vials duo big deal card mini cats"),
]
VERSIONS += [
    ("duo-yep-glp1-ad-also","Yep. You're looking<br>at a GLP-1 ad.", '<span class="line2">Prices are right there. Scan it.</span>' + DUO_GRID + ALSO, "poster clean vials duo big"),
    ("duo-yep-glp1-ad-also-app", "Yep. You're looking<br>at a GLP-1 ad.", '<span class="line2">Prices are right there. Tap it.</span>' + DUO_GRID + ALSO, "poster clean app vials duo big"),
    ("duo-yep-glp1-ad", "Yep. You're looking at a GLP-1 ad.", '<span class="line2">Prices are right there. Scan it.</span>' + DUO_GRID, "poster clean vials duo big"),
    ("duo-yep-glp1-ad-app", "Yep. You're looking at a GLP-1 ad.", '<span class="line2">Prices are right there. Tap it.</span>' + DUO_GRID, "poster clean app vials duo big"),
]
for _slug, _head, _tv, _ahead, _aline in ELEPHANT:
    VERSIONS += [(f"say-{_slug}", _head, f'<span class="line2">{_tv}</span>' + TRIO_GRID, "poster clean vials trio big"),
                 (f"say-{_slug}-app", _ahead or _head, f'<span class="line2">{_aline or _tv}</span>' + TRIO_GRID, "poster clean app vials trio big")]
for _slug, _head, _tv, _ahead, _aline in BOLD:
    VERSIONS += [(f"bold-{_slug}", _head, f'<span class="line2">{_tv}</span>' + TRIO_GRID, "poster clean vials trio big"),
                 (f"bold-{_slug}-app", _ahead or _head, f'<span class="line2">{_aline or _tv}</span>' + TRIO_GRID, "poster clean app vials trio big")]
for _slug, _head, _tv, _app in EASY:
    VERSIONS += [(f"easy-{_slug}", _head, f'<span class="line2">{_tv}</span>' + TRIO_GRID, "poster clean vials trio big"),
                 (f"easy-{_slug}-app", _head, f'<span class="line2">{_app or _tv}</span>' + TRIO_GRID, "poster clean app vials trio big")]
for _slug, _head, _line in CONCEPTS:
    VERSIONS += [(f"concept-{_slug}", _head, f'<span class="line2">{_line}</span>' + TRIO_GRID, "poster clean vials trio big"),
                 (f"concept-{_slug}-app", _head, f'<span class="line2">{_line}</span>' + TRIO_GRID, "poster clean app vials trio big")]
for _slug, _head in EDGY:
    # The app strip carries no web address: the Crunch app prints our title and text under the picture, so the address
    # goes in the listing copy, Dourado Dec 1. It keeps the short TV fine print.
    VERSIONS += [(f"edgy-{_slug}-trio", _head, TRIO_GRID, "poster clean vials trio big"),
                 (f"edgy-{_slug}-trio-app", _head, TRIO_GRID, "poster clean app vials trio big")]
for _slug, _head in LINES:
    VERSIONS += [(f"{_slug}-trio", _head, TRIO_SUB, "poster clean vials trio"),
                 (f"{_slug}-trio-app", _head, TRIO_SUB + "<br>velacorehealth.com/gym", "poster clean app vials trio")]
for _slug, _head in LINES:
    VERSIONS += [(f"{_slug}-hero", _head, HERO_SUB, "poster clean vials hero"),
                 (f"{_slug}-hero-app", _head, HERO_SUB + "<br>velacorehealth.com/gym", "poster clean app vials hero")]
for _slug, _head in LINES:
    VERSIONS += [(f"{_slug}-glp", _head, PRICED_PLAIN, "poster clean vials"),
                 (f"{_slug}-glp-app", _head, PRICED_APP, "poster clean app vials"),
                 (f"{_slug}-five", _head, FIVE_SUB, "poster clean vials five"),
                 (f"{_slug}-five-app", _head, FIVE_SUB + "<br>velacorehealth.com/gym", "poster clean app vials five")]
NO_VIAL_SET = [
    ("easier-to-type", "Some questions are easier to type.", "Start with a short online form. A clinician decides.", "poster phone mint"),
    ("first-question", "The first question is the hardest.", "So it starts with a short online form.", "poster phone mint"),
    ("price-tag", "Everyone checks the price tag first.", f"GLP-1 programs {PRICE[0].lower() + PRICE[1:]}.", "poster tagged mint"),
    ("for-a-friend", "Asking for a friend? Scan here.", ONLINE, "poster phone mint"),
]
FOURTH_SET = [
    ("searched", "Searched GLP-1s. Asked nobody.", STATE, "poster plum"),
    ("curious", "GLP-1 curious?", STATE, "poster mint"),
    ("price-first", "We'll say the price first.", PRICED, "poster plum"),
    ("just-looking", "Just looking? Scan.", PRICED, "poster mint"),
    ("boring-form", "Step one is a boring form.", STATE, "poster plum"),
    ("no-shame", "No shame in asking.", STATE, "poster mint"),
    ("searched-vials", "Searched GLP-1s. Asked nobody.", STATE, "poster vials plum"),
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
/* Poster versions, Nov 30 2026: Dourado found the dark green too quiet beside the white and blue ads on the gym screens.
   Type first, one flat strong color from the logo family, no photo unless the theme adds "vials". Plum is the logo's
   magenta end, mint its green end. Pending his pick; the winner goes into docs/BRAND.md. */
.poster .photo{display:none}
.poster .copy{width:1700px}
.poster h1{font-size:190px;line-height:.98;letter-spacing:-6px;margin-top:40px;font-weight:700}
.poster .sub{font-size:46px;margin-top:30px}
.poster .scan .code{box-shadow:none}
.poster .fine{background:transparent;height:100px}
.poster.vials .photo{display:block;top:66px;right:96px;width:620px;height:660px;border-radius:40px;background-size:auto 1050px;
  background-position:-392px -196px;box-shadow:0 30px 80px rgba(0,0,0,.3)}
.poster.vials .photo::before,.poster.vials .photo::after{display:none}
.poster.vials .copy{width:1060px}.poster.vials h1{font-size:150px}.poster.vials .fine{height:130px}
.plum{color:#fff;background:radial-gradient(1100px 800px at 100% 0%,rgba(221,37,218,.50),rgba(221,37,218,0) 60%),linear-gradient(140deg,#5E1A5C,#8E3489)}
.plum .lockup span,.plum .lockup b,.plum h1,.plum .scan p{color:#fff}
.plum .sub{color:#F6E6F5}.plum .scan p small{color:#F6E6F5}.plum .fine{color:#EBD3EA}
.mint{color:#15302A;background:radial-gradient(1100px 800px at 100% 0%,rgba(255,255,255,.55),rgba(255,255,255,0) 60%),linear-gradient(140deg,#6FC9A4,#8FDDBD)}
.mint .lockup span,.mint .lockup b,.mint h1,.mint .sub,.mint .scan p,.mint .scan p small{color:#15302A}
.mint .fine{color:#1F3F37}
.mint .lockup img{background:#fff;border-radius:50%;padding:9px;height:70px}
/* Fifth set, Nov 30 2026. Phone: the QR code sits in a plain phone outline on the right, the words keep the left. */
.phone h1,.phone .sub{max-width:1090px}.tagged h1,.tagged .sub{max-width:1010px}
.phone h1,.tagged h1{font-size:150px;letter-spacing:-5px}
.phone .scan{position:absolute;right:0;top:0;box-sizing:border-box;width:486px;height:800px;margin:0!important;padding:50px 51px 30px;flex-direction:column;justify-content:center;
  gap:34px;text-align:center;background:#fff;border:12px solid #15302A;border-radius:70px;box-shadow:0 30px 70px rgba(21,48,42,.25)}
.phone .scan::before{content:"";position:absolute;top:22px;left:50%;width:120px;height:16px;margin-left:-60px;border-radius:8px;background:#15302A}
.phone .scan .code{border-radius:0;flex:none}
.phone .scan p{font-size:40px}.phone .scan p small{font-size:30px;color:#0A7A61!important}
.tag{display:none}
/* TV layout, Nov 30 2026, Dourado: a 55 inch TV read from about 30 feet. A 55 inch screen is about 27 inches tall, so
   40 px is one inch. Sign makers allow about 10 feet of comfortable reading per inch of letter height, 30 feet at the
   limit. So the headline letters stand 3 inches or more, the price and the action line over 1 inch, and nothing else
   competes. A QR code cannot be scanned from 30 feet at any size that fits, so the web address is the action at
   distance and the code serves people who walk up. The fine print is legal text and is not meant for 30 feet. */
.pricepill{display:none}.burst{display:none}
/* Pop layout, Nov 30 2026, Dourado: it must stand out in a sea of ads and pull people closer; scanning from afar does
   not matter; about 10 seconds on screen. So: the vials large in a full-height photo panel, a huge headline, and the
   price in a round plum badge, the one accent, from the logo's magenta end. The app version, .app, is the 2.5 to 1
   strip the Crunch app cuts, with the words clear of the app's three corner tags and the fine print inside the strip. */
.pop .photo{display:block;top:0;right:0;width:800px;height:950px;border-radius:0 0 0 90px;background-color:#EAF5EF;background-size:auto 1300px;
  background-position:-470px 0}
.pop .photo::before,.pop .photo::after{display:none}
.pop .copy{left:80px;top:40px;width:1000px}
.pop .lockup img{height:60px}.pop .lockup span{font-size:44px}
.pop h1{font-size:200px;line-height:.95;letter-spacing:-7px;margin-top:24px;font-weight:700}
.pop .sub{font-size:60px;line-height:1.12;margin-top:34px;font-weight:600}
.pop .burst{display:flex;flex-direction:column;align-items:center;justify-content:center;position:absolute;right:28px;top:24px;width:290px;height:290px;
  border-radius:50%;background:linear-gradient(150deg,#C22FBF,#7E2A7B);color:#fff;text-align:center;transform:rotate(8deg);
  font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;box-shadow:0 20px 50px rgba(94,26,92,.45)}
.pop .burst i{font-style:normal;font-size:38px;line-height:1.05}
.pop .burst b{font-size:112px;line-height:.95;letter-spacing:-4px}
.pop .scan{gap:30px}
.pop .scan .code{width:230px;height:230px;border-radius:20px;box-shadow:none}
.pop .scan p{font-size:50px;font-weight:600}
.pop .scan p small{font-family:'Plus Jakarta Sans',sans-serif;font-size:60px;font-weight:700;letter-spacing:-1px;color:#15302A!important;margin-top:6px;
  background:#fff;border-radius:22px;padding:10px 22px 14px;display:inline-block;white-space:nowrap}
.pop .fine{height:130px;left:80px;right:80px}
/* Clean layout, Nov 30 2026. Dourado on the pill, card, bar and badge versions: too busy, the eye goes everywhere,
   it looks machine made. So one photograph fills the screen, the vials on the right in their own studio light, and the
   words sit straight on its empty backdrop: one huge line, one sentence with the price, one address. No boxes, no
   pills, no shadows, no second color field. The picture is composed by compose_bg() below. */
.poster.clean .photo{display:block;top:0;left:0;right:auto;width:100%;height:100%;border-radius:0;background-size:100% 100%;background-position:0 0;box-shadow:none}
.poster.clean .fine{height:176px}
.poster.clean .photo::before,.poster.clean .photo::after{display:none}
.poster.clean .copy{left:96px;top:60px;width:980px}
.poster.clean .lockup img{height:54px;background:none;padding:0}.poster.clean .lockup span{font-size:40px}
.poster.clean h1{font-size:200px;line-height:.93;letter-spacing:-8px;margin-top:64px;font-weight:700;color:#15302A}
.poster.clean .sub{font-size:50px;line-height:1.15;font-weight:600;margin-top:44px;color:#15302A;white-space:nowrap}
.poster.clean.loose h1{line-height:1.06}.poster.clean.five .sub{font-size:42px}.poster.clean.five.app .sub{font-size:34px}
.poster.clean.trio .sub{font-size:42px}.poster.clean.duo .sub{font-size:30px}.poster.clean.trio.app .sub{font-size:34px}
.poster.clean .scan{gap:30px;align-items:flex-end}
.poster.clean .scan .code{width:168px;height:168px;border-radius:0;box-shadow:none;mix-blend-mode:multiply}
.poster.clean .scan p{font-size:38px;font-weight:600;line-height:1.1;color:#15302A}
.poster.clean .scan p small{font-family:'Plus Jakarta Sans',sans-serif;font-size:64px;font-weight:700;letter-spacing:-2px;color:#0A6B55!important;margin-top:4px}
.poster.clean .fine{left:96px;right:auto;width:960px;height:176px;font-size:25px;line-height:1.28;color:#4F625B;background:transparent}
/* Big layout, Dec 1 2026, Dourado: the QR code was too small for a 55 inch TV, and the fine print should be as small
   as the rules allow, the full warnings live on /gym. So the code doubles to 320 px, about 8 inches on the screen, and
   the fine print is one thin line across the bottom. Size set by vc-reviewer's ruling. */
.poster.clean.big .fine{left:96px;right:96px;width:auto;height:64px;font-size:{{FINEPX}}px;line-height:1.2;align-items:center}
.poster.clean.big .scan .code{width:320px;height:320px;flex:none}
.poster.clean.big .scan{gap:40px;align-items:center}
.poster.clean.big .scan p{font-size:32px}
/* vc-reviewer Dec 1: on the price headlines the price line must be the second-largest thing, so it grows and the
   address shrinks; and the headline letters loosen so words do not run together at 30 feet. */
.poster.clean.big .scan p small{font-size:42px;letter-spacing:-1px}
.poster.clean.big .sub{font-size:60px}.poster.clean.big.trio .sub{font-size:48px}
.poster.clean.big h1{letter-spacing:-3px;word-spacing:6px}
.pgrid{display:flex;gap:56px;white-space:nowrap}.pgrid>span{display:flex;flex-direction:column}
.pgrid i{font-style:normal;font-size:30px;font-weight:600;line-height:1.1;color:#3F554D}
.pgrid b{font-family:'Plus Jakarta Sans',sans-serif;font-size:64px;font-weight:700;letter-spacing:-2px;line-height:1.05}
.pgrid b small{font-family:'Hanken Grotesk',sans-serif;font-size:30px;font-weight:600;letter-spacing:0}
.line2{display:block;font-size:44px;font-weight:600;line-height:1.15;color:#15302A;margin-bottom:26px;white-space:nowrap}
.app .line2{font-size:34px;margin-bottom:18px}
.also{display:block;font-size:30px;font-weight:600;margin-top:14px;color:#15302A}.duo .line2{margin-bottom:16px}.duo .pnote{margin-top:4px}.app .also{font-size:26px;margin-top:14px}
.peptide .also{font-size:36px;margin-top:34px}
.visit{display:block;font-size:42px;font-weight:600;color:#15302A;margin-top:26px}.visit b{color:#0A6B55;font-weight:700}
.peptide.app .visit{font-size:36px;margin-top:20px}.peptide.deal .visit{font-size:30px;margin-top:16px}.peptide.app .also{font-size:30px;margin-top:22px}
/* Peptide TV ad, Dourado Dec 1: the web address much bigger, centred on the screen, just above the fine print. The ad
   is screenshotted at the page's top left, so fixed places it on the ad itself. */
/* Dourado Dec 1, after seeing it on a 75 inch TV: the QR code a good bit bigger, nothing else shrunk. The code grows
   into its own blank margin, lines up with the words' left edge and sits lower; the address moves right to clear it. */
.poster.clean.big.peptide:not(.app) .scan .code{width:398px;height:398px;margin:-90px 0 0 -42px;position:relative;top:37px}  /* 4-module clear margin above and below, vc-reviewer */
.poster.clean.big.peptide:not(.app) .scan p{position:fixed;left:300px;right:0;bottom:76px;text-align:center;font-size:40px}
.poster.clean.big.peptide:not(.app) .scan p small{font-size:84px;letter-spacing:-2px;margin-top:2px}
.pnote{display:block;font-size:30px;font-weight:600;margin-top:8px;color:#3F554D}
.poster.clean.big.trio .sub{font-size:30px}
.app .pgrid{gap:44px}.app .pgrid b{font-size:52px}.app .pgrid i,.app .pnote,.app .pgrid b small{font-size:26px}
.poster.clean.app.big h1{max-width:1000px;font-size:122px}.poster.clean.app.big .sub{margin-top:34px}
/* vc-reviewer Dec 1: the Crunch app lays its red offer tag over the bottom-left corner, so the app fine print sits in
   the bottom middle, clear of that corner and 26 px up from the edge. */
.poster.clean.app.big .fine{left:430px;right:auto;bottom:26px;width:1040px;height:60px;font-size:24px}
.poster.clean.app.flip .copy{left:880px;top:70px;width:760px}
.poster.clean.app.flip h1,.poster.clean.app.flip .sub{max-width:760px}
.poster.clean.app.flip.big h1{font-size:82px;max-width:760px}
.poster.clean.app.flip.big .fine{left:880px;width:980px;bottom:22px;height:60px}
.ad.app{height:768px}
/* Crunch Deals picture, 1080 by 600. Words on the left half, vials on the right, fine print bottom middle, clear of
   the red offer tag's bottom-left corner as on the app strip. */
.ad.deal{width:1080px;height:600px}
.poster.clean.app.deal .copy{left:44px;top:58px;width:560px}
.poster.clean.app.deal .lockup img{height:30px}.poster.clean.app.deal .lockup span{font-size:24px;letter-spacing:-.5px}
.poster.clean.app.big.deal h1{font-size:58px;letter-spacing:-2px;line-height:1.04;margin-top:18px;max-width:560px}
.poster.clean.app.big.deal .sub{margin-top:20px}
.deal .pgrid{gap:28px}.deal .pgrid b{font-size:42px;letter-spacing:-1px}.deal .pgrid i,.deal .pnote,.deal .pgrid b small{font-size:20px}
.peptide.deal .also{font-size:20px;margin-top:14px}
.poster.clean.app.big.deal .fine{left:250px;right:auto;bottom:16px;width:600px;height:auto;font-size:14px;line-height:1.25}
/* Card layout for the Crunch Deals list, Dec 3 2026, see the note at the dealcard versions. */
/* The red badge can run to x 640 with long words, rows 376 to 463, so every line ends above row 372. */
.poster.clean.app.big.deal.card.mini h1{font-size:52px;letter-spacing:-2px;line-height:1;margin-top:10px}
.poster.clean.app.big.deal.card.mini .sub{margin-top:10px}
.bigprice{display:block;font-size:32px;font-weight:600;color:#15302A;white-space:nowrap}
.bigprice b{font-family:'Plus Jakarta Sans',sans-serif;font-size:76px;font-weight:700;letter-spacing:-3px;color:#0A6B55;line-height:1;margin-left:6px}
.deal.card.mini .pnote{font-size:26px;margin-top:0}
.poster.clean.app.big.deal.card.mini.peptidemini h1{font-size:42px;letter-spacing:-1.5px;white-space:nowrap}
.deal.card.mini.peptidemini .pgrid{gap:26px}.deal.card.mini.peptidemini .pgrid b{font-size:46px}.deal.card.mini.peptidemini .pgrid i{font-size:20px}
.deal.card.mini .pgrid{gap:34px}.deal.card.mini .pgrid b{font-size:58px;color:#0A6B55;letter-spacing:-2px;line-height:1}.deal.card.mini .pgrid i{font-size:22px}.deal.card.mini .pgrid b small{font-size:22px;color:#15302A}
.catline{display:block;font-size:27px;font-weight:600;color:#15302A;line-height:1.25;margin-top:10px;white-space:nowrap}
.cats .catline{margin-top:12px}
.catlist{display:block;margin-top:12px}.catlist span{display:flex;gap:14px;align-items:baseline;white-space:nowrap;font-size:25px;font-weight:600;color:#15302A;line-height:1.3}
.catlist b{font-family:'Plus Jakarta Sans',sans-serif;font-size:25px;font-weight:700;color:#0A6B55;min-width:64px}
/* vc-reviewer Dec 3 2026: no footnote is required on the listing picture, the Rules text carries the legal sentence,
   the age lines and Product images are illustrations. Hidden, not removed, so the fit script still measures. */
.poster.clean.app.big.deal.card.mini .fine{bottom:100px;font-size:13px;width:570px;visibility:hidden}
.deal.card .visit{font-size:30px;margin-top:14px}
.poster.clean.app.big.deal.card.noplan h1{font-size:46px;letter-spacing:-1.5px;line-height:1.02;margin-top:8px}
.poster.clean.app.big.deal.card.noplan .sub{margin-top:10px}.deal.card.noplan .visit{margin-top:8px}
.poster.clean.app.big.deal.card.noplan .fine{bottom:96px}
.deal.card.noplan .pgrid{gap:36px}.deal.card.noplan .pgrid b{font-size:52px}.deal.card.noplan .pgrid i,.deal.card.noplan .pnote{font-size:22px}
.deal.card.noplan .pgrid b small{font-size:22px}
.poster.clean.app.deal.card .copy{left:486px;top:94px;width:570px}
.poster.clean.app.big.deal.card h1{font-size:42px;letter-spacing:-1.5px;line-height:1.05;margin-top:12px;max-width:none;white-space:nowrap}
.poster.clean.app.big.deal.card .sub{margin-top:14px}
.deal.card .pgrid b{font-size:40px}.deal.card .pnote{margin-top:4px}
.peptide.deal.card .visit{font-size:30px;margin-top:10px}.peptide.deal.card .also{font-size:20px;margin-top:8px}
.poster.clean.app.big.deal.card .fine{left:486px;right:auto;bottom:120px;width:560px;height:auto;font-size:16px;line-height:1.25}
.poster.clean.app .copy{top:140px;left:150px;width:1000px}.poster.clean.app h1,.poster.clean.app .sub{max-width:800px}
.poster.clean.app .lockup{position:static}.poster.clean.app .lockup img{height:44px}.poster.clean.app .lockup span{font-size:34px}
.poster.clean.app h1{font-size:140px;margin-top:26px;letter-spacing:-5px}
.poster.clean.app .sub{font-size:42px;margin-top:22px;white-space:normal}
.poster.clean.app:not(.five) .sub{max-width:none}  /* Dec 1: keeps "every 4 weeks" on one line, vc-reviewer */
.poster.clean.app .scan{display:none}
.poster.clean.app .fine{left:420px;right:700px;width:auto;height:98px;font-size:17px;line-height:1.2;align-items:center;padding:0}
.app .photo{width:690px;height:768px;border-radius:0;background-size:auto 1100px;background-position:-392px -70px}
.app .copy{top:120px;left:90px;width:1090px}
.app .lockup{position:absolute;left:330px;top:-92px}.app .lockup img{height:48px}.app .lockup span{font-size:36px}
.app h1{font-size:150px;margin-top:0;letter-spacing:-5px}
.app .sub{font-size:48px;margin-top:22px}
.app .burst{width:230px;height:230px;right:20px;top:90px}
.app .burst i{font-size:30px}.app .burst b{font-size:88px}
.app .scan .code{display:none}
.app .scan p{font-size:44px}.app .scan p small{font-size:50px;display:inline-block;margin:0 0 0 16px}
.app .fine{left:400px;right:720px;height:112px;font-size:19px;line-height:1.22;align-items:flex-end;padding-bottom:12px;box-sizing:border-box}
.tv .copy{left:90px;right:90px;top:44px;width:auto}
.tv .lockup img{height:60px}.tv .lockup span{font-size:44px}
.tv h1{font-size:210px;line-height:.96;letter-spacing:-7px;margin-top:26px;max-width:1110px;font-weight:700}
.tv .sub{font-size:58px;line-height:1.15;margin-top:38px;max-width:1110px;font-weight:600}
.tv .sub:empty{display:none}
.tv .pricepill{display:inline-block;align-self:flex-start;margin-top:30px;padding:16px 40px 20px;border-radius:70px;background:#15302A;color:#fff;
  font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:86px;letter-spacing:-2px;line-height:1.05;white-space:nowrap}
.tv .scan{position:absolute;left:0;right:0;bottom:0;height:132px;margin:0!important;display:flex;align-items:center;justify-content:center;gap:0;
  background:#fff;border-radius:34px;box-shadow:0 18px 50px rgba(21,48,42,.22)}
.tv .scan .code{position:absolute;right:0;bottom:150px;width:330px;height:330px;border-radius:26px;box-shadow:0 18px 50px rgba(21,48,42,.22)}
.tv .scan p{font-size:70px;font-weight:600;color:#15302A!important;white-space:nowrap}
.tv .scan p small{display:inline;font-family:'Plus Jakarta Sans',sans-serif;font-size:88px;font-weight:700;letter-spacing:-1px;color:#0A6B55!important;margin:0 0 0 22px}
.tv.vials .photo{display:block;top:44px;right:90px;width:600px;height:390px;border-radius:34px;background-size:auto 800px;background-position:50% 46%;
  box-shadow:0 18px 50px rgba(21,48,42,.22)}
.tv.vials .photo::before,.tv.vials .photo::after{display:none}
.tv.vials .copy{width:auto}.tv.vials h1{font-size:210px}
.tagged .tag{display:block;position:absolute;right:90px;top:330px;width:430px;padding:120px 50px 56px;background:#fff;border-radius:26px;
  transform:rotate(7deg);transform-origin:50% 0;font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:80px;line-height:1.04;
  letter-spacing:-2px;color:#15302A;box-shadow:0 26px 60px rgba(21,48,42,.28)}
.tagged .tag::before{content:"";position:absolute;top:36px;left:50%;width:44px;height:44px;margin-left:-22px;border-radius:50%;background:#7FD3B0;
  box-shadow:inset 0 3px 6px rgba(21,48,42,.25)}
.tagged .tag::after{content:"";position:absolute;bottom:calc(100% - 58px);left:50%;width:5px;height:420px;margin-left:-2px;background:#15302A;border-radius:3px}
</style></head><body>
<div class="ad {{THEME}}"><div class="photo"></div><div class="tag">{{PRICE}}</div><div class="burst"><i>From</i><b>{{DOLLARS}}</b><i>every 4 weeks</i></div>
<p class="fine">{{FINE}}</p>
<div class="copy">
  <div class="lockup"><img src="{{MARK}}" alt=""><span>Velacore <b>Health</b></span></div>
  <h1>{{HEAD}}</h1>
  <p class="sub">{{SUB}}</p>
  <div class="pricepill">{{PRICE}}</div>
  <div class="scan"><div class="code">{{QRSVG}}</div><p>{{CTA}}<small>{{URLTEXT}}</small></p></div>
</div></div>
</body></html>"""


def _read(path, size=None):
    import subprocess
    import numpy as np
    # deband smooths the faint rings JPEG leaves in a soft gradient; it leaves edges and label type alone. Dec 1 2026.
    vf = ["-vf", f"deband=1thr=0.015:2thr=0.015:3thr=0.015:range=24:blur=1,scale={size[0]}:{size[1]}:flags=lanczos"] if size else []
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True).stdout.split(",")
    w, h = size or (int(probe[0]), int(probe[1]))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), *vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 3).copy()


def _write(arr, out, blur=True):
    import subprocess
    h, w = arr.shape[:2]
    quality = [] if str(out).endswith(".png") else ["-q:v", "2"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-i", "-",
                    *(["-vf", "gblur=sigma=0.6:steps=1"] if blur else []), *quality, str(out)], input=arr.tobytes(), check=True)
    return out


def compose_bg(out, w, h, photo_h, x, y, src=PHOTO):
    """One full-bleed picture: the studio photo scaled to photo_h tall, its top left corner placed at x, y on a w by h
    canvas, and the plain backdrop at the photo's edges smeared out to fill the rest, where the words go."""
    import numpy as np
    sw, sh = _read(src).shape[1], _read(src).shape[0]
    pw = round(sw * photo_h / sh / 2) * 2
    img = _read(src, (pw, photo_h))
    # Trim a thin edge off the scaled photo first, so a lighter first row or column is never smeared across the canvas.
    t = 8
    img, x, y, pw, photo_h = img[t:-t, t:-t], x + t, y + t, pw - 2 * t, photo_h - 2 * t
    canvas = np.zeros((h, w, 3), np.uint8)
    # Which part of the scaled photo lands on the canvas, then smear its edge rows and columns outward.
    cx0, cy0 = max(x, 0), max(y, 0)
    cx1, cy1 = min(x + pw, w), min(y + photo_h, h)
    canvas[cy0:cy1, cx0:cx1] = img[cy0 - y:cy1 - y, cx0 - x:cx1 - x]
    # Above and below the photo, smear the average of its first or last 24 rows, smoothed sideways, so one row's grain
    # does not turn into vertical pinstripes, vc-reviewer Dec 1 2026.
    def edge(rows):
        m = rows.astype(np.float32).mean(0)
        k = np.ones(61, np.float32) / 61
        sm = np.stack([np.convolve(np.pad(m[:, c], 30, mode="edge"), k, "valid") for c in range(3)], 1)
        return np.clip(sm, 0, 255).astype(np.uint8)[None]
    if cy0 > 0:
        top = edge(canvas[cy0:cy0 + 24, cx0:cx1])
        canvas[:cy0, cx0:cx1] = top
        # Fade the photo's first 60 rows in from the smear, so its grain starts gradually rather than on one line.
        n = min(60, cy1 - cy0)
        w8 = np.linspace(0, 1, n, dtype=np.float32)[:, None, None]
        canvas[cy0:cy0 + n, cx0:cx1] = (top * (1 - w8) + canvas[cy0:cy0 + n, cx0:cx1] * w8).astype(np.uint8)
    if cy1 < h:
        canvas[cy1:, cx0:cx1] = edge(canvas[cy1 - 24:cy1, cx0:cx1])
    canvas[:, :cx0] = canvas[:, cx0:cx0 + 1]
    canvas[:, cx1:] = canvas[:, cx1 - 1:cx1]
    # Dourado Dec 1 2026: the soft glow behind the vials showed banding. A fine film grain, about 1.5 levels, breaks the
    # steps up, and the picture is written as a lossless PNG so JPEG compression cannot bring them back.
    rng = np.random.default_rng(7)
    grain = rng.normal(0, 1.5, canvas.shape[:2])[:, :, None]
    canvas = np.clip(canvas.astype(np.float32) + grain, 0, 255).astype(np.uint8)
    return _write(canvas, out)


GROUP = ROOT / "assets-in" / "lifestyle" / "hero-group.jpg"


def five_vials(out):
    """Dourado, Dec 1 2026: a version with the GLP-1 vials plus NAD+ and Sermorelin. The six-vial photo with the
    Glutathione vial taken out: the columns between the gaps on either side of it are removed, measured from the caps
    Dec 1 2026, NAD+ ends at 1512, Glutathione runs 1557 to 1824, Sermorelin starts at 1868, and the two halves are
    joined with a short cross-fade. The backdrop is plain along each row, so the join does not show."""
    import numpy as np
    img = _read(GROUP).astype(np.float32)
    a, b, fade = 1534, 1846, 24
    left, right = img[:, :a + fade // 2], img[:, b - fade // 2:]
    t = np.linspace(0, 1, fade, dtype=np.float32)[None, :, None]
    # The wall on the right of the cut is a few levels darker than on the left, vc-reviewer Dec 1 2026. Measure the
    # difference row by row in the backdrop gaps at both cut points, smooth it, and lift the right half by it, the lift
    # fading out over 500 px, so the change is spread too wide to see.
    def box(v, n):
        k = np.ones(n, np.float32) / n
        return np.stack([np.convolve(np.pad(v[:, c], n // 2, mode="edge"), k, "valid")[:len(v)] for c in range(3)], 1)
    off = box(np.median(img[:, a - 8:a], axis=1) - np.median(img[:, b:b + 8], axis=1), 61)
    ramp = np.clip(1 - np.arange(right.shape[1], dtype=np.float32) / 500, 0, 1)[None, :, None]
    right = right + off[:, None, :] * ramp
    seam = left[:, -fade:] * (1 - t) + right[:, :fade] * t
    joined = np.concatenate([left[:, :-fade], seam, right[:, fade:]], axis=1)
    return _write(np.clip(joined, 0, 255).astype(np.uint8), out, blur=False)


def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    code = qr.svg(URL, module=1)
    # Text first, pictures last, so no placeholder can ever match inside the encoded picture data.
    # Dec 1 2026: the trio smaller than the Nov 30 crop, so all three labels show in full.
    bg = {"tv": compose_bg(OUT / "_bg-tv.png", 1920, 1080, 1470, 511, -180),
          "app": compose_bg(OUT / "_bg-app.png", 1920, 768, 1300, 699, -183)}
    five = five_vials(OUT / "_five-src.jpg")
    bg["tv five"] = compose_bg(OUT / "_bg-tv-five.png", 1920, 1080, 932, 943, 250, src=five)  # vials below the headline, right of the words
    bg["app five"] = compose_bg(OUT / "_bg-app-five.png", 1920, 768, 1021, 837, -150, src=five)
    bg["tv hero"] = compose_bg(OUT / "_bg-tv-hero.png", 1920, 1080, 1080, -15, 0, src=HERO)
    bg["tv liquid"] = compose_bg(OUT / "_bg-tv-liquid.png", 1920, 1080, 1116, 220, -20, src=HERO_LIQUID)
    bg["app liquid"] = compose_bg(OUT / "_bg-app-liquid.png", 1920, 768, 900, 510, -99, src=HERO_LIQUID)  # cap clear of the app's top-right bookmark
    bg["tv duo"] = compose_bg(OUT / "_bg-tv-duo.png", 1920, 1080, 1080, 300, 0, src=DUO)
    bg["app duo"] = compose_bg(OUT / "_bg-app-duo.png", 1920, 768, 768, 730, 0, src=DUO)
    bg["app trio flip"] = compose_bg(OUT / "_bg-app-trio-flip.png", 1920, 768, 900, -746, -139, src=TRIO)
    bg["app duo flip"] = compose_bg(OUT / "_bg-app-duo-flip.png", 1920, 768, 922, -726, -110, src=DUO)
    bg["tv trio"] = compose_bg(OUT / "_bg-tv-trio.png", 1920, 1080, 1000, 200, 30, src=TRIO)
    bg["app trio"] = compose_bg(OUT / "_bg-app-trio.png", 1920, 768, 949, 283, -118, src=TRIO)
    bg["app hero"] = compose_bg(OUT / "_bg-app-hero.png", 1920, 768, 837, 420, -75, src=HERO)
    bg["tv peptide"] = compose_bg(OUT / "_bg-tv-peptide.png", 1920, 1080, 1000, 200, 30, src=PEPTIDE)  # trio placements
    bg["app peptide"] = compose_bg(OUT / "_bg-app-peptide.png", 1920, 768, 949, 283, -118, src=PEPTIDE)
    bg["deal peptide"] = compose_bg(OUT / "_bg-deal-peptide.png", 1080, 600, 580, 84, 30, src=PEPTIDE)
    bg["deal duo card"] = compose_bg(OUT / "_bg-deal-duo-card.png", 1080, 600, 560, -411, 10, src=DUO)  # vials left
    bg["deal peptide card"] = compose_bg(OUT / "_bg-deal-peptide-card.png", 1080, 600, 540, -465, 2, src=PEPTIDE)  # vials left
    base = PAGE.replace("{{FINEPX}}", str(FINEPX)).replace("{{QRSVG}}", code).replace("{{URLTEXT}}", SHOWN_URL).replace("{{PRICE}}", PRICE).replace("{{DOLLARS}}", f"${WEIGHT_FROM}")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        only = sys.argv[1] if len(sys.argv) > 1 else ""  # optional: build only the versions whose name starts with this
        for slug, head, sub, *theme in VERSIONS:
            if only and not slug.startswith(only):
                continue
            th = theme[0] if theme else ""
            if slug.startswith("just-look"):
                th += " loose"  # the y of "okay" touches the k of "look" at the tight line height, vc-reviewer Dec 1
            fine = FINE_NO_PHOTO if "poster" in th and "vials" not in th else FINE
            if "big" in th:
                fine = FINE_BIG
            html = base.replace("{{CTA}}", "Scan or visit" if "tv" in th or "pop" in th or "clean" in th else "Scan to see how it works")
            html = html.replace("{{FINE}}", fine).replace("{{HEAD}}", head).replace("{{SUB}}", sub).replace("{{THEME}}", th)
            html = html.replace("{{MARK}}", data_uri(MARK, "image/svg+xml")).replace("{{PHOTO}}", data_uri(bg[("deal" if "deal" in th else "app" if "app" in th else "tv") + (" peptide" if "peptide" in th else " five" if "five" in th else " hero" if "hero" in th else " trio" if "trio" in th else " liquid" if "liquid" in th else " duo" if "duo" in th else "") + (" flip" if "flip" in th else "") + (" card" if "card" in th.split() else "")], "image/png"))
            pg.set_content(html, wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            # Shrink the headline until the QR block clears the fine print band, so a longer line never overlaps it.
            size = pg.evaluate("""() => { const h = document.querySelector('h1'), s = document.querySelector('.scan'),
                lim = document.querySelector('.fine').getBoundingClientRect().top - 14;
                let px = parseFloat(getComputedStyle(h).fontSize);
                const c = document.querySelector('.copy'); c.style.height = 'auto';
                const pp = document.querySelector('.pricepill'), tv = getComputedStyle(pp).display !== 'none';
                const fit = () => s.getBoundingClientRect().bottom <= lim && document.querySelector('.sub').getBoundingClientRect().bottom <= lim - 20
                    && (!tv || pp.getBoundingClientRect().bottom <= s.getBoundingClientRect().top - 26);
                s.style.marginTop = '40px';
                if (tv) c.style.height = (lim - c.getBoundingClientRect().top) + 'px';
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

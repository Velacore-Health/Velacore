"""Sexual health and women's HRT, approved by Dourado on Nov 18 2026, limited to the items OpenLoop names in writing.

The switch: a program joins the live site only when its slug is listed in LIVE. While LIVE is empty the build output
of the live site is unchanged and the pages exist only as drafts in drafts/programs, made by tools/build_drafts.py.
Before a slug goes in LIVE, every open item below must be closed in writing and vc-reviewer must pass the page.
The launch steps are in docs/launch-sexual-health-hrt.md.
"""

LIVE = ["sexual-health", "womens-hrt", "b12", "l-carnitine", "hair-men", "hair-women"]

# Dec 1 2026, Dourado's decision: assume the newer programs are treated the same way as the first six. So their pages
# carry the same service lines as every other program page: shipping included, refund in full if not prescribed, licensed
# compounding pharmacy, cancel any time. It is an assumption, not yet in writing from OpenLoop: check each line against
# the signed agreement before any push, see docs/launch-wording-dec1.md. Set to False to hold those lines back again.
# What is in writing as different stays different: Sexual Health is 21 and over and priced per pack, Women's HRT labs
# are paid by the patient. The safety information is not a service term and still waits for OpenLoop's clinical team.
SAME_TERMS = True

# Template lines that state facts not yet confirmed for these categories, swapped on the program page and the Start page.
# vc-reviewer Nov 18 2026: the pharmacy fill, shipping and the refund if not prescribed are unconfirmed for these categories.
# Remove a swap once OpenLoop confirms the template's own line in writing.
SWAPS = [
    ("Filled by a licensed pharmacy, shipping included", "Filled by a licensed pharmacy"),
    ("prepared and labeled by a licensed pharmacy", "prepared and labeled by a licensed pharmacy"),
    ("the licensed clinician decides; a licensed pharmacy fills.", "the licensed clinician decides; a licensed pharmacy fills."),
    ("<span>Licensed compounding pharmacies</span>", "<span>Licensed pharmacies</span>"),
    ("<span>Shipping included, no hidden fees</span>", "<span>Prescription only</span>"),
    ("<li><span class=\"dot\"></span> Refunded in full if not medically eligible</li>", "<li><span class=\"dot\"></span> Refund terms to be confirmed by OpenLoop</li>"),
    # Start page
    ("Full refund if not medically eligible. ", ""),
    (" Shipping included.</p>", "</p>"),
    ('<p class="sp-price">Shipping included.</p>', ""),   # Dec 1 2026, vc-reviewer: the plan picker's own shipping line
    ("a licensed pharmacy fills your order and ships it to you. If the clinician declines for a medical reason, your payment is refunded in full.", "a licensed pharmacy fills your order and ships it to you."),
]

DRAFTS = [
    {
        # Dec 1 2026, Dourado: the first picture was an injection style vial with a stopper. OpenLoop's papers name
        # single-dose vials, dissolving tablets and a daily pack, and never say the vial is injected. The picture now
        # shows the tablet pouch and the daily jar. The old vial source is kept only as _old-vial-sexual-health.jpg; never use it.
        # Dec 2 2026, Dourado: the single-dose vial is now pictured as a clear plastic twist-off vial with a flat paddle tab,
        # from Agile's own page. A group photo of the three forms, _group-sexual-health.jpg, is the picture. OpenLoop has not
        # confirmed the form in writing to us; this is local only until it does or Dourado decides to push it.
        "slug": "sexual-health", "name": "Sexual Health", "cat": "Sexual health", "image": "products/sexual-health.webp",
        # vc-reviewer Nov 20 and Dec 1 2026: its plans are medication formats the clinician chooses, so its Start page shows no picker.
        "no_pick": True, "start_what": "a prescription", "image_alt": "a single-dose plastic vial, a sealed pouch and a pill jar, each labeled Sexual Health",
        "title": "Sexual Health Online Visit",
        "meta": "An online visit for sexual health: vials, dissolving tablets or daily tadalafil. A licensed clinician decides. 21 and over. Prescription required.",
        "lede": "Prescription sexual health medications, as single-dose vials, dissolving tablets or a daily tadalafil pack, prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Vials, dissolving tablets or daily pack", "21 and over"],
        "plans": [
            {"id": "vials", "label": "Single-dose vials, 10 pack", "price": "$99", "unit": "/pack", "note": "From $99. A 10 pack is $99, $109 or $119, depending on the formulation your clinician prescribes."},
            {"id": "tablets", "label": "Dissolving tablets, pouch of 6 or 12", "price": "$96", "unit": "/pack", "note": "From $96. A pouch of 6 is $96 or $102. A pouch of 12 is $144 or $156. The price depends on the formulation your clinician prescribes."},
            {"id": "daily", "label": "Tadalafil daily, 28 pack", "price": "$112", "unit": "/pack", "note": "$112 for a 28 pack, 2.5 mg or 5 mg, set by your clinician."},
        ],
        "what_h": "What the sexual health program is",
        "what": [
            "The program covers prescription medications made from sildenafil, tadalafil, apomorphine, silodosin and L-citrulline, alone or combined, in three forms: single-dose vials, dissolving tablets, and a daily tadalafil pack. Your clinician chooses the medication, the form and the dose from your intake.",
            "Velacore coordinates the visit, an independent licensed clinician decides whether to prescribe, and a licensed pharmacy fills the prescription. Whether any of these medications is appropriate for you is the clinician's decision.",
        ],
        # What it does in the body, Dec 1 2026: vc-copy draft, wording as vc-reviewer required, sources in docs/what-it-does-drafts-dec1.md.
        "does": 'When the body is sexually stimulated, nerves and the lining of blood vessels release nitric oxide. Nitric oxide raises the level of a messenger molecule, called cGMP, that relaxes smooth muscle. An enzyme called PDE5 breaks that messenger down, and sildenafil and tadalafil block PDE5. Because sexual stimulation starts the nitric oxide release, blocking PDE5 has no effect without it. Some formulations also contain apomorphine, silodosin or L-citrulline.',
        "does_note": "This is how each medication works in the body. It is not a promise of what any medication on this page will do for you. Whether one is appropriate for you is the clinician's decision. Prescription required.",
        "facts": ['Sildenafil and tadalafil block an enzyme called PDE5', "Single-dose vials, 10 pack", "Dissolving tablets, pouch of 6 or 12", "Tadalafil daily, 2.5 mg or 5 mg, 28 pack", "Medication, form and dose set by your clinician", "Clinician review every 12 weeks at refill", "Video visit on request"],
        "journey": [
            ("Online intake", "You answer questions about your health and history. A licensed clinician reviews it, usually without a live appointment. A video visit is required in some states and available on request."),
            ("Prescription", "If appropriate, the clinician chooses the medication, form and dose and sends the prescription to a licensed pharmacy."),
            ("12-week refill reviews", "Every 12 weeks you update a short refill intake and the clinician reviews it before the next refill. A video visit is available on request."),
        ],
        "eligibility": "Adults 21 and over. Patients 75 and over are eligible only for single-ingredient medications. The clinician makes the final decision on every intake.",
        "faq": [
            ("Which medications are offered?", "Single-dose vials, 10 pack: sildenafil and tadalafil, $99; silodosin and tadalafil, $99; sildenafil, tadalafil and apomorphine, $109; sildenafil, tadalafil, apomorphine and L-citrulline, $119. Dissolving tablets: sildenafil and tadalafil, $96 for 6 or $144 for 12; silodosin and tadalafil, $96 for 6 or $144 for 12; sildenafil, tadalafil and apomorphine, $102 for 6 or $156 for 12. Tadalafil daily, 2.5 mg or 5 mg, 28 pack, $112."),
            ("Who is eligible?", "Adults 21 and over. Patients 75 and over are eligible only for single-ingredient medications, which on this page means tadalafil daily. The clinician makes the final decision on every intake."),
            ("Who chooses the medication and dose?", "Your clinician decides the medication, the form and the dose from your intake."),
            ("Do I need labs?", "Your clinician will tell you if labs are recommended for you."),
            ("What if I am not prescribed?", "Draft placeholder, to be confirmed in writing by OpenLoop: if the clinician decides, for a medical reason, not to prescribe, nothing is ordered and the payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
        "safety": "Prescription medications have risks and side effects, and they are not right for everyone. Before deciding whether to prescribe, the clinician reviews your health history and every medication and supplement you take, so list them all in your intake. Ask the clinician or the pharmacy about the risks and side effects of anything you are prescribed, and follow the directions you are given. If you think you are having a medical emergency, call 911.",
        "open_items": [
            "Which items are compounded and which are FDA-approved products, including tadalafil daily. The template prints the compounded disclaimer on every program page, so each item must be labeled correctly before launch.",
            "The pharmacy that fills each item, its state licenses, and its LegitScript or NABP status.",
            "Important safety information for each medication, written or approved in writing by OpenLoop's clinical team.",
            "When the patient is charged, before or after clinician review.",
            "Whether the cancel any time and refund if declined for a medical reason terms apply to this category; the FAQ uses them.",
            "How often each pack refills and ships.",
            "Whether a video visit on request costs anything.",
            "Whether to show the strength of each formulation; the notes file has them, the page leaves them off.",
            "Price range: the Nov 2 summary says $99 to $156 per pack, the Nov 12 pages list dissolving tablets from $96.",
            "Whether the category is in the signed Agile order.",
            "What the single-dose vials are, taken by mouth or by injection. The page must state the form before launch.",
        ],
    },
    {
        "slug": "womens-hrt", "name": "Women's HRT", "cat": "Women's health", "image": "products/womens-hrt.webp",
        "start_what": "a prescription", "image_alt": "a pill jar, a carton with three patches, a pump bottle and a tube, each labeled Women’s HRT",
        "title": "Menopause and Women's HRT Online Visit",
        "meta": "Women's HRT by online visit, estradiol or non-hormonal. A licensed clinician decides. $79 per 4 weeks, billed $237 every 12 weeks. Prescription required.",
        "lede": "Estradiol in several forms, or a non-hormonal option, prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Hormonal or non-hormonal", "Billed every 12 weeks"],
        "plans": [
            {"id": "12week", "label": "Billed every 12 weeks", "price": "$79", "unit": "/4 wks", "note": "$237 charged every 12 weeks."},
        ],
        "what_h": "What the women's HRT program is",
        "what": [
            "A program for menopause and perimenopause. The options are an estradiol pill, patch or gel; estradiol vaginal cream, plus progesterone if needed; or a non-hormonal option, a paroxetine pill or a desvenlafaxine pill. Your clinician chooses the medication and the dose from your intake.",
            "Velacore coordinates the visit, an independent licensed clinician decides whether to prescribe, and a licensed pharmacy fills the prescription. Whether any of these medications is appropriate for you is the clinician's decision.",
        ],
        # What it does in the body, Dec 1 2026: vc-copy draft, wording as vc-reviewer required, sources in docs/what-it-does-drafts-dec1.md.
        "does": "Estradiol is the main form of estrogen at work inside human cells. In women who are still having cycles, the ovaries are the body's main source of estrogen. Estradiol works by attaching to estrogen receptors inside cells, and the mix of those receptors differs from tissue to tissue. Progesterone is another hormone the ovaries make.",
        "does_note": "This is how each medication works in the body. It is not a promise of what any medication on this page will do for you. Whether one is appropriate for you is the clinician's decision. Prescription required.",
        "facts": ['Estradiol, the main estrogen at work inside human cells', "Estradiol pill, patch or gel", "Estradiol vaginal cream, plus progesterone if needed", "Non-hormonal: paroxetine pill or desvenlafaxine pill", "Medication and dose set by your clinician", "Clinician review every quarter at refill", "Labs ordered when merited, paid by the patient"],
        "journey": [
            ("Online intake", "You complete a full health intake. A licensed clinician engaged through our telehealth services partner reviews it, usually without a live appointment. A video visit is required in some states."),
            ("Prescription and labs", "If appropriate, the clinician prescribes and orders labs when they are merited. Labs are not in the program price and are paid by the patient."),
            ("Quarterly refill reviews", "Every quarter you update a short refill intake and the clinician reviews it before the next refill. A video visit is available on request."),
        ],
        "eligibility": "The clinician decides who is eligible from your intake and makes the final decision on every intake.",
        "faq": [
            ("Which medications are offered?", "Estradiol as a pill, patch or gel; estradiol vaginal cream, plus progesterone if needed; or a non-hormonal paroxetine pill or desvenlafaxine pill. Your clinician decides which, if any, is appropriate."),
            ("How am I billed?", "$79 per 4 weeks, charged as $237 every 12 weeks. Labs are not included."),
            ("Do I need labs?", "Your clinician orders labs when they are merited. Labs are not in the program price and are paid by the patient."),
            ("What if I am not prescribed?", "Draft placeholder, to be confirmed in writing by OpenLoop: if the clinician decides, for a medical reason, not to prescribe, nothing is ordered and the payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
        "safety": "Prescription medications have risks and side effects, and they are not right for everyone. Before deciding whether to prescribe, the clinician reviews your health history and every medication and supplement you take, so list them all in your intake. Ask the clinician or the pharmacy about the risks and side effects of anything you are prescribed, and follow the directions you are given. If you think you are having a medical emergency, call 911.",
        "open_items": [
            "The eligibility age. The page says only that the clinician decides.",
            "Which items are compounded and which are FDA-approved products, including each estradiol form. The template prints the compounded disclaimer on every program page, so each item must be labeled correctly before launch.",
            "The pharmacy that fills each item, its state licenses, and its LegitScript or NABP status.",
            "Important safety information for estradiol, progesterone and each non-hormonal pill, written or approved in writing by OpenLoop's clinical team.",
            "What labs cost the patient, and whether labs are needed before the first prescription.",
            "Whether progesterone if needed applies to every estradiol form or only the vaginal cream; the page follows the notes wording.",
            "What the $79 covers besides the medication, such as clinician reviews and shipping.",
            "When the patient is charged, and whether the cancel and refund terms apply, including part of a 12-week period; the FAQ uses them.",
            "Whether the category is in the signed Agile order.",
            "How the two non-hormonal pills, paroxetine and desvenlafaxine, may be named in a menopause program. The attorney and OpenLoop's clinical team must clear the wording, and the safety block must cover both.",
            "Menopause in the page title was cleared by vc-reviewer on Nov 18 2026, on condition the page never names a symptom or a result.",
        ],
    },
]

# Nov 25 2026: B12 MIC, L-Carnitine and Lipo-C, and hair for men and for women, approved by Dourado from OpenLoop's
# Service Agreement draft, which prices each in writing. Copy by vc-copy, checked by Vale. Vitality pages use the live
# template lines, licensed pharmacy and shipping included, as the live Glutathione page does. Hair keeps the refund line, which the
# agreement's refund terms cover, and swaps out the pharmacy line and shipping until OpenLoop confirms them for hair.
# Dec 1 2026: Dourado said push the six newer programs live. The line that said safety information would come before
# the page goes live could not be published, so every newer page carries this general statement, written by Vale and not
# reviewed. It is a stand-in: OpenLoop's clinical team still owes the safety information for each medication.
NEW_SAFETY = "Prescription medications have risks and side effects, and they are not right for everyone. Before deciding whether to prescribe, the clinician reviews your health history and every medication and supplement you take, so list them all in your intake. Ask the clinician or the pharmacy about the risks and side effects of anything you are prescribed, and follow the directions you are given. If you think you are having a medical emergency, call 911."

NEW_DRAFTS = [
    {
        "slug": "b12", "name": "B12 MIC", "cat": "Vitality", "group": "Vitality", "image": "products/b12.webp",
        "title": "B12 MIC Injection, Online Visit",
        "meta": "B12 MIC injection, vitamin B12 with methionine, inositol and choline. A licensed clinician decides. $145 every 4 weeks. Prescription required.",
        "lede": "Vitamin B12 combined with methionine, inositol and choline, prepared as an injection by a licensed compounding pharmacy and prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Injection", "Ships every 4 weeks"],
        "plans": [
            {"id": "monthly", "label": "Month to month", "price": "$145", "unit": "/4 wks", "note": "$145 every 4 weeks. Cancel any time."},
            {"id": "12week", "label": "3-month plan", "price": "$129", "unit": "/4 wks", "note": "$387 charged up front, shipped every 4 weeks."},
        ],
        "what_h": "What B12 MIC is",
        "what": [
            "B12 MIC is one injection that combines vitamin B12 with methionine, inositol and choline. MIC stands for those three added ingredients. Your clinician sets the dose, and a licensed compounding pharmacy prepares it to that prescription.",
            "Velacore coordinates the visit, an independent licensed clinician decides whether to prescribe, and the pharmacy fills the prescription. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. Whether B12 MIC is appropriate for you is the clinician's decision.",
        ],
        # What it does in the body, Dec 1 2026: vc-copy draft, wording as vc-reviewer required, sources in docs/what-it-does-drafts-dec1.md.
        "does": 'Vitamin B12 is a vitamin your body gets from food. The body uses it for growth, for cells to reproduce and for making blood cells. The liver is the main place the body stores it.',
        "facts": ['Vitamin B12, which the body uses to make new cells, including blood cells', "Vitamin B12 with methionine, inositol and choline", "Injection, with the dose set by your clinician", "Injection supplies and written instructions included", "Clinician review before refills", "Video visit on request, at no extra cost", "Patient support 24 hours a day"],
        "journey": [
            ("Online intake", "You answer questions about your health and history. A licensed clinician in your state reviews it, usually without a live appointment, or at a scheduled video visit. A video visit is required for the first prescription in some states."),
            ("First prescription", "If appropriate, the clinician prescribes for 24 weeks. Medication ships every 4 weeks."),
            ("Refill review at 24 weeks", "You update a short refill intake and the clinician reviews it before writing a 12-week refill."),
            ("Ongoing", "You can ask patient support for a video visit at any step, at no additional cost. For changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 and over, per our Terms of Service. The clinician makes the final decision on every intake.",
        "faq": [
            ("What is in a B12 MIC injection?", "Vitamin B12 combined with methionine, inositol and choline, prepared as one injection by a licensed compounding pharmacy. Your clinician sets the dose from your intake. Your written instructions cover how to use it."),
            ("Do I need labs?", "Your clinician will tell you if labs are recommended for you."),
            ("What does the price include?", "The medication, injection supplies and written instructions, clinician reviews, a video visit on request, and patient support 24 hours a day. There is no separate consultation or physician fee."),
            ("When will a clinician review my intake?", "Clinicians work from 7am to 7pm Central Time, not on holidays. Patient support is available 24 hours a day."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
        "safety": NEW_SAFETY,
        "open_items": [
            "Whether B12 MIC is in the signed Agile order. The Order Form the agreement refers to is not attached.",
            "Important safety information for B12 MIC, written or approved in writing by OpenLoop's clinical team.",
            "The B12 MIC ingredient list and strengths, in writing from OpenLoop. The agreement says only B12 MIC injection; the page uses the usual meaning, B12 with methionine, inositol and choline, which matches OpenLoop's own microdosing list but is not confirmed for this product. Cannot launch without it.",
            "The dose per injection and how often it is given. The agreement does not state it, so the page says only that the clinician sets the dose.",
            "The pharmacy that fills this program and its state licenses, in writing. The page says licensed compounding pharmacy, as the live pages do since Nov 30 2026, when OpenLoop advised against naming 503A.",
            "First prescription length. The agreement says 24 weeks, then a refill review at 24 weeks with 12-week refills; the Nov 2 proposal said 12-week prescriptions. The page follows the agreement.",
            "Clinician days. The agreement says every day, the live site says Monday to Friday from Jordan's Nov 24 answer. The page states hours only.",
            "OpenLoop's approval of this page before use, per the agreement's rule on patient-facing materials.",
        ],
    },
    {
        "slug": "l-carnitine", "name": "L-Carnitine", "cat": "Vitality", "group": "Vitality", "image": "products/l-carnitine.webp",
        "title": "L-Carnitine Injection, Online Visit",
        "meta": "L-carnitine injection by online visit. A licensed clinician decides. $145 every 4 weeks. Injection supplies included. Prescription required.",
        "lede": "L-carnitine, prepared as an injection by a licensed compounding pharmacy and prescribed only when a licensed clinician decides it is appropriate for you.",
        "chips": ["Prescription only", "Injection", "Ships every 4 weeks"],
        "plans": [
            {"id": "monthly", "label": "Month to month", "price": "$145", "unit": "/4 wks", "note": "$145 every 4 weeks. Cancel any time."},
            {"id": "12week", "label": "3-month plan", "price": "$129", "unit": "/4 wks", "note": "$387 charged up front, shipped every 4 weeks."},
        ],
        "what_h": "What L-carnitine is",
        "what": [
            "L-carnitine is an amino acid derivative the body makes. Your clinician sets the dose, and a licensed compounding pharmacy prepares it to that prescription.",
            "Velacore coordinates the visit, an independent licensed clinician decides whether to prescribe, and the pharmacy fills the prescription. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. Whether L-carnitine is appropriate for you is the clinician's decision.",
        ],
        # What it does in the body, Dec 1 2026: vc-copy draft, wording as vc-reviewer required, sources in docs/what-it-does-drafts-dec1.md.
        "does": 'L-carnitine is a substance your body makes on its own, mainly in the liver and kidneys, from two amino acids. Inside cells it works as a carrier. It picks up certain molecules and moves them into the mitochondria, a part of the cell. The kidneys take carnitine back from the urine, which limits how much the body loses.',
        "facts": ['A carrier molecule your body makes, mainly in the liver and kidneys', "L-carnitine injection", "Dose set by your clinician", "Injection supplies and written instructions included", "Clinician review before refills", "Video visit on request, at no extra cost", "Patient support 24 hours a day"],
        "journey": [
            ("Online intake", "You answer questions about your health and history. A licensed clinician in your state reviews it, usually without a live appointment, or at a scheduled video visit. A video visit is required for the first prescription in some states."),
            ("First prescription", "If appropriate, the clinician prescribes for 24 weeks. Medication ships every 4 weeks."),
            ("Refill review at 24 weeks", "You update a short refill intake and the clinician reviews it before writing a 12-week refill."),
            ("Ongoing", "You can ask patient support for a video visit at any step, at no additional cost. For changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 and over, per our Terms of Service. The clinician makes the final decision on every intake.",
        "faq": [
            ("Who sets the dose?", "Your clinician sets the dose from your intake. The injection is prepared by a licensed compounding pharmacy, and your written instructions cover how to use it."),
            ("Do I need labs?", "Your clinician will tell you if labs are recommended for you."),
            ("What does the price include?", "The medication, injection supplies and written instructions, clinician reviews, a video visit on request, and patient support 24 hours a day. There is no separate consultation or physician fee."),
            ("When will a clinician review my intake?", "Clinicians work from 7am to 7pm Central Time, not on holidays. Patient support is available 24 hours a day."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
        "safety": NEW_SAFETY,
        "open_items": [
            "Whether L-carnitine is in the signed Agile order. The Order Form the agreement refers to is not attached.",
            "Important safety information for L-carnitine, written or approved in writing by OpenLoop's clinical team.",
            "Lipo-C, approved by Dourado Nov 25 2026, is held off this page. vc-reviewer ruled the name reads as fat loss, which COMPLIANCE.md bars on Vitality pages. It returns only once OpenLoop gives its ingredients in writing, described by those ingredients, and the attorney decides whether its name may appear at all.",
            "The dose per injection and how often it is given, The agreement does not state it.",
            "The pharmacy that fills this program and its state licenses, in writing. The page says licensed compounding pharmacy, as the live pages do since Nov 30 2026, when OpenLoop advised against naming 503A.",
            "First prescription length. The page follows the agreement, 24 weeks then 12-week refills, the same as B12 MIC. The live Glutathione page, which the agreement gives the same journey, still says 4 weeks; settle both together.",
            "Clinician days. The agreement says every day, the live site says Monday to Friday. The page states hours only.",
            "OpenLoop's approval of this page before use, per the agreement's rule on patient-facing materials.",
        ],
    },
    {
        "slug": "hair-men", "name": "Men's Hair Loss", "cat": "Hair", "group": "Hair", "image": "products/hair-men.webp",
        # vc-reviewer Dec 1 2026: the program name is a condition, not a medication; and the alt text says what the picture shows.
        "start_what": "a prescription", "image_alt": "a dropper bottle, a foam spray bottle and a pill jar, each labeled Hair for Men",
        "title": "Hair Loss Online Visit for Men",
        "meta": "Hair loss online visit for men. Topical or oral options, no needle. A licensed clinician decides. From $65 every 4 weeks. Prescription required.",
        "lede": "An online visit about hair loss, with prescription options in topical forms or taken by mouth, prescribed only when a licensed clinician decides one is appropriate for you.",
        "chips": ["Prescription only", "Topical or oral, no needle", "Ships every 4 weeks"],
        "plans": [
            {"id": "monthly", "label": "Month to month", "price": "$65", "from": True, "unit": "/4 wks", "note": "Charged every 4 weeks at the price of the option your clinician prescribes. Cancel any time."},
            {"id": "12week", "label": "3-month plan", "price": "$62", "from": True, "unit": "/4 wks", "note": "12 weeks charged up front at the 12-week price of the option your clinician prescribes, shipped every 4 weeks."},
        ],
        # Dec 1 2026, Dourado: the price list, one row per price, so a patient sees at once what sets the price. Each row is
        # (every 4 weeks, 3-month plan per 4 weeks, 3-month plan up front, label or "", the options at that price). Same
        # facts as the first FAQ answer below; change both together.
        "tiers": [
            ("$65", "$62", "$186", "", ["Oral minoxidil 2.5 mg", "Oral dutasteride 0.5 mg"]),
            ("$75", "$72", "$216", "", ["Minoxidil 5% foam spray"]),
            ("$85", "$82", "$246", "", ["Topical finasteride 0.1%, minoxidil 7% and tretinoin 0.025%", "Topical minoxidil 5%, fluocinolone 0.01% and tretinoin 0.005%", "Topical dutasteride 0.1%, minoxidil 5% and tretinoin 0.025%", "Minoxidil 5% foam spray with oral finasteride 1 mg", "Oral minoxidil 2.5 mg, finasteride 1 mg, biotin 2.5 mg and nutrients 100 mg"]),
            ("$120", "$110", "$330", "Liposomal formulas", ["Topical minoxidil 5%, finasteride 0.25%, fluocinolone 0.01% and tretinoin 0.005%, liposomal formula", "Topical minoxidil 5%, finasteride 0.25% and biotin 1%, liposomal formula", "Oral minoxidil 2.5 mg, finasteride 1 mg and biotin 2.5 mg, liposomal formula"]),
        ],
        "tiers_note": "A biotin 10,000 mcg supplement is $35 every 4 weeks, or $105 up front for 12 weeks.",
        "what_h": "What the men's hair loss program is",
        "what": [
            "The program is a clinician review for hair loss in men. If the clinician decides to prescribe, the options include minoxidil or dutasteride on their own, and combinations of minoxidil with finasteride or dutasteride, some with tretinoin, fluocinolone, biotin or added nutrients. They come in topical forms, including a foam spray, or are taken by mouth. There is no injection.",
            "Velacore coordinates the visit, an independent licensed clinician decides whether to prescribe, and a licensed pharmacy fills the prescription. Some options are compounded. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. Whether any option is appropriate for you is the clinician's decision.",
        ],
        # What it does in the body, Dec 1 2026: vc-copy draft, wording as vc-reviewer required, sources in docs/what-it-does-drafts-dec1.md.
        "does": "Finasteride and dutasteride block an enzyme that turns testosterone into another hormone, called DHT. One form of that enzyme is found in several tissues, including hair follicles. Minoxidil widens small blood vessels by opening potassium channels, and an enzyme in the scalp changes it into its active form; its precise mechanism is not fully understood. Tretinoin is a retinoid, a compound related to vitamin A, and fluocinolone is a corticosteroid. Biotin is a B vitamin that works as a helper for several of the body's enzymes.",
        "does_note": "This is how each ingredient works in the body. It is not a promise of what any medication on this page will do for you, and it does not mean a medication is FDA approved for hair loss. Whether one is appropriate for you is the clinician's decision. Prescription required.",
        "facts": ['Finasteride and dutasteride block the enzyme that turns testosterone into DHT', "Topical options, including a foam spray", "Options taken by mouth", "No injection", "Option and strength set by your clinician", "Clinician review every 24 weeks at refill", "Patient support 24 hours a day"],
        "journey": [
            ("Online intake", "You answer questions about your health and history. A licensed clinician in your state reviews it, usually without a live appointment, or at a scheduled video visit when one is required. A video visit is required for the first prescription in some states."),
            ("Prescription", "If appropriate, the clinician chooses the option and strength and sends the prescription to a licensed pharmacy. Medication ships every 4 weeks."),
            ("Refill reviews every 24 weeks", "Every 24 weeks you update a short refill intake and the clinician reviews it before the next prescription. A video visit is available on request when it is merited. For changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 and over, per our Terms of Service. The clinician makes the final decision on every intake.",
        "faq": [
            ("Which options are offered, and what do they cost?", "$120 every 4 weeks, or $110 per 4 weeks on the 3-month plan, $330 up front, the liposomal formulas: topical minoxidil 5%, finasteride 0.25%, fluocinolone 0.01% and tretinoin 0.005%; topical minoxidil 5%, finasteride 0.25% and biotin 1%; oral minoxidil 2.5 mg, finasteride 1 mg and biotin 2.5 mg. $85, or $82 and $246 up front: topical finasteride 0.1%, minoxidil 7% and tretinoin 0.025%; topical minoxidil 5%, fluocinolone 0.01% and tretinoin 0.005%; topical dutasteride 0.1%, minoxidil 5% and tretinoin 0.025%; minoxidil 5% foam spray with oral finasteride 1 mg; oral minoxidil 2.5 mg, finasteride 1 mg, biotin 2.5 mg and nutrients 100 mg. $75, or $72 and $216 up front: minoxidil 5% foam spray. $65, or $62 and $186 up front: oral minoxidil 2.5 mg; oral dutasteride 0.5 mg. A biotin 10,000 mcg supplement is $35 every 4 weeks, or $105 up front for 12 weeks. Your clinician decides which, if any, is appropriate."),
            ("How am I billed?", "Month to month is charged every 4 weeks. The 3-month plan is charged up front and ships every 4 weeks. Your price depends on the option your clinician prescribes."),
            ("Who chooses the option and strength?", "Your clinician decides the option, the form and the strength from your intake."),
            ("Do I need labs?", "Your clinician will tell you if labs are recommended for you."),
            ("When will a clinician review my intake?", "Clinicians work from 7am to 7pm Central Time, not on holidays. Patient support is available 24 hours a day."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
        "safety": NEW_SAFETY,
        "open_items": [
            "Whether men's hair loss is in the signed Agile order. The Order Form the agreement refers to is not attached.",
            "Which options are compounded and which are FDA-approved generics used off label. The page says only that some options are compounded and makes no FDA claim for hair.",
            "The pharmacy that fills each option and its state licenses.",
            "Important safety information from OpenLoop's clinical team, including the pregnancy warnings for finasteride and dutasteride and how biotin can interfere with some lab tests.",
            "Eligibility age. The page uses 18 and over from our Terms of Service; confirm OpenLoop sets no other age for this program.",
            "Whether a video visit costs anything. The agreement says video as merited and does not state a cost.",
            "Whether options can be combined, for example a topical with an oral option, and how that is priced.",
            "What nutrients 100 mg contains.",
            "Whether the biotin supplement is sold on its own or only with a prescription option. If it is sold on its own, the lowest price is $35, not $65, and the price box must change. A supplement may also need its own wording on a prescription-only page.",
            "Whether the minoxidil 5% foam spray is a prescription item or an over-the-counter product filled through the program.",
            "OpenLoop's approval of this page before use, per the agreement's rule on patient-facing materials.",
        ],
    },
    {
        "slug": "hair-women", "name": "Women's Hair Loss", "cat": "Hair", "group": "Hair", "image": "products/hair-women.webp",
        # vc-reviewer Dec 1 2026: the program name is a condition, not a medication; and the alt text says what the picture shows.
        "start_what": "a prescription", "image_alt": "a dropper bottle, a foam spray bottle and a pill jar, each labeled Hair for Women",
        "title": "Hair Loss Online Visit for Women",
        "meta": "Hair loss online visit for women. Topical or oral options, no needle. A licensed clinician decides. From $65 every 4 weeks. Prescription required.",
        "lede": "An online visit about hair loss, with prescription options in topical forms or taken by mouth, prescribed only when a licensed clinician decides one is appropriate for you.",
        "chips": ["Prescription only", "Topical or oral, no needle", "Ships every 4 weeks"],
        "plans": [
            {"id": "monthly", "label": "Month to month", "price": "$65", "from": True, "unit": "/4 wks", "note": "Charged every 4 weeks at the price of the option your clinician prescribes. Cancel any time."},
            {"id": "12week", "label": "3-month plan", "price": "$62", "from": True, "unit": "/4 wks", "note": "12 weeks charged up front at the 12-week price of the option your clinician prescribes, shipped every 4 weeks."},
        ],
        # Dec 1 2026: the price list, see the men's program above. Same facts as the first FAQ answer below.
        # vc-reviewer Dec 1 2026: the same topical combination is sold at $85 and, as a liposomal formula, at $120, so each
        # liposomal option says so in its own line. Also to confirm against the agreement PDF: biotin 25 mg in the $75 row,
        # where every other oral combination says 2.5 mg.
        "tiers": [
            ("$65", "$62", "$186", "", ["Oral minoxidil 2.5 mg", "Oral spironolactone 50 mg or 100 mg"]),
            ("$75", "$72", "$216", "", ["Minoxidil 5% foam spray", "Oral minoxidil 1 mg, biotin 25 mg and nutrients 100 mg"]),
            ("$85", "$82", "$246", "", ["Topical minoxidil 5%, fluocinolone 0.01% and tretinoin 0.005%", "Topical dutasteride 0.1%, minoxidil 5% and tretinoin 0.025%"]),
            ("$120", "$110", "$330", "Liposomal formulas", ["Topical minoxidil 5%, fluocinolone 0.01% and tretinoin 0.005%, liposomal formula", "Oral minoxidil 2.5 mg and biotin 2.5 mg, liposomal formula"]),
        ],
        "tiers_note": "A biotin 10,000 mcg supplement is $35 every 4 weeks, or $105 up front for 12 weeks.",
        "what_h": "What the women's hair loss program is",
        "what": [
            "The program is a clinician review for hair loss in women. If the clinician decides to prescribe, the options include minoxidil on its own or combined with tretinoin, fluocinolone, biotin or added nutrients, a topical combination with dutasteride, and spironolactone taken by mouth. They come in topical forms, including a foam spray, or are taken by mouth. There is no injection.",
            "Velacore coordinates the visit, an independent licensed clinician decides whether to prescribe, and a licensed pharmacy fills the prescription. Some options are compounded. Compounded medications are not FDA approved and are not reviewed by the FDA for safety or efficacy. Whether any option is appropriate for you is the clinician's decision.",
        ],
        # What it does in the body, Dec 1 2026: vc-copy draft, wording as vc-reviewer required, sources in docs/what-it-does-drafts-dec1.md.
        "does": "Minoxidil widens small blood vessels by opening potassium channels, and an enzyme in the scalp changes it into its active form; its precise mechanism is not fully understood. Spironolactone blocks the receptors for aldosterone, a hormone that acts on the kidneys. Dutasteride blocks the enzymes that turn testosterone into another hormone, called DHT. Tretinoin is a retinoid, a compound related to vitamin A, and fluocinolone is a corticosteroid. Biotin is a B vitamin that works as a helper for several of the body's enzymes.",
        "does_note": "This is how each ingredient works in the body. It is not a promise of what any medication on this page will do for you, and it does not mean a medication is FDA approved for hair loss. Whether one is appropriate for you is the clinician's decision. Prescription required.",
        "facts": ['Minoxidil widens small blood vessels by opening potassium channels', "Topical options, including a foam spray", "Options taken by mouth", "No injection", "Option and strength set by your clinician", "Clinician review every 24 weeks at refill", "Patient support 24 hours a day"],
        "journey": [
            ("Online intake", "You answer questions about your health and history. A licensed clinician in your state reviews it, usually without a live appointment, or at a scheduled video visit when one is required. A video visit is required for the first prescription in some states."),
            ("Prescription", "If appropriate, the clinician chooses the option and strength and sends the prescription to a licensed pharmacy. Medication ships every 4 weeks."),
            ("Refill reviews every 24 weeks", "Every 24 weeks you update a short refill intake and the clinician reviews it before the next prescription. A video visit is available on request when it is merited. For changes or to cancel, message patient support."),
        ],
        "eligibility": "Adults 18 and over, per our Terms of Service. The clinician makes the final decision on every intake.",
        "faq": [
            ("Which options are offered, and what do they cost?", "$120 every 4 weeks, or $110 per 4 weeks on the 3-month plan, $330 up front, the liposomal formulas: topical minoxidil 5%, fluocinolone 0.01% and tretinoin 0.005%; oral minoxidil 2.5 mg and biotin 2.5 mg. $85, or $82 and $246 up front: topical minoxidil 5%, fluocinolone 0.01% and tretinoin 0.005%; topical dutasteride 0.1%, minoxidil 5% and tretinoin 0.025%. $75, or $72 and $216 up front: minoxidil 5% foam spray; oral minoxidil 1 mg, biotin 25 mg and nutrients 100 mg. $65, or $62 and $186 up front: oral minoxidil 2.5 mg; oral spironolactone 50 mg or 100 mg. A biotin 10,000 mcg supplement is $35 every 4 weeks, or $105 up front for 12 weeks. Your clinician decides which, if any, is appropriate."),
            ("How am I billed?", "Month to month is charged every 4 weeks. The 3-month plan is charged up front and ships every 4 weeks. Your price depends on the option your clinician prescribes."),
            ("Who chooses the option and strength?", "Your clinician decides the option, the form and the strength from your intake."),
            ("Do I need labs?", "Your clinician will tell you if labs are recommended for you."),
            ("When will a clinician review my intake?", "Clinicians work from 7am to 7pm Central Time, not on holidays. Patient support is available 24 hours a day."),
            ("What if I am not prescribed?", "If the clinician decides, for a medical reason, not to prescribe, nothing is ordered and your program payment is refunded in full."),
            ("Can I cancel?", "Yes. Cancel any time for any reason by messaging patient support. Cancel at least 72 hours before your next billing date, or that charge still goes through. Payments already made are not refunded when you cancel, and your program continues to the end of the period you paid for."),
        ],
        "safety": NEW_SAFETY,
        "open_items": [
            "Whether women's hair loss is in the signed Agile order. The Order Form the agreement refers to is not attached.",
            "Which options are compounded and which are FDA-approved generics used off label, including oral spironolactone. The page says only that some options are compounded and makes no FDA claim for hair.",
            "The pharmacy that fills each option and its state licenses.",
            "Important safety information from OpenLoop's clinical team, including the pregnancy warnings for spironolactone and dutasteride and how biotin can interfere with some lab tests.",
            "Eligibility age. The page uses 18 and over from our Terms of Service; confirm OpenLoop sets no other age for this program.",
            "Whether a video visit costs anything. The agreement says video as merited and does not state a cost.",
            "Whether options can be combined, for example a topical with an oral option, and how that is priced.",
            "What sets the liposomal formulas at $120 apart from the standard topical at $85, in plain words for the page.",
            "What nutrients 100 mg contains.",
            "Whether the biotin supplement is sold on its own or only with a prescription option. If it is sold on its own, the lowest price is $35, not $65, and the price box must change.",
            "Whether the minoxidil 5% foam spray is a prescription item or an over-the-counter product filled through the program.",
            "OpenLoop's approval of this page before use, per the agreement's rule on patient-facing materials.",
        ],
    },
]

HAIR_SWAPS = [s for s in SWAPS if "efund" not in s[0]] + [
    ("a licensed pharmacy fills your order and ships it to you. If the clinician declines for a medical reason, your payment is refunded in full.",
     "a licensed pharmacy fills your order and ships it to you. If the clinician declines for a medical reason, your payment is refunded in full."),
]
for _d in NEW_DRAFTS:
    _d["swaps"] = HAIR_SWAPS if _d["group"] == "Hair" else []
DRAFTS += NEW_DRAFTS

for _d in DRAFTS:
    _d.setdefault("swaps", SWAPS)
    if SAME_TERMS:
        _d["swaps"] = []
        _lead = "Draft placeholder, to be confirmed in writing by OpenLoop: "
        _d["faq"] = [(q, a[len(_lead)].upper() + a[len(_lead) + 1:] if a.startswith(_lead) else a) for q, a in _d["faq"]]

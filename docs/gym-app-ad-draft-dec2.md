# Gym app ad, Crunch Deals listing, revised draft, Dec 2 2026

Draft by vc-ads. Drafts only. Nothing is sent, posted or submitted. This is a gym placement, so it does not wait for LegitScript, Dourado's call Nov 30 2026, but it still needs live intake links and a vc-reviewer PASS before Kevin gets any file. Start pages are still placeholders until OpenLoop sends the intake links, so the tap-through leads to a page where a visit cannot begin yet. Hold the file until that changes.

Evidence tags: [platform policy] checklist in the vc-ads skill. [our data] prices from docs/pricing-research.md and audit-config.json, as the Crunch listing uses them. [vendor claim, unconfirmed] shipping.

## 1. App ad copy

The app cannot scan, so the QR code, "Scan or visit" and the address on the picture all go. One button replaces them.

Headline chosen by Dourado Dec 2 2026: B. The "As low as $145" badge stays off. Options were:

- A, recommended: "Yep. You're looking at a peptide ad." Hook: the plain, self-aware opener Dourado chose. Kept because vc-reviewer passed this exact line on Dec 1, with a limit, see flag 3.
- B: "Yep. You're looking at a prescription ad." Hook: same tone, no drug class, so it is true whatever the picture shows.
- C: "Yep. Those are prices. Tap to start." Hook: the price is the news, and the tap is the action.

Body, shown with the three price lines. Prices are month to month, no prepay needed [our data]:

    Sermorelin $229
    Tirzepatide $249
    Glutathione $145
    All every 4 weeks. Cancel any time.

    Not prescribed? Your program payment is refunded in full.
    Also: Semaglutide, Microdosing GLP-1 and NAD+ programs.

Button text, three options: "Start online" as the recommended one, "See prices and start", "Tap to start". The button goes to www.velacorehealth.com/gym.html, the matched list page, since it holds the prices, the refund line and the disclaimers and nothing else competes with the promise. Fix the page lede first, flag 2. The tap-through carries these tags, all spelled out: utm_source=primetime, utm_medium=gym_app, utm_campaign=velacore-health-app, utm_content=rx-yep-v1.

Disclaimer line, one line, the longest the app allows, never smaller than the body text: "Prescription required. 18+. An independent licensed clinician decides. Compounded medications are not FDA approved. Product images are illustrations." This is the Dec 1 ruling line from docs/plan-crunch-gym-screens.md. If the app has a text field under the picture, use the fuller version from docs/crunch-app-listing.md and add "The pharmacy labels your medication."

Cut from the TV version, on purpose: the QR code, "Scan or visit", the web address on the picture, and the red "As low as $145" badge, see flag 1. Do not write "Shipping included", use "ships to your door" only if a line is needed, see flag 4. Value points kept to the three allowed: no consultation fee, cancel any time, full refund if the clinician does not prescribe. No gift, free item or bonus is tied to a prescription.

Policy check against the vc-ads checklist, all pass as written: only public-site products named, no efficacy or outcome words, no before and after, no brand names, "FDA approved" appears only inside "not FDA approved", prescription required and clinician decides present, no coaching, price shown with its real condition, no condition or personal attribute, 18+, no testimonial.

## 2. Image brief and layout notes for the vial picture

- Keep the approved floating vial picture as is, the Dec 1 reviewed assets in assets-in/gym. Do not add or change any vial. A new Gemini edit goes back to vc-reviewer to check for stray products and label text.
- Phone first. The app strip is small, so the picture carries the headline and three price lines only. Everything else moves to the text under the picture and the button.
- Headline in the top third, vials in the middle, price lines at the bottom, the Velacore Health logo small in a corner. One flat background color from docs/BRAND.md, pine text, one accent.
- No body, gym, scale, tape measure or fitness imagery, no number that reads as a result. No red badge.
- Show the picture so the vials and price lines do not collide with the app's own button overlay. Ask Kevin for the exact pixel size and safe margins before building.
- Check at actual phone size: the headline, the three prices and "every 4 weeks" must read at 375 px wide.
- Check that the NAD+ vial is not in a picture whose headline says peptide, see flag 3.

## 3. Note to Kevin, for Dourado to send or approve

Hi Kevin, thank you for getting our ad into the app. One fix on our side: the version you ran has a QR code and "Scan or visit", which cannot be scanned inside the app, so we are sending a new version with a tap button that opens our page directly. Could you also rename the campaign from "Velacore GLP-1s" to "Velacore Health"? We offer more than GLP-1 programs, and the name should match the company. Please tell us the picture size and safe margins the app uses, whether the button text and link can be set on your side, and whether you can share view and tap counts each week. Thank you, Bryan Dourado, Velacore Health.

Drafted for Dourado to send himself. vc-ads sends nothing.

## 4. Policy flags

1. "As low as $145", the real answer. For the six programs on the ad it is true and needs no prepay: $145 is Glutathione month to month, every 4 weeks, the lowest of Sermorelin $229, Tirzepatide $249, Glutathione $145, Semaglutide $209, Microdosing $179 and NAD+ $229 [our data]. The 12-week price of $129 needs a prepay and is not used anywhere. But the line reads as the lowest price Velacore has, and the gym page lists all twelve live programs, including hair from $65. So a visitor would tap through and find a lower price than the badge. Not harmful, but it is a mismatch the checklist's "real price with real conditions" rule does not want. Recommendation: drop the badge. If Kevin needs a tag, use "Glutathione $145 every 4 weeks". Do not say "As low as" unless the page below matches.
2. The gym page says "You scanned the code at the gym" in its opening line, and in the page file tools/build_gym.py. An app visitor did not scan. Before this runs, Vale needs a neutral version or an app version of that line, for example "You are here from a gym ad". Also the title and meta read "Before You Start a GLP-1 Program" while the ad now leads with peptides, a small break in one promise per ad. The cards and disclaimers on the page are fine and carry prescription required and the FDA sentence.
3. "Peptide ad". vc-reviewer passed "Yep. You're looking at a peptide ad." on the duo picture only, and not in rotation with the GLP-1 line, Dec 1. This draft's three priced products are all peptides, but the "Also" line names NAD+, which is a coenzyme and not a peptide. Cleanest fix: either use headline B, or make the "Also" line peptide only, which removes NAD+ from the sentence, or keep it and have vc-reviewer rule on the mix. Needs a new reviewer ruling for this version.
4. Shipping. Not written. The refund policy and terms pages still say shipping is included and Dourado has the signed-agreement check listed in docs/launch-wording-dec1.md. Until OpenLoop confirms it in writing, no shipping claim in the ad.
5. Gate. The Start pages are placeholders until OpenLoop sends the intake links, and the OpenLoop agreement is not signed. Do not give Kevin the file until a visit can begin.
6. The Primetime placement is not in docs/plan-crunch-gym-screens.md, which covers Crunch only. Dourado's Nov 30 exception names Crunch gym screens. Confirm the exception covers Primetime in writing, or this one waits for LegitScript like Meta and Google.
7. Age. A gym app cannot be age-targeted, so 18+ stays in the disclaimer. Sexual Health is 21 and over and is not named in this ad. Keep it out.
8. Tracking is weak. The only conversion we can measure is the click on a Start visit link on our site, tagged with the UTMs above, and GA4 counts the gym page visit. Reconcile against OpenLoop's weekly payout counts. No pixel on OpenLoop's hosted pages yet.
9. Campaign name: "Velacore Health" is the right name. "Velacore GLP-1s" names a drug class in the placement, ties the brand to GLP-1 in a gym, and does not match the peptide ad.
10. Not reviewed yet. Send to vc-reviewer before Dourado approves anything.

Next step: Dourado picks headline A, B or C and says whether to drop the badge, then Vale fixes the gym page lede and vc-reviewer rules on the pictured copy.

vc-ads

FOR DOURADO, Velacore Health

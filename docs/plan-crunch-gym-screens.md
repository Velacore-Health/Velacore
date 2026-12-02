# Plan: Crunch Fitness Perks Partners, gym screens and app

Started Nov 30 2026 on Dourado's decision to join. Draft by Vale. The filled forms live in `_private/crunch/`, never committed.

## What we are buying

- 5 Peak Results gym memberships for $150 a month, for people Dourado names on the form.
- Included: a listing in the Crunch app under Crunch Deals, ads on Crunch TV, a free vendor table at gym events, a social media listing, local cross promotion.
- Ad spec from EJ, the general manager, by email: 1920 by 1080, a landscape TV screen, used on all their channels.
- Reach: EJ says about 14,000 members across the three area gyms. His number, unconfirmed.

## Terms to know before signing

- Billing is monthly by card or bank draft, and a valid card or account must stay on file.
- $150 a month is charged even with fewer than 5 members named.
- Canceling takes 30 days' notice, after 60 days in the program. So the real minimum is about three months, not one.
- The free month if submitted by Nov 30 is in EJ's email only, not on either form. Ask him to confirm it in a reply.

## The gate: nothing goes on screen until a patient can start a visit

Today every Start button leads to a placeholder, because the OpenLoop agreement is not signed and the intake links have not arrived. An ad seen in December would send people to a site where they cannot begin. So:

1. Join now to lock the free month and the memberships.
2. Tell EJ the ad goes up when visits open, and he will get the files then.
3. Build the ads and the landing page now as drafts, so they are ready the day the intake links arrive.

LegitScript: decided by Dourado Nov 30 2026, gym screens do not wait for it. Meta and Google still do. The gym ads still need live intake links and a vc-reviewer PASS.

## The ad

One promise, one picture, one way to act. Static, 1920 by 1080.

- Readable from across a gym floor: a headline of about six words, the price line, the logo, and nothing else.
- Viewing spec from Dourado, Nov 30 2026: a 55 inch TV read from about 30 feet, with a clear call to action. A 55 inch screen is about 27 inches tall, so 40 px is one inch of letter. Headline letters stand 3 inches or more, so a headline is 28 characters or fewer, 34 at most. The price and the action line stand over 1 inch. A QR code cannot be scanned from 30 feet at any size that fits the screen, so the web address is the action at distance and the code serves people who walk up. The test: shrink the file to 300 px wide, about what the screen looks like from 30 feet, and the headline, the price and the address must still read. Layout: the tv theme in tools/make_gym_ads.py.
- A QR code large enough to scan from a treadmill, a third of the screen height, on the left under the words, plus a short web address beside it for people who will not scan. The photo keeps the right side.
- Brand look from `docs/BRAND.md`: type first, one flat color, with the vial trio photo on a card. Dourado decided Nov 30 2026 to keep our labelled vials on the gym ads, after seeing the ruling that follows. Earlier the same day: Changed Nov 30 2026: vc-ads and vc-reviewer ruled out any Velacore-labelled vial on a gym screen, after FDA letters reported from Feb and Mar 2026 on compounded drugs pictured under a telehealth firm's own name. Pictures allowed: a plain phone outline holding the QR code, a paper price tag reading the full price line, a blank form with no health field.
- The price exactly as the site shows it, every 4 weeks, from the program data.
- Fine print on every version, at 28 px so it can be read: prescription required, for adults 18 and over since a gym screen cannot be age-targeted, an independent licensed clinician decides, the site's exact FDA sentence, and the note that product images are illustrations and the pharmacy labels the medication.
- Changed Dec 1 2026, vc-reviewer's ruling on Dourado's ask for minimal fine print: the TV ad carries one line at 24 px or larger, never smaller, "Prescription required. 18+. An independent licensed clinician decides. Compounded medications are not FDA approved. Product images are illustrations." The pharmacy-labels sentence and the full FDA sentence live on /gym, which must keep them while the QR code points there. An unreadable disclosure counts as none. The app listing text carries the full line, docs/crunch-app-listing.md.
- No "Shipping included" until OpenLoop confirms it in writing.

New year angle, allowed:

- "New year. Start online with a licensed clinician."
- "GLP-1 programs, prescribed online. From $179 every 4 weeks."
- "Start your visit in a few minutes. Refunded in full if not prescribed."

Never, and doubly so in a gym, where the room itself implies weight results:

- "New year, new you", "lose", "drop", "transform", any weight number, before and after, body photos, gym or fitness imagery tied to the medication.
- Anything that suggests the drug improves workouts, energy or recovery.

## The files, built Nov 30 2026

Made by `python -I tools/make_gym_ads.py`, written to `_private/crunch/ads/`, never committed. The QR code comes from `tools/qr.py`, written here so nothing had to be installed; scan every file with a phone before it goes to EJ.

Fourth set, Nov 30 2026, waiting on Dourado's pick. He rejected the calm set, then the dark pine set of service jokes, both in git history, and asked for lines that speak to people who are curious and hesitant, in a color that stands out beside the white and blue ads on the screens.

What the research said, industry surveys, not our data: from Tebra's own page, 60 percent wanted to ask about it and did not, 1 in 2 assume it is too expensive to bring up, and 1 in 4 feared the provider would dismiss the request; an earlier draft of this line gave 29 percent embarrassed and half fearing a diet and exercise answer, which vc-reviewer could not find on Tebra's page on Nov 30 2026, so both were removed; 57 percent do not know where to get it and 52 percent think they cannot afford it, Ro. So the ads answer four hesitations: asking, being brushed off, the price, where to start.

Type-led posters, no photo, plum or mint from the logo family. All passed by vc-reviewer:

- velacore-gym-searched: "Searched GLP-1s. Asked nobody."
- velacore-gym-curious: "GLP-1 curious?"
- velacore-gym-price-first: "We'll say the price first."
- velacore-gym-just-looking: "Just looking? Scan."
- velacore-gym-boring-form: "Step one is a boring form."
- velacore-gym-no-shame: "No shame in asking."

Also passed and spare: "Your couch. Clinician's call. Your door." "A clinician decides. Not the comments." "It's a question, not a confession." "Skip the office. Not the clinician." "A clinician reviews what you wrote." "It starts with a form."

Blocked by vc-reviewer, do not re-propose: Dourado's "GPS isn't cheating" idea and every "isn't cheating" or tool line, because a charge of cheating assumes a result, so beside a GLP-1 in a gym it is an implied outcome claim; "It's a prescription", which sounds certain; "Ask a licensed clinician", since the first step is a form; "New year, new you"; "The gym is packed. The visit's online." Not usable as facts: no blood work, discreet, no pharmacy counter, shipping included, and no consultation fee until the signed agreement shows it.

Open: plum is the Women's HRT program color in docs/BRAND.md and program colors are not backgrounds there. If Dourado picks plum, the guide changes first.

Before any file goes to EJ: intake links live, the /gym page built and passed, OpenLoop's written OK on patient-facing material if the signed agreement keeps that clause, the refund clause rechecked in the signed agreement, and a phone scan of each file.

## Where the QR code goes

Per `docs/strategy-ad-list-pages.md`: a matched page, not the home page.

- Address: velacorehealth.com/gym, noindex, out of the menu and sitemap.
- Content: "What to know before you start a GLP-1 program with Velacore", service facts only, then Start your visit.
- The QR code stays a short address so it scans from a distance. Only the gym ads lead to /gym, so the page address itself counts gym visits; if needed, a Netlify rule can forward /gym with utm_source=crunch and utm_medium=gym_screen added.
- Built as a hidden draft now and published only when the intake links are live.

## The Crunch app listing

The listing sits under Crunch Deals, where members expect a discount. Our prices are the partner's fixed prices, so we cannot offer a member discount without OpenLoop's written OK. Until then the listing is the same ad and link with no deal. Ask OpenLoop whether a promo code is possible.

## The vendor table

Useful later, with care: the table hands out a card with the QR code and answers questions about how the service works. No one at the table gives medical advice, discusses a person's health, or collects names or health details. Anyone who asks a medical question is pointed to the clinician inside the visit.

## Who does what

- Dourado: fills the blanks, signs, sends the forms to EJ, names the 5 members, asks EJ to confirm the free month in writing.
- vc-ads and vc-copy: two or three ad versions and the gym page copy.
- Vale: builds the 1920 by 1080 files and the hidden gym page from the program data.
- vc-reviewer: passes every ad and the page before Dourado sees them.
- Dourado: approves the push and the files sent to EJ.

FOR DOURADO, Velacore Health

## Dec 1 2026 copy rounds and vc-reviewer rulings

All built on the floating Semaglutide, Tirzepatide and NAD+ picture, assets-in/gym/hero-glp-nad-float.jpg, by tools/make_gym_ads.py into _private/crunch/ads. Every file below passed vc-reviewer as a draft; none runs before the gate above.

- Price set, docs/gym-ads-edgy-dec1.md: 11 of 15 passed. Built: Yes, we put the price right here.; Asking isn't admitting anything.; Fine. We'll show you the price. "On a TV" became "right here" so the line is true in the app.
- Concept set, docs/gym-ads-concepts-dec1.md: 17 of 20 passed. Built: Who decides if you get this?; Sorry, you can't just buy these.; Your phone is the waiting room.; This one comes to your door. Blocked: This menu needs a clinician's OK; Put your phone away after this. "The clinician can say no." was built, then dropped on Dourado's word as too negative.
- Easy set, docs/gym-ads-easy-dec1.md: 14 of 15 passed. Built: Save it for later. It'll wait.; This form keeps your hours.; Start with typing, not talking. with "Then a licensed clinician reviews it."; Start it in your pajamas.; Your front door does the pickup., which replaces This one comes to your door. Blocked: Your couch makes a fine lobby.
- Bold set, docs/gym-ads-bold-dec1.md: 13 of 15 passed. Built: Ghost the clipboard. Scan this.; We showed our prices. Your move.; Call for pricing? Nah. Scan it.; Don't make us beg. Scan it. with "It only opens the prices and steps."; This QR code double dares you., "This button" in the app. Changed: There's no hold music becomes Skip the hold music; Scan it before you overthink it becomes Scan it. Then overthink it. Blocked with no rewrite: Scan it like nobody's watching.
- Where the line is, vc-reviewer: attitude aimed at the scan, at Velacore or at how healthcare usually works may go as far as Dourado likes. A line crosses when it says nobody will see, do not think about it, there is no human involved, or no commitment in a way that covers prepaid plans.
- Every ad: prices in three columns with "All every 4 weeks. Cancel any time.", the one-line fine print, "ships to your door" never "shipping included", app strips say tap and carry no address.
- Later Dec 1, Dourado's picks from the bold set, all passed and built: Waiting rooms are overrated. Scan.; Point your phone here. Bold move., "Tap right here" in the app, which is true only if tapping the Crunch strip opens /gym, ask Crunch; Phone's already out. Scan it. with vc-reviewer's second line "Step one is a form, any hour."; You looked. Might as well scan.
- Discretion lines Dourado liked, all BLOCKED by vc-reviewer: Scan it like nobody's watching.; Scan it. We won't tell.; Scan it. Act casual. or Act normal. A line is blocked if it only works because someone might see you or because Velacore keeps a secret; data is shared with the clinician, pharmacy and platform, and page visits are measured. The shrug passes: the scan as ordinary, not hidden.
- Weight lines Dourado proposed, "We would never call you fat" and "here at the gym to lose weight, we make that journey easier", are outside CLAUDE.md's hard rule on outcome claims and were not written.
- Name-the-drug set, docs/gym-ads-elephant-dec1.md: 9 of 15 passed. Built on the trio: Everyone's got a GLP-1 opinion.; GLP-1. There, we said it.; You've heard about GLP-1s.; Scan it like you own the place.; Scanning a price list isn't news. Blocked: A GLP-1 ad. At the gym. Bold.; You know what GLP-1s are. Scan.; Scan it in plain sight.; Scan it. Wave if you like. Any line that calls the whole screen "the GLP-1 ad" or "GLP-1 prices" is true only on a GLP-1-only picture, since NAD+ is not a GLP-1.
- Dourado's "You're literally looking at a GLP-1 ad at the gym." BLOCKED, GLP-1 plus gym implies a weight result. Passes only as "Yep. You're looking at a GLP-1 ad.", second line "Prices are right there. Scan it." or "Tap it.", on a Semaglutide and Tirzepatide picture with two price columns, after vc-reviewer checks the Gemini edit for any trace of the NAD+ vial. "Caught", "busted" or "don't look now" fall under the discretion block.
- Built later Dec 1: "Yep. You're looking at a GLP-1 ad." on assets-in/gym/hero-glp-duo-float.jpg, the trio with NAD+ removed in Gemini, two price columns; vc-reviewer PASS, no trace of NAD+ left. All ads rebuilt with deband, a fine grain and lossless backgrounds after Dourado saw banding in the glow; vc-reviewer spot-check PASS, labels still sharp.
- Trio "Yep" set, docs/gym-ads-trio-yep-dec1.md: vc-reviewer passed 12 of 15. Built on the trio: Yep. Those are GLP-1s and NAD+.; Yep. You're looking at an Rx ad.; Yep. All three are compounded.; Prescription isn't a dirty word.; GLP-1s and NAD+ walk into an ad. Changed: "Rx ads usually skip the price" becomes "An Rx ad with the price on it.", unsourced market claim; "NAD+? Yep, that's Rx too" becomes "NAD+? Yep, ours is Rx too." Blocked: Not a supplement. Rx only., an implied comparison with over-the-counter NAD+; Bold place for an Rx ad, right?, the gym joke, use "An Rx ad. With prices. Bold."; Not FDA approved. Said up front., puts "FDA approved" in the biggest type. NAD+ is a coenzyme, not a peptide; even Hims labels it so. Never call the trio a peptide ad. Run only one "Rx ad" line at a time.
- Umbrella word ruling, Dec 1: "Peptides+" and "Peptides & more" BLOCKED, confusion with the Hims program name and vague. Passed: "Yep. Peptides. Plus NAD+." on the trio, Plus always a separate word, never "+"; "Yep. You're looking at a peptide ad." on the duo only, not in the same rotation as the GLP-1 ad line. Not built, Dourado moved on to the line below.
- Built: "Yep. You're looking at a GLP-1 ad." on the duo with one quiet line "Also: NAD+, Glutathione and Sermorelin programs.", Dourado's idea instead of more vials; vc-reviewer PASS. /gym now carries a Glutathione card so the page matches the line.
- Dec 2 2026, Dourado chose headline B for the app, listing and TV: "Yep. You're looking at a prescription ad." vc-reviewer PASS, the spelled-out form of the Dec 1 Rx ad line. Run one Rx line at a time: this replaces the peptide, Rx and GLP-1 lines, never joins them. Files: _private/crunch/ads/velacore-gym-rx-yep-ad*.png. The listing was found live Dec 2 with the TV picture and no link; the reply to Kevin is docs/email-kevin-reply-dec2.md.

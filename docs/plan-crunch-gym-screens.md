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
- A QR code large enough to scan from a treadmill, a third of the screen height, on the left under the words, plus a short web address beside it for people who will not scan. The photo keeps the right side.
- Brand look from `docs/BRAND.md`: the vial trio photo, pine and white, one accent.
- The price exactly as the site shows it, every 4 weeks, from the program data.
- Fine print on every version, at 28 px so it can be read: prescription required, for adults 18 and over since a gym screen cannot be age-targeted, an independent licensed clinician decides, the site's exact FDA sentence, and the note that product images are illustrations and the pharmacy labels the medication.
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

Bold set, Nov 30 2026, after Dourado asked for more edge: dark pine panel, huge white type, the vials on a bright card. Headlines by vc-copy, all passed by vc-reviewer.

- velacore-gym-spotter: "Your spotter can't prescribe." Show EJ the exact line before it airs.
- velacore-gym-refund: "Not prescribed? Refunded in full."
- velacore-gym-insurance: "Insurance not invited."
- velacore-gym-new-year: "New year. Start online with a licensed clinician." January only, then retired.

Ruled out: "New year, new you" and "It's never too late to start", which read as a weight promise or a pep talk next to a GLP-1 in a gym; "The gym is packed. The visit's online.", blocked because it sets the medication against the workout and knocks the host. The first calm set is in git history.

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

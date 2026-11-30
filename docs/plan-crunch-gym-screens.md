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

Open question for Dourado: our written rule says no paid ads run before LegitScript. That rule was written for Meta and Google, which require it. Crunch does not. Whether gym screens wait for LegitScript too is his call.

## The ad

One promise, one picture, one way to act. Static, 1920 by 1080.

- Readable from across a gym floor: a headline of about six words, the price line, the logo, and nothing else.
- A QR code large enough to scan from a treadmill, at least a third of the screen height, on the right, plus a short web address under it for people who will not scan.
- Brand look from `docs/BRAND.md`: the vial trio photo, pine and white, one accent.
- The price exactly as the site shows it, every 4 weeks, from the program data.
- "Prescription required" and the FDA compounded-medication disclaimer, in the site's exact words, in small type on every version.

New year angle, allowed:

- "New year. Start with a physician review."
- "GLP-1 programs, prescribed online. From $179 every 4 weeks."
- "Start your visit in a few minutes. Refunded in full if not prescribed."

Never, and doubly so in a gym, where the room itself implies weight results:

- "New year, new you", "lose", "drop", "transform", any weight number, before and after, body photos, gym or fitness imagery tied to the medication.
- Anything that suggests the drug improves workouts, energy or recovery.

## Where the QR code goes

Per `docs/strategy-ad-list-pages.md`: a matched page, not the home page.

- Address: velacorehealth.com/gym, noindex, out of the menu and sitemap.
- Content: "What to know before you start a GLP-1 program with Velacore", service facts only, then Start your visit.
- The QR code adds utm_source=crunch and utm_medium=gym_screen, so visits from the gym are counted apart from everything else.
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

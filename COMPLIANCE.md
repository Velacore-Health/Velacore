# Velacore Health — Website Compliance Notes

Record of the compliance decisions baked into the public site so they aren't accidentally undone.
**This is not legal advice.** Run a LegitScript pre-submission audit (e.g. White Label MD / Bloom
Consulting) and have a healthcare attorney review before submitting. Reference:
<https://www.legitscript.com/resources/>.

## Positioning model (the core rule)

Velacore is presented **only** as a **telehealth platform** that **coordinates access** to
**independent, licensed physicians** and **licensed compounding pharmacies**. Never write 503A: OpenLoop would not confirm it in writing and advised on Nov 30 2026 that LegitScript flags the claim. The Learn article on 503A and 503B stays as general education only. It is **not** a provider,
prescriber, medical practice, or "wellness/health coaching" company. **All prescribing decisions are
made solely by the independent physician.** All treatments are **prescription only** and this is
stated throughout ("Prescription required").

Coaching / "wellness coaching" language has been removed entirely and the site leans fully into
telehealth (online visit → independent physician review → licensed pharmacy fulfillment → refund if not
prescribed for a medical reason).

## Public treatments — the ONLY products named on the scannable site

Decided by Dourado on Nov 6 2026 for the OpenLoop platform. The public, LegitScript-scannable
site names **only these**:

| Treatment | Public descriptor (factual, no efficacy claims) | Price, month to month, OpenLoop's fixed price |
|-----------|--------------------------------------------------|--------------|
| Tirzepatide | Dual GIP / GLP-1 receptor agonist, injection | $249; 12-week $239 per 4 weeks |
| Semaglutide | GLP-1 receptor agonist, injection or oral form | Injection $209, 3-month plan $199 per 4 weeks; oral $259, 3-month plan $239 per 4 weeks, form to confirm with OpenLoop |
| Microdosing GLP-1 | Low-dose GLP-1 combined with vitamins or amino acids, oral or injection | $179; 12-week $169 per 4 weeks |
| NAD+ | NAD+ injectable, nasal or oral dropper | $229; 12-week $179 per 4 weeks |
| Glutathione | Glutathione, an antioxidant the body makes inside its own cells, a peptide of three amino acids, injection | $145; 12-week $129 per 4 weeks |
| Sermorelin | Growth hormone–releasing hormone analog, injection | $229; 12-week $179 per 4 weeks |

Nov 20 2026: every price above is charged every 4 weeks, 13 charges in a full year, per the partner's proposal, and the site says every 4 weeks, never a month.

Nov 20 2026: OpenLoop wrote that Agile prices are fixed and partners cannot change them. The prices above are the Nov 12 Agile proposal prices, with no first month price, on Dourado's OK. OpenLoop also confirmed in writing that Glutathione is an injection available in all 50 states. The paragraphs below are history.

Glutathione was off the site from Nov 6 to Nov 13 2026 because the Nov 2 Launchpad proposal left it
out. Dourado put it back Nov 13 2026 after the OpenLoop rep named it as an Agile program on the
Nov 12 call. That is verbal only: confirm form and price against the written Agile proposal, and
take it down again if the proposal leaves it out. Prices come from `docs/pricing-research.md` section 5
and are plans until the OpenLoop agreement is signed and the price ceiling is confirmed.

Nov 12 2026: the platform is OpenLoop Agile, not Launchpad. On Agile, OpenLoop sets the retail
price, so the prices in this table are placeholders until the updated Agile proposal arrives.
OpenLoop says its wider Agile catalog is LegitScript compliant; that is unconfirmed. The six in the
table are the only public list. Glutathione is the one exception to the written-confirmation gate:
Dourado decided it in chat on Nov 13 2026 on the strength of the Nov 12 call. Any further addition
needs Dourado's decision, OpenLoop's confirmation in writing, and vc-reviewer clearing it.

Nov 18 2026, Dourado's decision in chat: add a **sexual health** category to the public site. The
Nov 2 OpenLoop proposal lists it, sexual health vials and troches at $99 to $156 per pack and a
daily tadalafil 28 pack at $112, eligibility 21 and over. Only items OpenLoop names in writing may be
named on the site, with OpenLoop's forms and prices; nothing is built until the exact product list is
in hand, and vc-reviewer clears every page. Before launch, confirm the category is in the signed
Agile order and check LegitScript and the Meta and Google ad rules for it. The same day Dourado added **women's HRT** on the same terms:
the proposal lists female HRT, estradiol or non-hormonal, $79 a month billed $237 per 12 weeks, with
HRT labs paid by the patient. Other catalog categories he raised
the same day are not decided and stay off the site, unnamed here, until OpenLoop confirms them in
writing and Dourado decides.

Nov 25 2026, Dourado's decision in chat, from OpenLoop's Service Agreement draft, which lists each
form and price in writing: add **B12 MIC injection**, **L-carnitine and Lipo-C injections**, and **hair
loss programs for men and for women**. B12 MIC, L-carnitine and Lipo-C are $145 every 4 weeks, 12-week
plan $129 per 4 weeks, in the Vitality group; nothing on those pages may speak of fat, weight or
metabolism. Hair options run $65 to $120 every 4 weeks, with a $35 biotin supplement, in a new Hair
group; no page may promise regrowth or say a product treats, stops or reverses hair loss, and any
medication used off label must never read as FDA approved for hair. All four are built as hidden
drafts in tools/draft_programs.py and launch only after the agreement is signed, OpenLoop answers each
draft's open items in writing, and vc-reviewer passes the page. Dourado declined methylene blue the
same day. Later on Nov 25 vc-reviewer ruled that the name Lipo-C may not appear on any public surface, since it reads as fat loss: the page is L-Carnitine only, and Lipo-C returns only when OpenLoop gives its ingredients in writing and the attorney decides on the name. Every other item in the agreement stays unapproved and unnamed here.

Descriptors are deliberately **mechanistic/factual**, not benefit claims (e.g. "GLP-1 receptor
agonist," not "melts fat"). Keep it that way.

## Restricted products — NOT on any public / committed file

The remaining catalog items are **restricted** and must **not** appear on the public site, in meta,
in this repo, or in any file served without authentication. They are intentionally **not listed by
name anywhere in this repository.** They belong only in a gated member area (see below).

## How the member gate MUST work (important)

- **Server-side authentication only.** The restricted catalog must never be sent to an
  unauthenticated request. A client-side JavaScript "password" that hides a `<div>` does **not**
  work — the names sit in the page source and are fully scannable. Do not use that approach.
- **Gating is risk-reduction, not an exemption.** Per LegitScript, an applicant must disclose
  **every URL/domain it owns or controls, and all of them must meet the certification standards.**
  A login-gated area you own is still subject to review. Gating keeps restricted products off the
  public marketing surface; it does not make gated content rule-free.
- Recommended implementations: a real members platform with accounts (e.g. your white-label app),
  a host with authenticated routes, or a members area on your commerce/CMS platform — **not** a
  static page with a shared password.
- The public site currently links "Member login" to a placeholder (`#`). Point it at the
  authenticated portal when it exists.

## Deliberately NOT on the public site

- **No DEA numbers / confidential underwriting data.** The Payment Processing Guide is marked
  "Confidential · Not for redistribution"; DEA registrations are not public. Underwriting only.
- **No health / efficacy / outcome claims.** Treatment copy is factual and mechanistic.
- **No "wellness/health coaching"** anywhere (copy, meta description, meta keywords).
- **No medical-director claim.** Dr. Broussard is shown as an *independent* prescribing physician.
  The medical-director relationship still needs a signed agreement + attorney review.

## LegitScript website essentials reflected in the build

- "Prescription required" stated in the top bar, treatments, FAQ, form, disclaimer, and footer.
- Prescriber identity/credentials **disclosed before care** (provider section + pillar copy).
- Business model clearly disclosed (coordination platform; physician decides).
- Transparent pricing and a clear refund policy.
- States-served disclosure (placeholder line — replace with the confirmed list).

### Fees & refund policy — SUPERSEDED Nov 6, 2026

Everything from here to the "Still required before submission" heading describes the Asher
model and is kept for history only. Asher is canceled. The live terms are OpenLoop's: no
separate physician fee, cancel any time with 72 hours notice before the billing date, full refund if the clinician does not prescribe for a medical reason, otherwise no refund on cancellation, per OpenLoop's Subscription Services Cancellation and Refund Policy dated February 2026, named as the standard by Jordan Narlock in writing Dec 9 2026, replacing the Nov 24 2026 answers, OpenLoop is merchant
of record, intake is hosted by OpenLoop, JotForm is retired. See `docs/openloop-proposal-notes.md`.
Do not copy anything below onto the site.

### Fees & refund policy (Asher model, historical)

**What the customer pays:** the medication/program price **+ a one-time $20 physician fee** at
intake (collected on behalf of the independent medical group). **Shipping is included** — the
customer pays no separate shipping fee. (Velacore absorbs the remaining provider cost — $10 single /
$30 multi of the $30/$50 doctor cost — plus the flat $35 shipping.)

**Refunds:** if the independent physician does not approve the program (in full or in part), the
**program payment is refunded in full within 15 days**. The **$20 physician fee is non-refundable**.
**Medications are non-returnable and non-refundable once dispensed** (federal/state pharmacy law).

> ⚠️ Two things to reconcile so every surface matches: (1) the original launch brief said the
> physician fee *was* refunded — it is **not**; (2) the old live-site FAQ listed a $35/$50 review
> fee + separate $35 shipping — that's superseded by the **$20 fee + included shipping** model above.
> Make sure the **JotForm intake terms and the payment processor** state this same policy.

### Asher partner-support written reply (Oct 2026) — what it settles

- **CPOM is ON for our portal.** The patient pays the **$20 Provider Fee directly inside Asher's
  intake** (they add a payment method there). **Velacore must NOT also charge the $20 at its own
  checkout.** Invoice split to Velacore: single-vial $10 non-medical fee; multi-vial $30; shipping $35.
- **$20 Provider Fee is non-refundable even if Dr. B declines.** Medication is invoiced only after
  approval; a declined order creates no medication invoice. Matches our Refund Policy.
- **API V1** (backend only): medication catalog, intake/renewal questions, create/reuse patients,
  upload ID/signature/documents, create orders or drafts, create renewals, review/approve/cancel
  orders, list orders + status. **No** checkout/payment endpoints, **no** webhook registration, **no**
  intake-link delivery. Status = polling `GET /partner/orders/{id}`. Sandbox + rate limits TBD.
- **Hosted intake links** (portal-generated) are reusable across patients with medications
  preselected. No API to generate patient-specific links or prefill name/email.
- **PHI:** a direct-API order needs full PHI (demographics, address, height/weight/BMI, medical
  questionnaire, ID, signature/consent). Using the API means our backend handles PHI (backend calls
  only; keys never in browsers; no PHI in logs or URLs; minimize storage). Asher itself names the
  **hosted intake flow** as the option that minimizes PHI on our side. Decision: use hosted links.
- **LegitScript:** Asher gives no LegitScript guidance but will provide partnership confirmation
  letters/emails on request, and recommends **Bloom Consulting Agency** (used by many partners and by
  Asher itself). Partner call recording + summary live in Asher's Skool community.

## Still required before submission (from your brief — not code)

- [x] States served: **all 50 US states** — ✅ written AsherMed confirmation received (Paulina,
  Asher Health Partner Support email: "affiliated physicians are licensed to prescribe in all 50
  states… you can confidently disclose"). Save that email to the compliance file.
  **Re-confirmed in writing, Oct 2026** (Asher Partner Support reply to our follow-up ticket): "Asher
  supports all 50 U.S. states." They apologized for their website chat assistant wrongly saying AK,
  MS and NJ were excluded (Oct 14 chat). Keep a copy of this reply — the chat transcript itself
  contradicts the written confirmation.
- [x] Pharmacy license copy — received from AsherMed (attached to same email).
- [x] Partnership agreement — ✅ **fully executed.** Sign-Up Agreement signed by both parties
  (Trevor Briggs, Asher Med CEO + Bryan Dourado, CEO), dated **03-02-2026**, signature page 16 of
  18 (support@joinasher.com email, screenshot on file). Affiliate name on the contract reads
  "First Venture Group LLC dba VelaCore Health" (note: capital-C "VelaCore" — brand is styled
  "Velacore"; cosmetic only, does not affect validity — flag on the next document, do not re-execute).
- [~] **AsherMed BAA:** AsherMed states BAA provisions are **embedded in the main agreement**
  (support email). Legitimate under HIPAA IF the required 45 CFR 164.504(e) provisions are present.
  ⚠️ **Open item — Asher escalated to leadership** (email 07/23/2026): they will provide either the
  specific section references OR an updated copy of the agreement with the language spelled out.
  Waiting on their reply. On receipt, verify permitted uses, safeguards, breach notification, and
  return/destruction terms, then update SOP-01 §7/§8 wording (reference the agreement sections
  instead of a standalone BAA).
  ⚠️ **Oct 2026 — Asher's position has softened.** Their latest written reply says only: "The current
  documentation does not confirm whether a separate BAA/DPA is required. Legal/Compliance should
  review the existing agreements before implementation," and that they must "confirm the status of
  this request with the appropriate team." That is weaker than the earlier statement that the BAA
  language is embedded in the main agreement. Treat the BAA as UNRESOLVED. Ask again in writing for
  the section numbers (or a standalone BAA), and have the LegitScript consultant / a healthcare
  attorney review it. Not legal advice.
- [x] Pharmacy routing — ✅ written confirmation received: **White Label Pharmacy and PerfectRx are
  licensed to dispense and ship to all 50 states** (AsherMed support email). **Exclusivity also
  confirmed in writing** (email 07/23/2026): "Velacore orders are fulfilled exclusively through
  White Label Pharmacy and Perfect Rx." Save emails to the compliance file.
- [ ] Signed **Medical Director Agreement** + attorney review of provider language.
- [ ] Attorney review of the prepaid plan renewal wording added Nov 24 2026: the site says a prepaid plan renews unless changed or cancelled before the renewal date, but not what it renews into or at what price, because OpenLoop has not said. Auto-renewal rules usually expect both.
- [ ] 5 written SOPs; BAAs with every vendor touching patient data.
- [x] Legal pages drafted: `privacy.html`, `terms.html`, `telehealth-consent.html`, `refund-policy.html`, linked in the footer. **⚠️ Attorney review required before launch** — especially governing-law/venue/arbitration (Tennessee, confirmed by Dourado Nov 6 2026; no arbitration clause yet), HIPAA specifics, and auto-renewal terms. Confirm the JotForm terms and payment processor match these pages.
- [x] Intake wired to JotForm (form 261070496021449).
- [ ] Build the **server-authenticated** member area for restricted products.
- [ ] Confirm the JotForm intake terms + payment processor mirror the Refund Policy (fee non-refundable).
- [ ] Site fully public (no password) before the LegitScript scan of the public surface.

## Crunch campaign wording, Dourado's decisions Dec 8 2026

Decided by Dourado on Dec 8 2026, in chat, "Yes, change rules". These apply to the Crunch ads, the Crunch app listing and `public/crunch.html` only.

- Later again on Dec 8 2026, Dourado's decision: headlines and lead lines, on the ads, the Crunch page and the pricing page, say 3-month plan with no paid up front wording. The up-front amount, the 12 weeks and the renewal stay in the plan's own note on every card, plan row and Start page, where the patient chooses and pays, and in the app listing text. This replaces the sentence below that asks for it wherever the plan is sold.
- Later on Dec 8 2026 Dourado extended this to the whole site: the plan is named the 3-month plan everywhere, with 12 weeks stated in the plan's note, and it may carry a badge stating the saving from the plan data, not Best value, which vc-reviewer blocked Dec 8 2026 because longer plans cost less per 4 weeks; the plan's note on every card and plan row also says it renews unless cancelled. It was first written here as a Best value badge where the plan data shows a saving against month to month.
- The 12-week plan may be called the 3-month plan on the ads and the page. Wherever the plan is sold, the page and the app listing text state that the 3-month plan is 12 weeks, paid up front. Prices still read every 4 weeks, never per month.
- An ad headline may read "Crunch members save up to" the real 12-week saving, with no same-prices line on the ad itself. The Crunch page states that prices are the same for everyone.
- Up-front dollar amounts stay off the ads and are shown on the Crunch page and in the app listing text.
- Still never written anywhere: exclusive, member price, member discount, deal, special, or any crossed-out price. Those would need a Crunch-only price or code from OpenLoop in writing.

## Image slots to fill (search the HTML for `img-slot`)

Hero visual · provider headshot · five treatment photos. Each is a dashed placeholder you replace
with an `<img>`; suggested dimensions are noted in the placeholder and in nearby comments.

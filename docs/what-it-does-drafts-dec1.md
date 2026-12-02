# What it does in the body, drafts for the six newer program pages

Draft of Dec 1 2026, by vc-copy. Nothing here is published. Nothing in `tools/draft_programs.py`, `tools/build_programs.py`, `drafts/` or `public/` was changed. Every block needs vc-reviewer and then Dourado's word before Vale builds it.

Dourado's request, Dec 1 2026: every program page must say, in plain words, what each compound, vitamin or medication does in the body. The first six pages have it. These are the other six: Sexual Health, Women's HRT, B12 MIC, L-Carnitine, Men's Hair Loss, Women's Hair Loss.

The model is `docs/what-it-does-drafts-nov30.md`: the plain word versions vc-reviewer passed, its rulings, and the two source checks.

## How to read this file

Each program has four parts:

1. The proposed "does" text. Element: one `p` under the `h2` "What it does in the body", followed by the shared closing line.
2. The proposed fact line. Element: a new first `li` in the facts list.
3. A table: each statement, the source that carries it, and what the source says.
4. Flags: rule conflicts, unsourced statements, and what the data did not let me write.

## How the sources were read, and the limit of that

Every source in this file was opened this session, Dec 1 2026. None is quoted from memory or from a search summary.

The limit: I read each one through the fetch tool, which hands the page to a reader and returns short word-for-word quotes, each under about 120 characters, plus a summary. I did not see the full page text myself. In the tables, words inside quotation marks are quotes the tool returned as exact. Words marked "summary" came from the tool's summary of the page and are weaker. vc-reviewer should check each quote by eye against the page before anything is built, the same step it took on Nov 30.

The routes that worked:

- FDA label text through the openFDA label service at api.fda.gov. It serves the same label text that DailyMed shows. Long labels come back in parts, and I read the part that holds section 12.1.
- StatPearls through Europe PMC, the route the Nov 30 notes describe: `https://www.ebi.ac.uk/europepmc/webservices/rest/NBK482378/bookXML`.
- Review articles through Europe PMC full text.

What would not open, so nothing rests on it:

- The NIH Office of Dietary Supplements fact sheets for vitamin B12, carnitine, choline and biotin. All four returned an access error.
- The DailyMed search page. It returned no results.
- A carnitine review, PMC4967041. Server error.

## The sources, numbered

| No. | Source | URL opened |
|---|---|---|
| S1 | FDA label, Cialis, tadalafil tablets, section 12.1 | https://api.fda.gov/drug/label.json?search=openfda.brand_name:%22cialis%22&limit=1 |
| S2 | FDA label, Viagra, sildenafil tablets, section 12.1 | https://api.fda.gov/drug/label.json?search=openfda.brand_name:%22viagra%22&limit=1 |
| S3 | FDA label, silodosin capsules, Lupin, set id 2300db48-477f-4357-8de9-f723737071b4 | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22silodosin%22&limit=1 |
| S4 | FDA label, apomorphine hydrochloride injection, distributed by TruPharma | https://api.fda.gov/drug/label.json?search=openfda.substance_name:%22APOMORPHINE+HYDROCHLORIDE%22+AND+openfda.route:%22SUBCUTANEOUS%22&limit=1 |
| S5 | Chen, L-citrulline as a nitric oxide modulating therapeutic adjunct to exercise, Amino Acids 2026, PMC13638848. First half of the text only. | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13638848/fullTextXML |
| S6 | FDA label, estradiol tablets, set id 01789bad-4be4-ae22-e063-6294a90af392 | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22estradiol%22+AND+openfda.route:%22ORAL%22&limit=1 |
| S7 | FDA label, progesterone capsules, Bionpharma | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22progesterone%22+AND+openfda.route:%22ORAL%22&limit=1 |
| S8 | FDA label, Brisdelle, paroxetine capsules, set id 502311b3-b617-4cbd-a3ab-a60f2c62880a | https://api.fda.gov/drug/label.json?search=openfda.brand_name:%22brisdelle%22&limit=1 |
| S9 | FDA label, paroxetine tablets, Solco, section 12.1 | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22paroxetine%22&limit=1 |
| S10 | FDA label, Pristiq, desvenlafaxine tablets, section 12.1 | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22desvenlafaxine%22&limit=1 |
| S11 | FDA label, cyanocobalamin injection, Meitheal, set id 064c6841-3ed2-417f-a77c-a730785b6036 | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22cyanocobalamin%22+AND+openfda.route:%22INTRAMUSCULAR%22&limit=1 |
| S12 | FDA label, levocarnitine oral solution, TruPharma, set id 05ab18c1-fb01-48fa-8f05-0200bb8a5edf | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22levocarnitine%22&limit=1 |
| S13 | Xiang and others, Comprehensive review of the expanding roles of the carnitine pool in metabolic physiology, Journal of Translational Medicine 2025, PMC11907856. First quarter of the text only. | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11907856/fullTextXML |
| S14 | FDA label, Propecia, finasteride tablets, set id 6f904709-65aa-44ce-b144-b4c8a0416e36 | https://api.fda.gov/drug/label.json?search=openfda.brand_name:%22propecia%22&limit=1 |
| S15 | FDA label, dutasteride capsules, set id 170f01fe-5048-413c-b4cd-8311e1a2728a | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22dutasteride%22&limit=1 |
| S16 | FDA label, minoxidil tablets, AvKARE, set id 02d7399f-94cc-f718-f214-587301edd138 | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22minoxidil%22+AND+openfda.route:%22ORAL%22&limit=1 |
| S17 | StatPearls, Minoxidil, NBK482378 | https://www.ebi.ac.uk/europepmc/webservices/rest/NBK482378/bookXML |
| S18 | FDA label, Retin-A Micro, tretinoin gel, set id 08ab7e0c-1437-455f-815c-98904d96a289 | https://api.fda.gov/drug/label.json?search=openfda.brand_name:%22retin-a%22&limit=1 |
| S19 | FDA label, fluocinolone acetonide topical, set id 02352ed1-3568-441f-add8-45201351a11c | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22fluocinolone+acetonide%22+AND+openfda.route:%22TOPICAL%22&limit=1 |
| S20 | StatPearls, Biotin, NBK554493 | https://www.ebi.ac.uk/europepmc/webservices/rest/NBK554493/bookXML |
| S21 | FDA label, spironolactone tablets, set id 08738ad4-1607-4d55-af71-6790477353bd | https://api.fda.gov/drug/label.json?search=openfda.generic_name:%22spironolactone%22&limit=1 |

The brand names in this table are the titles of FDA documents, for the reviewer only. No brand name appears in any draft text, and none may go on a page.

## The shared closing line needs a second look

The line built on Nov 30, `DOES_NOTE`, says "It is not a promise of what a compounded medication will do for you." On four of these six pages some items may not be compounded at all: the open items for Sexual Health, Women's HRT and both hair pages all ask OpenLoop which items are compounded and which are FDA-approved products. Until that is answered, a version that fits every page is:

> This is how each medication works in the body. It is not a promise of what any medication on this page will do for you. Whether one is appropriate for you is the clinician's decision. Prescription required.

For B12 MIC and L-Carnitine, both compounded injections, the Nov 30 line fits as it is. This is a ruling for vc-reviewer, not a copy decision.

---

## 1. Sexual Health

### Proposed text

> When the body is sexually stimulated, nerves and blood vessel walls release nitric oxide. Nitric oxide raises the level of a messenger molecule, called cGMP, that relaxes smooth muscle and increases blood flow. An enzyme called PDE5 breaks that messenger down, and sildenafil and tadalafil block PDE5. Because sexual stimulation starts the nitric oxide release, blocking PDE5 has no effect without it. Some formulations add apomorphine, which switches on dopamine receptors, silodosin, which blocks alpha-1 receptors on smooth muscle, or L-citrulline, an amino acid the body turns into arginine and then uses to make nitric oxide.

### Proposed fact line

> Sildenafil and tadalafil block an enzyme called PDE5

### Statements and sources

| Statement | Source | What the source says |
|---|---|---|
| Sexual stimulation makes nerves and blood vessel walls release nitric oxide | S1 | "the release of nitric oxide (NO) from nerve terminals and endothelial cells". S2 says the same of "sexual stimulation". Endothelial cells are the lining of blood vessels; "blood vessel walls" is my plain wording. |
| Nitric oxide raises cGMP | S1, S2 | S1: "which stimulates the synthesis of cGMP in smooth muscle cells". S2: nitric oxide activates an enzyme, "which results in increased levels of cyclic guanosine monophosphate (cGMP)". |
| cGMP relaxes smooth muscle and increases blood flow | S1 | "Cyclic GMP causes smooth muscle relaxation and increased blood flow into the corpus cavernosum." The draft leaves out where. |
| PDE5 breaks cGMP down | S2 | "phosphodiesterase type 5 (PDE5), which is responsible for degradation of cGMP". |
| Sildenafil and tadalafil block PDE5 | S1, S2 | S1: "Tadalafil inhibits PDE5." S2: sildenafil acts by "inhibiting phosphodiesterase type 5". |
| No effect without sexual stimulation | S1, S2 | S1: "the inhibition of PDE5 by tadalafil has no effect in the absence of sexual stimulation." S2: "Sildenafil at recommended doses has no effect in the absence of sexual stimulation". |
| Apomorphine switches on dopamine receptors | S4 | "non-ergoline dopamine agonist with high in vitro binding affinity for the dopamine D 4 receptor". An agonist is a molecule that switches a receptor on, the same plain wording the Nov 30 texts use. |
| Silodosin blocks alpha-1 receptors on smooth muscle | S3 | "Silodosin is a selective antagonist of post-synaptic alpha-1 adrenoreceptors" and "Blockade of these alpha-1 adrenoreceptors can cause smooth muscle in these tissues to relax". The tissues the label means are the prostate and bladder, per the summary. |
| L-citrulline is an amino acid the body turns into arginine | S5 | "a non-essential amino acid and precursor to nitric oxide (NO)" and "efficiently converted to arginine in the kidneys". |
| The body uses that arginine to make nitric oxide | S5 | "enhanced substrate supply for endothelial nitric oxide synthase (eNOS)-mediated NO production". The reader noted the paper implies, and does not state in one sentence, that arginine is what the enzyme uses. Weak. |

### Flags

1. **What the data let me write.** The data names five ingredients: sildenafil, tadalafil, apomorphine, silodosin and L-citrulline. It does not say whether the single-dose vials are taken by mouth or by injection; that is an open item. The draft says nothing about form or how a dose is taken.
2. **Apomorphine and silodosin, needs a ruling.** The only sources I could read for these two are FDA labels for other uses: apomorphine for Parkinson's disease, silodosin for an enlarged prostate. No source I opened says what either does in a sexual health formulation. The draft states only the receptor each acts on. That is true of the molecule, but a reader may take it as the reason it is in the product, which I cannot source. The safer fallback is to end the section after the fourth sentence and drop the last one. vc-reviewer and OpenLoop's clinical team should rule.
3. **"Increases blood flow", needs a ruling.** It is the label's own mechanism wording with the body part removed. It is the closest this draft comes to an outcome. Fallback: "that relaxes smooth muscle in blood vessel walls" and stop.
4. **"No effect without sexual stimulation".** The sildenafil label says this "at recommended doses". The compounded combinations carry strengths that are not label doses. The sentence is written as a statement about the pathway, and rests mainly on the tadalafil label, which has no such qualifier.
5. **L-citrulline source is weak.** S5 is a single-author review about exercise in older women, read only in its first half. A neutral biochemistry source is wanted before this clause is built. If none is found, cut the clause to "L-citrulline, an amino acid".
6. **Compounded or approved.** Open item: which items are compounded and which are FDA-approved products, including tadalafil daily. See the note on the shared closing line above.
7. **Patients 75 and over** are eligible only for single-ingredient medication, which on this page means tadalafil daily. The section describes all five ingredients for every reader. Not a conflict, but the reviewer should know.
8. **Safety information is still a placeholder** on this page. A mechanism section that names nitric oxide and blood flow should not go live before OpenLoop's safety text does.

---

## 2. Women's HRT

### Proposed text

> Estradiol is the main form of estrogen at work inside human cells. In women who are still having cycles, the ovaries are the body's main source of estrogen. Estradiol works by attaching to estrogen receptors inside cells, and the mix of those receptors differs from tissue to tissue. Progesterone is another hormone the ovaries make. The two non-hormonal options act on chemical messengers in the brain instead: paroxetine slows how fast nerve cells take back serotonin, and desvenlafaxine does the same for serotonin and norepinephrine.

### Proposed fact line

> Estradiol, the main estrogen at work inside human cells

### Statements and sources

| Statement | Source | What the source says |
|---|---|---|
| Estradiol is the main estrogen inside human cells | S6 | "estradiol is the principal intracellular human estrogen and is substantially more potent than its metabolites". |
| In women still having cycles, the ovaries are the main source | S6 | "The primary source of estrogen in normally cycling adult women is the ovarian follicle,". |
| It works by attaching to estrogen receptors inside cells | S6 | "Estrogens act through binding to nuclear receptors in estrogen-responsive tissues." Nuclear receptors sit inside the cell; "inside cells" is my plain wording. |
| The mix of receptors differs from tissue to tissue | S6 | "To date, two estrogen receptors have been identified. These vary in proportion from tissue to tissue." |
| Progesterone is another hormone the ovaries make | S7 | The label calls its ingredient "chemically identical to progesterone of ovarian origin". |
| Paroxetine slows how fast nerve cells take back serotonin | S8, S9 | S8: "Nonclinical studies have shown that paroxetine is an SSRI; BRISDELLE is not an estrogen." and "paroxetine blocks the uptake of serotonin into human platelets". S9: "inhibition of neuronal reuptake of serotonin". |
| Desvenlafaxine does the same for serotonin and norepinephrine | S10 | "Non-clinical studies have shown that desvenlafaxine is a potent and selective SNRI." and "potentiation of serotonin and norepinephrine in the central nervous system". SNRI stands for serotonin and norepinephrine reuptake inhibitor. |
| They act in the brain | S9, S10 | Both labels place the action "in the central nervous system". |

### Flags

1. **Left out on purpose, needs a ruling: what happens to estrogen after menopause.** S6 says "After menopause, most endogenous estrogen is produced by conversion of androstenedione", meaning the ovaries are no longer the main source. It is sourced and it is what a reader most wants to know. I left it out because next to a price it implies the product puts something back, the same reason the Nov 30 ruling kept NAD+ and age off the page. If the reviewer allows it, it goes after the second sentence: "After menopause, most of the body's estrogen is made in other tissues instead."
2. **The two non-hormonal pills.** The open items already say the attorney and OpenLoop's clinical team must clear how paroxetine and desvenlafaxine are named in a menopause program. This draft adds a sentence about them, so it falls under the same hold. Both are antidepressant medications by class. The draft says what they act on and gives no use for them. One of the two has an FDA-approved low-dose product for a menopause symptom and the other does not; the draft says neither, and must not.
3. **How they act in menopause is not known.** S8 says "The mechanism of action of BRISDELLE for the treatment of moderate to severe VMS associated with menopause is unknown." The draft does not claim a mechanism for menopause. It states only the serotonin and norepinephrine action.
4. **Progesterone is thin.** The one sourced sentence is that the ovaries make it. The label's reason for pairing it with estrogen is an outcome statement about the lining of the uterus, which I will not write. If the reviewer wants more, it needs a physiology source I did not open.
5. **No symptom, no result.** vc-reviewer cleared menopause in the page title on condition the page never names a symptom or a result. The draft names neither.
6. **Compounded or approved.** Open item for every estradiol form. See the note on the shared closing line.
7. **Estradiol vaginal cream** acts locally. The draft describes estradiol as a molecule and does not distinguish the forms.

---

## 3. B12 MIC

### Proposed text

> Vitamin B12 is a vitamin your body gets from food. The body uses it for growth, for cells to reproduce and for making blood cells. The liver is the main place the body stores it. Given as an injection, B12 is absorbed quickly from the injection site.

### Proposed fact line

> Vitamin B12, which the body uses to make new cells, including blood cells

### Statements and sources

| Statement | Source | What the source says |
|---|---|---|
| The body gets B12 from food | S11 | "The average diet supplies about 5 to 15 mcg/day of vitamin B 12 in a protein-bound form". |
| Used for growth, cell reproduction and making blood cells | S11 | "Vitamin B 12 is essential to growth, cell reproduction, hematopoiesis, and nucleoprotein and myelin synthesis." Hematopoiesis is the making of blood cells. |
| The liver is the main store | S11 | "The liver is the main organ for vitamin B 12 storage." |
| Absorbed quickly from an injection | S11 | "Cyanocobalamin is quantitatively and rapidly absorbed from intramuscular and subcutaneous sites of injection". |

### Flags

1. **The MIC part is not written.** The open items say the ingredient list is not confirmed in writing by OpenLoop and the page cannot launch without it. So the draft covers vitamin B12 only. Nothing is said about methionine, inositol or choline.
2. **Rule conflict waiting behind that.** When OpenLoop confirms the three ingredients, their best known roles in the body sit squarely inside the words COMPLIANCE.md bars on this page. A true mechanism line for them may not be writable inside the rule at all. I opened no source for them, because the choline fact sheet would not load and the ingredients are unconfirmed. Flagged now so it is not a surprise later.
3. **Which form of B12.** S11 is the label for cyanocobalamin, one form of B12. The data does not say which form is in this product. The first three sentences are about the vitamin. The fourth, on absorption, is about cyanocobalamin injection and should be cut if the product uses a different form.
4. **Left out: nerves.** The label also says B12 is essential to "myelin synthesis". Myelin needs a plain gloss, and the gloss would be mine with no source read for it, so it is out.
5. **Left out: "your body cannot make it".** Likely true, but no source I opened says it. The draft says only that it comes from food.
6. **A section that explains one of four ingredients** may read as incomplete. The builder could hold this page's section until the ingredient list arrives.

---

## 4. L-Carnitine

### Proposed text

> L-carnitine is a substance your body makes on its own, mainly in the liver and kidneys, from two amino acids. Inside cells it works as a carrier. It picks up certain molecules and moves them into the mitochondria, parts of the cell that make usable energy, and it carries others back out. The kidneys take carnitine back from the urine, which limits how much the body loses.

### Proposed fact line

> A carrier molecule your body makes in the liver and kidneys

### Statements and sources

| Statement | Source | What the source says |
|---|---|---|
| The body makes it, from two amino acids | S13, S12 | S13: "lysine provides the carbon backbone and nitrogen atom of carnitine, whereas methionine provides the methyl group." S12: "Levocarnitine is a naturally occurring substance". The two amino acids are not named in the draft, since neither name is in this program's data. |
| Mainly in the liver and kidneys | S13 | "The liver and kidney are considered the primary organs involved in carnitine synthesis". |
| It works as a carrier inside cells | S12 | "Levocarnitine is a carrier molecule". |
| It moves certain molecules into the mitochondria, where energy is made | S12 | "It has been shown to facilitate long-chain fatty acid entry into cellular mitochondria". Summary: there they are used for energy production. |
| It carries others back out | S13, S12 | S13: "These acylcarnitines are then transported out of the mitochondria and released outside the cell". S12: "Levocarnitine clears the acyl-CoA compound by formation of acylcarnitine, which is quickly excreted." |
| The kidneys take it back from the urine | S13 | A transporter "is responsible for the renal reabsorption of carnitine, reducing its loss in urine". |

### Flags

1. **RULE CONFLICT, the main one in this file.** L-carnitine's best known job, and the one every source leads with, is carrying long-chain fatty acids into the mitochondria. COMPLIANCE.md says nothing on this page may speak of fat, weight or metabolism. I did not bend the rule. The draft says "certain molecules" where the sources say fatty acids. That is true but vague, and a careful reader will notice the vagueness. The true sentence, for the ruling only and not for the page, would be: "It picks up long-chain fatty acids and moves them into the mitochondria." vc-reviewer, the attorney and Dourado must rule: keep the vague wording, allow the molecule's name as mechanism, or run the page without this section.
2. **The same conflict in the source wording.** S12 calls it "required in mammalian energy metabolism". The draft uses "usable energy", the phrase passed for NAD+ on Nov 30, and avoids the barred word.
3. **"Usable energy" on this page.** The word energy is not barred, but on a Vitality page next to a price the reviewer may read it as a benefit. Fallback: end the third sentence at "into the mitochondria, and it carries others back out."
4. **S12 is the oral solution label**, not an injection label. The mechanism text is about the molecule. The reviewer may want the injection label read as well.
5. **S13 was read only in its first quarter.** The quotes used come from that part.
6. **Not written: where carnitine is stored.** Commonly said to be muscle; no source I opened says it, so it is out.
7. **Not written: anything about Lipo-C.** Held off the page by the Nov 25 ruling.

---

## 5. Men's Hair Loss

### Proposed text

> Finasteride and dutasteride block an enzyme that turns testosterone into another hormone, called DHT. One form of that enzyme is found in hair follicles. Minoxidil widens small blood vessels by opening potassium channels, and an enzyme in the scalp changes it into its active form; how it acts on hair follicles is not fully understood. Tretinoin is a retinoid, a compound related to vitamin A, that increases the turnover of the cells lining hair follicles, and fluocinolone is a corticosteroid, a class of medication with anti-inflammatory action on the skin. Biotin is a B vitamin that works as a helper for several of the body's enzymes.

### Proposed fact line

> Finasteride and dutasteride block the enzyme that turns testosterone into DHT

### Statements and sources

| Statement | Source | What the source says |
|---|---|---|
| Finasteride blocks an enzyme that turns testosterone into DHT | S14 | "Finasteride is a competitive and specific inhibitor of Type II 5α-reductase", "an intracellular enzyme that converts the androgen testosterone into DHT." |
| Dutasteride does too | S15 | "Dutasteride inhibits the conversion of testosterone to DHT." and "a competitive and specific inhibitor of both type 1 and type 2 5 alpha-reductase isoenzymes". |
| One form of the enzyme is found in hair follicles | S14 | Type II is "primarily found in prostate, seminal vesicles, epididymides, and hair follicles". |
| Minoxidil widens small blood vessels | S16, S17 | S16: "Minoxidil is an orally effective direct acting peripheral vasodilator". S17: "induces arteriolar vasodilation". |
| By opening potassium channels | S17 | "Minoxidil exerts its antihypertensive effect by opening adenosine triphosphate (ATP)-sensitive potassium channels." |
| An enzyme in the scalp changes it into its active form | S17 | "The sulfotransferase enzyme in the human scalp converts minoxidil into minoxidil sulfate", "which is the active form of the molecule". |
| How it acts on hair follicles is not fully understood | S17 | "The precise mechanism of action for the drug remains inadequately understood." |
| Tretinoin is a retinoid related to vitamin A | S18 | "Chemically, tretinoin is all-trans-retinoic acid". Summary: a retinoid and a metabolite of vitamin A. |
| It increases the turnover of cells lining hair follicles | S18 | "tretinoin stimulates mitotic activity and increased turnover of follicular epithelial cells". The label says this of skin follicles in acne, and that the exact mechanism is unknown. |
| Fluocinolone is a corticosteroid with anti-inflammatory action on skin | S19 | "The active component is the corticosteroid fluocinolone acetonide" and "Topical corticosteroids share anti-inflammatory, anti-pruritic and vasoconstrictive actions." |
| Biotin is a B vitamin that works as a helper for enzymes | S20 | "Biotin (B7 or vitamin H) is a water-soluble vitamin" and "Biotin also acts as a coenzyme for multiple carboxylases in humans". |

### Flags

1. **Left out on purpose, needs a ruling: DHT and the scalp.** S14 says "the balding scalp contains miniaturized hair follicles and increased amounts of DHT compared with hairy scalp." It is the link a reader wants. Placed after "blocks the enzyme that makes DHT" it tells the reader the medication acts on the cause, which is one step from saying it treats hair loss. COMPLIANCE.md bars that. It stays out unless the reviewer and the attorney allow it.
2. **Off label.** Of the sources read, only the finasteride label carries a hair indication, and only for men; S17 says a topical minoxidil use is FDA approved and that "the FDA does not approve the oral formulation of minoxidil for treating hair loss". The labels read for dutasteride, oral minoxidil, tretinoin and fluocinolone are for other conditions: prostate, blood pressure, acne and skin inflammation. The draft makes no approval statement for any of them and does not say what any is approved for. It must stay that way. Strengths on this page also differ from label strengths.
3. **Tretinoin wording, needs a ruling.** "Increases the turnover of the cells lining hair follicles" is the label's wording about skin follicles in acne. On a hair page a reader may take it as a hair statement. Why tretinoin is in a hair formula is not in any source I opened. Fallback: "Tretinoin is a retinoid, a compound related to vitamin A" and stop.
4. **Fluocinolone wording.** "Anti-inflammatory action" is the label's class description, and the label adds that "The mechanism of anti-inflammatory activity of the topical corticosteroids is unclear." The reviewer may see it as an effect claim. Fallback: "fluocinolone is a corticosteroid" and stop.
5. **Biotin, an honest note for Dourado.** The one source I could open on biotin, S20, says there is little evidence for biotin in hair or nail growth and that no trials show it improves hair in healthy people. The draft says only what the vitamin does in the body. Nothing on the page should suggest more. S20 also says "Biotin can interfere with some hormone assays", which the open items already assign to the safety text.
6. **"Blood vessels in their walls".** An earlier wording placed the potassium channels in blood vessel walls. That detail came from the tool's summary of S17, not a quote, so the draft says only "by opening potassium channels".
7. **Minoxidil by mouth.** The scalp enzyme sentence comes from a passage about minoxidil on the scalp. Whether it holds the same way for the oral form was not checked.
8. **Not written.** "Nutrients 100 mg": the data does not say what it contains. The liposomal formulas: no source read, and what sets them apart is an open item. The foam spray: whether it is a prescription item is an open item.
9. **Length.** Five sentences, but long ones, to cover six ingredients in one section as asked.
10. **Safety.** The pregnancy warnings for finasteride and dutasteride are an open item for OpenLoop's safety text. A section naming testosterone and DHT should not go live before that text does.

---

## 6. Women's Hair Loss

### Proposed text

> Minoxidil widens small blood vessels by opening potassium channels, and an enzyme in the scalp changes it into its active form; how it acts on hair follicles is not fully understood. Spironolactone blocks the receptors for aldosterone, a hormone that acts on the kidneys, and it also has anti-androgen activity, meaning it works against hormones such as testosterone. Dutasteride blocks the enzymes that turn testosterone into another hormone, called DHT. Tretinoin is a retinoid, a compound related to vitamin A, that increases the turnover of the cells lining hair follicles, and fluocinolone is a corticosteroid, a class of medication with anti-inflammatory action on the skin. Biotin is a B vitamin that works as a helper for several of the body's enzymes.

### Proposed fact line

> Minoxidil widens small blood vessels by opening potassium channels

### Statements and sources

| Statement | Source | What the source says |
|---|---|---|
| The minoxidil, tretinoin, fluocinolone and biotin statements | S16 to S20 | The same rows as in the men's table above. |
| Spironolactone blocks the receptors for aldosterone | S21 | "Spironolactone and its active metabolites are specific pharmacologic antagonists of aldosterone" through "competitive binding of receptors at the aldosterone-dependent sodium-potassium exchange site". |
| Aldosterone acts on the kidneys | S21 | Summary: the site is in the distal tubule of the kidney. Quote: "Spironolactone causes increased amounts of sodium and water to be excreted, while potassium is retained." |
| It also has anti-androgen activity | S21 | "Because of its antiandrogenic activity and the requirement of testosterone for male morphogenesis". This sits in the pregnancy section of the label, not the mechanism section. |
| Meaning it works against hormones such as testosterone | S21 | My plain gloss of the word antiandrogenic. The label pairs the word with testosterone in the quote above but does not define it. Treat the gloss as UNSOURCED until a reference defines the term. |
| Dutasteride blocks the enzymes that turn testosterone into DHT | S15 | "Dutasteride inhibits the conversion of testosterone to DHT." and "both type 1 and type 2 5 alpha-reductase isoenzymes". |

### Flags

1. **Off label, and stronger here than on the men's page.** The labels read for spironolactone and dutasteride are for blood pressure, fluid and prostate conditions. The finasteride label, the same drug class as dutasteride, says it "is not indicated for use in women." Nothing in the draft says or implies approval for hair in women. OpenLoop's clinical team should confirm in writing that each option is offered to women as listed.
2. **Spironolactone's anti-androgen sentence, needs a ruling.** It is the mechanism most relevant to this page, and it is sourced only from the pregnancy section of the label, where it is given as the reason for a risk. Building it without the pregnancy warning beside it would be using a warning as a selling point. It should go live only together with OpenLoop's safety text, which the open items already require for spironolactone and dutasteride.
3. **One gloss is UNSOURCED**, as marked in the table: "meaning it works against hormones such as testosterone".
4. **Tretinoin, fluocinolone and biotin:** the same flags as on the men's page, numbers 3, 4 and 5.
5. **DHT and the scalp:** left out, same reason as on the men's page. The sentence in S14 is about men.
6. **Biotin 25 mg.** The data notes this strength still has to be checked against the agreement. Not a mechanism matter, noted so it is not lost.
7. **Not written.** "Nutrients 100 mg", the liposomal formulas and the foam spray's status, as on the men's page.

---

## Phrasings rejected as claims, all six

- Any sentence on what a patient will notice, feel or get.
- "Improves blood flow", "stronger", "longer lasting" or any performance word on the sexual health page.
- "Replaces the estrogen your body no longer makes" or any symptom word on the HRT page.
- "Energy" as a feeling on the B12 and L-carnitine pages.
- "Regrowth", "thicker", "fuller", or that any option "treats", "stops" or "reverses" hair loss.
- "Lowers DHT, the hormone behind hair loss."
- "Clinically proven" or "FDA approved" for anything.
- A comparison with any brand-name product.

## Summary: what is ready for vc-reviewer and what is not

Ready for vc-reviewer to rule on, with every statement tied to a source opened today:

- **B12 MIC**, the B12 part only. Cleanest of the six. Four sentences, one FDA label.
- **Women's HRT.** Fully sourced from FDA labels. Held by the standing open item on naming the two non-hormonal pills.
- **Men's Hair Loss.** Fully sourced. Two fallback wordings offered, for tretinoin and fluocinolone.

Ready to review but carrying a question only a ruling can settle:

- **L-Carnitine.** Sourced, but written around the rule on fat, weight and metabolism. The reviewer, the attorney and Dourado must choose between the vague wording, the true wording, or no section.
- **Sexual Health.** The sildenafil and tadalafil sentences are well sourced. The last sentence, on apomorphine, silodosin and L-citrulline, rests on labels for other uses and one weak review. It may need to be cut.
- **Women's Hair Loss.** Sourced except for one marked gloss. The spironolactone sentence should not go live without the safety text.

Not ready, and not fixable by copy:

- The methionine, inositol and choline part of B12 MIC. Waiting on OpenLoop's written ingredient list, then on a ruling, since their known roles collide with the same rule as L-carnitine.
- The shared closing line for the four pages where not every item is compounded.
- Everything here depends on the same gates as the pages themselves: OpenLoop's written answers to each open item, its safety text, its approval of patient-facing wording, and the attorney.

What changed: one new file, this one. No page, no data file and no build was touched.

What was verified and how: 21 sources opened today through the fetch tool, with short exact quotes returned for each statement. Draft texts checked by eye for em dashes, parentheses, brand names, outcome words, the number 503 and names outside each program's data.

What is untested: I did not see any source's full text with my own eyes, only the quotes and summaries the tool returned, so every quote needs the reviewer's check. Three sources were read in part only: S5, S13 and the long labels. I had no way to run the compliance scan from this session; vc-reviewer should run it.

The one next step: vc-reviewer checks the quotes, runs the scan and rules on the flags, starting with the L-carnitine conflict.

vc-copy

FOR DOURADO, Velacore Health

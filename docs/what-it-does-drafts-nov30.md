# What it does in the body, drafts for the six live program pages

Draft of Nov 30 2026, by vc-copy. Nothing here is published. Nothing in `tools/build_programs.py` or `public/` was changed. Every block needs vc-reviewer and then Dourado's word before Vale builds it.

Dourado's request, Nov 30 2026: "When we talk about glutathione and each compound, when we go into each one, can we talk about exactly what it is supposed to do for the person?"

## How to read this file

Each program has four parts:

1. The new section, ready to paste. Element: one `h2` reading "What it does in the body", then one `p` with the draft text, then the shared closing line as a second, smaller `p`.
2. The new fact line. Element: the first `li` in the facts list, replacing the line named.
3. Phrasings I considered and rejected as claims.
4. Sources, for the reviewer only. They do not go on the page.

Where it sits: straight after the existing "What it is" section. The existing "what" paragraphs stay as they are, and the FDA compounded-medication sentence is untouched on every page.

## Shared closing line, the same on all six pages

Element: a second `p` under the draft text.

> This is how the molecule works in the body. It is not a promise of what a compounded medication will do for you. Whether it is appropriate for you is the clinician's decision. Prescription required.

Why it is there: the section describes physiology, and this line stops a reader, or a LegitScript reviewer, from reading the physiology as a promise.

## How well the sources were checked

I found each source by search on Nov 30 2026 and read the search summary of it. I did not open and read the full text of any of them. Before this goes on the site, vc-reviewer should open each link and confirm each sentence against it. Two details I wrote from general pharmacology knowledge and did not see in a summary are marked "confirm" in the source notes.

---

## 1. Tirzepatide

### Section text

> After you eat, your gut releases two hormones, GIP and GLP-1. Both tell the pancreas to release insulin when blood sugar is up. GLP-1 also slows how fast the stomach empties and acts on the parts of the brain that register hunger and fullness. Tirzepatide is a single molecule, a chain of 39 amino acids, built to switch on the receptors for both hormones. That is what dual receptor agonist means.

### Fact line

Replaces "Dual GIP and GLP-1 receptor agonist".

> Switches on two gut hormone receptors, GIP and GLP-1

### Rejected as claims

- "Helps you feel full sooner and eat less." An outcome for the patient.
- "Reduces appetite." The source says it, but as a sentence about the product it is an effect claim. The draft says where the hormone acts and stops there.
- "Two pathways instead of one, for stronger effect." A comparison and an efficacy claim.
- "Lowers blood sugar." A treatment outcome, and it borrows a diabetes use.
- "Supports weight loss" or any sentence with the word weight in it.
- "Works with your body's natural hormones." Sounds soft, but it is a benefit line with no fact in it.

### Sources

- StatPearls, Tirzepatide, NCBI Bookshelf: https://www.ncbi.nlm.nih.gov/sites/books/NBK585056/ The 39 amino acids, the two receptors, insulin release from the pancreas.
- The physiology of glucagon-like peptide 1, Physiological Reviews 2007: https://pubmed.ncbi.nlm.nih.gov/17928588/ GLP-1 release after meals, insulin release tied to blood sugar, stomach emptying, action in the brain.
- Confirm: that GIP is released by the gut after eating and prompts insulin release tied to blood sugar. This is standard incretin physiology; the reviewer should see it in the StatPearls text.

---

## 2. Semaglutide

### Section text

> GLP-1 is a hormone your gut releases after you eat. It tells the pancreas to release insulin when blood sugar is up, slows how fast the stomach empties, and acts on the parts of the brain that register hunger and fullness. The natural hormone is broken down within minutes. Semaglutide is built to attach to the same receptor and to last much longer in the body. That is what GLP-1 receptor agonist means: a molecule that switches on the GLP-1 receptor.

### Fact line

Replaces "GLP-1 receptor agonist".

> Switches on the GLP-1 receptor, a gut hormone pathway

### Rejected as claims

- "Quiets food noise." A patient outcome, and marketing slang.
- "Keeps you fuller for longer." An outcome.
- "Curbs cravings." An outcome.
- "Mimics a hormone to help control appetite and weight." The first half is fine, the second half is the claim.
- "The same active ingredient as" any brand product. A brand comparison, never allowed.
- "One dose lasts a week." A dosing statement the program data does not make, and the oral form is daily.

### Sources

- StatPearls, Glucagon-Like Peptide-1 Receptor Agonists, NCBI Bookshelf: https://www.ncbi.nlm.nih.gov/sites/books/NBK551568/ The drug class and how it acts.
- The physiology of glucagon-like peptide 1: https://pubmed.ncbi.nlm.nih.gov/17928588/ The natural hormone, its actions and its fast breakdown.
- GLP-1 receptor activated insulin secretion from pancreatic beta cells, mechanism and glucose dependence: https://pmc.ncbi.nlm.nih.gov/articles/PMC3556522/ Insulin release only when blood sugar is up.
- Confirm: "broken down within minutes" and "built to last much longer". Both are standard, the reviewer should see them in the Physiological Reviews paper and the StatPearls text.

---

## 3. Microdosing GLP-1

### Section text

> The GLP-1 medication in this program acts on the same receptor as GLP-1, a hormone your gut releases after you eat. That hormone tells the pancreas to release insulin when blood sugar is up, slows how fast the stomach empties, and acts on the parts of the brain that register hunger and fullness. The other ingredients, such as NAD+, B12 and amino acids, are substances the body already makes or takes in from food. In this program the GLP-1 dose is lower than in the standard programs, and your clinician chooses the formulation.

### Fact line

Replaces "Low-dose GLP-1 plus vitamins or amino acids".

> A low dose of a GLP-1 receptor agonist, with vitamins or amino acids

### Rejected as claims

- "A gentler way to start." An outcome and a comparison.
- "Fewer side effects at a lower dose." A safety claim we cannot source for a compounded product.
- "For energy, muscle, sleep." These are OpenLoop's own aims for the program. On our page they are outcome claims.
- "Supports metabolism." A benefit line, and metabolism is a word the Nov 25 ruling keeps off the related pages.
- "The benefits of a GLP-1 without the full dose." A promise.
- Any sentence on what each added ingredient does. With seven formulations, a role line for each ingredient reads as a list of promised benefits. The draft only says what kind of substances they are.

### A limit Dourado should know

I found no established body of research on what a GLP-1 does at these lower doses. The physiology above is true of the hormone and the receptor. It is not evidence about the low dose. That is why the draft says the dose is lower and says nothing about what a lower dose does.

### Sources

- The physiology of glucagon-like peptide 1: https://pubmed.ncbi.nlm.nih.gov/17928588/
- StatPearls, Glucagon-Like Peptide-1 Receptor Agonists: https://www.ncbi.nlm.nih.gov/sites/books/NBK551568/
- The ingredient list and the lower dose come from `docs/openloop-proposal-notes.md` and the current page.

---

## 4. NAD+

### Section text

> NAD+ is a helper molecule, called a coenzyme, found in every living cell. When cells break down food, NAD+ picks up electrons and carries them to the mitochondria, the part of the cell that makes its usable energy. It drops them off and goes back for more, so the same molecule is used again and again. Cells also use up NAD+ in other jobs, including the work of enzymes that repair DNA. The body makes its own NAD+ from vitamin B3 and from the amino acid tryptophan.

### Fact line

The NAD+ facts list has no line about the molecule today. Add this as a new first line, above "Injection, nasal spray or oral dropper".

> A coenzyme every cell uses to make energy from food

### Rejected as claims

- "More energy." The cell-level fact is true. The feeling is an outcome.
- "Restores the NAD+ you lose as you age." Two claims in one: that the patient is low, and that the product fixes it.
- "Supports healthy aging" or "longevity". Outcome claims, and the scan flags the aging wording.
- "Repairs your DNA." The enzymes that repair DNA use NAD+. The product repairing anything is a claim.
- "Mental clarity" or "focus". Outcomes.
- "Raises your NAD+ levels." Whether a dose from outside reaches the inside of cells is not settled science, so it is not ours to state.

### Sources

- NAD+ metabolism and its roles in cellular processes during ageing, Nature Reviews Molecular Cell Biology 2021: https://pmc.ncbi.nlm.nih.gov/articles/PMC7963035/ The coenzyme role, the enzymes that use it up, how the body makes it.
- NAD H and NADP H redox couples and cellular energy metabolism: https://pmc.ncbi.nlm.nih.gov/articles/PMC5737637/ Electron carrying and energy production.
- The taming of PARP1 and its impact on NAD+ metabolism: https://pmc.ncbi.nlm.nih.gov/articles/PMC7300387/ The DNA repair enzymes use NAD+ up, while electron carrying recycles it.
- Confirm: "from vitamin B3 and from the amino acid tryptophan". Standard biochemistry, the reviewer should see it in the first paper.

---

## 5. Glutathione

### Section text

> Glutathione is one of the main antioxidants inside your cells. Normal energy production throws off reactive molecules that can damage parts of a cell, and glutathione neutralizes them. The cell then recycles the used glutathione back to its working form. In the liver, where levels are highest, enzymes also attach glutathione to certain drugs and other compounds, which makes them easier to dissolve in water so the body can remove them. The body makes its own glutathione from the three amino acids named above.

### Fact line

Replaces "A peptide of three amino acids".

> An antioxidant your body makes inside its own cells

### Optional, the same idea in the opening line of the page

The lede and the search description also say "a peptide made of three amino acids" and nothing more. If Dourado wants the top of the page to say the role too, this lede keeps every other word as it is:

> Glutathione, an antioxidant the body makes inside its own cells, prepared as an injection by a licensed compounding pharmacy and prescribed only when a licensed clinician decides it is appropriate for you.

The descriptor in the `COMPLIANCE.md` table would need the same change, so the page and the rule file match. That edit is Vale's, after a ruling.

### Rejected as claims

- "Detox" or "detoxifies your body". The liver chemistry is real. Detox as a promise is one of the most flagged words in this market.
- "Brighter skin" or "skin lightening". An outcome, and the one regulators watch most for this product.
- "Supports your immune system." An outcome.
- "Fights free radicals to protect your cells." Reads as a protection promise about the product. The draft says what the body's own glutathione does.
- "The master antioxidant." A slogan, not a fact we can source in those words.
- "Replenishes your levels." Claims the patient is low and that the injection fixes it.
- "Recovery" or "hangover". Outcomes.

### Sources

- Glutathione: pharmacological aspects and implications for clinical use: https://pmc.ncbi.nlm.nih.gov/articles/PMC10075255/ The three amino acids, the antioxidant role, the liver.
- Glutathione-Related Enzymes and Proteins, a review: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9919958/ The recycling of used glutathione, and the liver enzymes that attach it to other compounds.
- Confirm: "where levels are highest" for the liver. The search summary says the liver has the highest activity of the attaching enzymes and exports glutathione; the reviewer should find the level statement in the first paper or I soften it to "in the liver, enzymes also attach".

---

## 6. Sermorelin

### Section text

> Your brain makes a hormone called growth hormone-releasing hormone, or GHRH. It travels a short distance to the pituitary gland, at the base of the brain, and tells it to release growth hormone. Sermorelin is a copy of the first 29 amino acids of GHRH, the part that attaches to the pituitary's receptor. It acts on that same receptor, so the growth hormone that follows is the body's own, released by the pituitary. Growth hormone in turn signals the liver to make a second hormone, IGF-1.

### Fact line

Replaces "Growth hormone-releasing hormone analog".

> A copy of the hormone that signals growth hormone release

### Rejected as claims

- "Raises your growth hormone levels." An effect claim about the product.
- "Builds lean muscle" or "burns fat". Outcomes, and the scan flags the second.
- "Deeper sleep" or "faster recovery". Outcomes.
- "A natural alternative to growth hormone." A comparison with another drug, and "natural" is a benefit word here.
- "Turns back the clock" or anything about aging. Outcome.
- "Safer than growth hormone because the body stays in control." A safety comparison.
- "Growth hormone maintains bone and muscle in adults." True of the hormone, but on this page it reads as what the patient will get. See the ruling list.

### Sources

- Sermorelin, a review of its use in the diagnosis and treatment of children with idiopathic growth hormone deficiency: https://pubmed.ncbi.nlm.nih.gov/18031173/ Acts on the pituitary to release growth hormone.
- Sermorelin: a better approach to management of adult-onset growth hormone insufficiency: https://pmc.ncbi.nlm.nih.gov/articles/PMC2699646/ The 29 amino acid fragment. This one is a commentary, so use it for the structure only.
- The Safety and Efficacy of Growth Hormone Secretagogues: https://pmc.ncbi.nlm.nih.gov/articles/PMC5632578/ Sermorelin as an agonist of the GHRH receptor.
- Confirm: that GHRH is made in the hypothalamus, and that growth hormone signals the liver to make IGF-1. Both are textbook endocrinology; the reviewer should see them in the third paper.

---

## Needs a ruling, not in the drafts

These are lines that might help a reader but that I will not write without a decision from vc-reviewer, the attorney or Dourado.

1. **Approved uses of the same active ingredient.** A line such as "the active ingredient is also in FDA-approved medicines for" a named condition would answer Dourado's question most directly for Tirzepatide and Semaglutide. My advice is no. `COMPLIANCE.md` bars efficacy claims and "FDA approved" near a compounded product, and borrowing an approved product's use for a compounded one is the exact thing the FDA has warned telehealth sellers about. It needs the attorney, not a copy decision.
2. **Sermorelin's history.** Sermorelin was once sold as an FDA-approved product and later withdrawn from sale. Stating that puts "FDA approved" next to a compounded product. Same advice: leave it out.
3. **The words hunger and fullness on the three weight pages.** The pages already say "appetite signaling". My drafts go one step further and say GLP-1 "acts on the parts of the brain that register hunger and fullness". It is physiology of the natural hormone, not a promise, but it is the closest any draft comes to an outcome. If the reviewer wants it tighter, the fallback is "acts on the parts of the brain involved in appetite", which matches what is live.
4. **What growth hormone does in adults.** A sentence that growth hormone and IGF-1 take part in maintaining bone and muscle is established physiology and is what a reader most wants to know. I left it out because next to a price it reads as the benefit. If the reviewer allows it, the last sentence becomes: "Growth hormone in turn signals the liver to make IGF-1, and both take part in growth in childhood and in maintaining bone and muscle in adults."
5. **NAD+ and age.** Research reports that NAD+ levels in some tissues fall with age. It is widely published, but on a sales page it implies the product puts the level back. I left it out and recommend it stays out.
6. **Roles of the microdosing ingredients.** A line each for B12, NAD+ and the amino acids is possible as physiology. Seven of them in a row would read as a benefits list, and the Nov 25 ruling already bars fat, weight and metabolism wording on the related draft pages. I recommend none.
7. **The shared closing line.** It is new patient-facing wording, and OpenLoop's agreement draft says patient-facing materials need its approval. It should go to OpenLoop with the rest.

## Note to Dourado

Dourado, you were right that the pages said what each compound is and stopped there. These drafts fix that as far as the rules allow.

Here is the line in plain words. We can say what the molecule does inside the body: where it acts, what that part of the body does, and what follows from that. That is textbook science and each sentence has a source. We cannot say what the medication will do for the person reading the page. So "glutathione is one of the main antioxidants inside your cells" is fine, and "glutathione detoxes your body" or "gives you brighter skin" is not.

There are two reasons. First, these are compounded medications. The FDA has not reviewed them, so we have no approved use to point to, and LegitScript reads any benefit sentence on a compounded product as a claim. Second, the clinician decides what is appropriate for each patient. A page that promises a result is making that decision for them.

One honest gap: on microdosing I could find no solid research on what the lower dose does, so the draft says the dose is lower and nothing more.

What changed: one new file with the six drafts, six fact lines, the rejected phrasings and seven items that need a ruling.
What was verified and how: each source was found by search today and matched to its sentences by the search summary. The drafts have no em dashes, no parentheses, no brand names and no drug names outside the approved list.
What is untested: I did not read any source in full, and I could not run the compliance scan from here. Nothing was built into a page.
The one next step: vc-reviewer opens each source, runs the scan and rules on the seven items. Then the drafts come to you for your word.

vc-copy

FOR DOURADO, Velacore Health

---

## Plain word versions, by Vale, Nov 30 2026

Dourado asked for each section in everyday words with as few scientific terms as possible. These take vc-copy's drafts above, apply vc-reviewer's five required changes, and simplify the wording. vc-reviewer has not seen these simplified versions yet. They still need its ruling, a full read of the sources, OpenLoop's approval and the attorney before any page changes.

vc-reviewer's five changes, all applied below: on the three weight pages say "involved in appetite", not hunger and fullness; NAD+ loses the DNA repair clause; Glutathione loses the liver sentence; Sermorelin ends at "acts on that same receptor"; the Sermorelin fact line says a copy of part of the hormone.

### Tirzepatide

> After you eat, your gut sends out two hormone signals, called GIP and GLP-1. Both tell your body to release insulin when your blood sugar goes up. GLP-1 also slows how fast your stomach empties and acts on the parts of the brain involved in appetite. Tirzepatide is one molecule built to switch on both signals.

### Semaglutide

> GLP-1 is a hormone signal your gut sends out after you eat. It tells your body to release insulin when your blood sugar goes up, slows how fast your stomach empties, and acts on the parts of the brain involved in appetite. Your body clears the natural signal within minutes. Semaglutide is built to switch on the same signal and to last much longer in the body.

### Microdosing GLP-1

> The GLP-1 medication in this program switches on the same signal as GLP-1, a hormone your gut sends out after you eat. That signal tells your body to release insulin when your blood sugar goes up, slows how fast your stomach empties, and acts on the parts of the brain involved in appetite. The other ingredients, such as NAD+, B12 and amino acids, are things your body already makes or gets from food. The GLP-1 dose here is lower than in the standard programs, and your clinician chooses the formulation.

### NAD+

> NAD+ is a helper molecule found in every cell of your body. When your cells break down food, NAD+ carries energy released from that food to the part of the cell that turns it into energy the cell can use. Then it goes back for more, so the same molecule is used again and again. Your body makes its own NAD+ from vitamin B3.

### Glutathione

> Glutathione is one of the main antioxidants inside your cells. When cells make energy, they also make unstable molecules as a by-product, and glutathione neutralizes them. The cell then recycles the used glutathione so it can work again. Your body makes its own glutathione from three amino acids.

### Sermorelin

> Your brain makes a hormone, called GHRH, whose job is to tell a small gland at the base of the brain to release growth hormone. Sermorelin is a copy of the working part of that hormone. It acts on the same receptor on that gland as the natural hormone.

### The short fact line for each page

Ruled by vc-reviewer on its second pass, Nov 30 2026.

- Tirzepatide: Switches on two gut hormone receptors, GIP and GLP-1
- Semaglutide: Switches on the GLP-1 receptor, a gut hormone pathway
- Microdosing GLP-1: A low dose of a GLP-1 receptor agonist, with vitamins or amino acids
- NAD+: A helper molecule found in every cell of your body
- Glutathione: An antioxidant your body makes inside its own cells. The descriptor in COMPLIANCE.md changes to match when this is built.
- Sermorelin: A copy of part of the hormone that signals growth hormone release

### Where this stands

vc-reviewer PASS on the wording of all six and the shared line, second pass, Nov 30 2026, with three small wording notes that are applied above. Not cleared to build. Still needed: each statement checked against a source read in full, OpenLoop's approval of the patient-facing wording, the attorney's review, and Dourado's word.

### The line under every one

> This is how the molecule works in the body. It is not a promise of what a compounded medication will do for you. Whether it is appropriate for you is the clinician's decision. Prescription required.

FOR DOURADO, Velacore Health

---

## Source check, Nov 30 2026, on Dourado's "Yes, check them"

Vale had three readers open the listed sources and mark each statement against what the pages say, not against general knowledge. Three of the pages would not load: PubMed 17928588 and 18031173 behind a cookie wall, PMC5632578 behind a browser check. Two long papers were read verbatim only for their first part. So this check is incomplete, and the result is: not cleared to build.

Confirmed by a source read:
- GLP-1 is released after eating; it prompts insulin only when blood sugar is raised; it slows stomach emptying; it acts on the hypothalamus; the natural hormone lasts 1.5 to 5 minutes.
- Tirzepatide is a 39 amino acid peptide that activates both the GIP and the GLP-1 receptor.
- Semaglutide targets the GLP-1 receptor and has a long half-life.
- NAD+ is a coenzyme that is constantly made, used and recycled in the cell.
- Glutathione is made of glutamate, cysteine and glycine, is made inside the cell, and oxidized glutathione can be recycled.
- Sermorelin is GHRH 1 to 29, an analog of GHRH, and binds receptors on the pituitary.

Not confirmed by the sources listed, each needs a better source or a wording change before it can go live:
1. Tirzepatide: that GIP is released after eating and that GIP's insulin effect depends on blood sugar. The sources read cover GLP-1 only.
2. Semaglutide: "lasts much longer than the natural hormone". The source compares it to short-acting drugs, not to the natural hormone. The two facts are each sourced separately, natural 1.5 to 5 minutes and semaglutide long, so the comparison is a fair inference, but no page states it.
3. Weight pages: the source says satiety through the hypothalamus. "Involved in appetite" is our word, not the page's.
4. NAD+: "found in every cell of your body". The source says critical for metabolic reactions of all living life forms.
5. NAD+: "carries energy released from that food". The reader judged this misleading. The sources say NAD+ accepts electrons and NADH passes them to the mitochondria, where ATP is made. It needs rewording around electrons, or a plain phrase the reviewer accepts.
6. NAD+: "from vitamin B3". The sources name niacin, nicotinamide and tryptophan as precursors; they support B3 forms as one route.
7. Glutathione: "one of the main antioxidants". The source says an essential antioxidant.
8. Glutathione: "when cells make energy, they also make unstable molecules as a by-product". The source says the mitochondrial electron transport chain is the main source of reactive oxygen species. The plain wording is a paraphrase and needs the reviewer's eye.
9. Sermorelin: that GHRH is made in the brain, in the hypothalamus. Not on any page that loaded.
10. Sermorelin: that the 29 amino acids are the working, receptor-binding part. Not on any page that loaded.
11. Sermorelin: that it acts on the same receptor as natural GHRH. The page says specific pituitary receptors.

None of the eleven was shown to be false. They are statements the listed sources do not carry. Next: find a source for each, textbook or review, read in full, or reword to what the sources say; then vc-reviewer again; then OpenLoop and the attorney.

FOR DOURADO, Velacore Health

---

## Source check, second round, Nov 30 2026, on Dourado's "Yes, start sources"

By Vale. This round works through the eleven open statements from the first check. After vc-reviewer's ruling the same evening, recorded at the end of this section: four keep their wording with a source the reviewer verified, and seven are reworded to say only what a verified source says.

### How the sources were read this time

The NCBI pages still block an automated reader, so Vale downloaded the full text of ten sources from Europe PMC, the European mirror of the same library, and searched each for the sentences that carry each statement: NBK546653, NBK603723, NBK551568, NBK279056, NBK535380, NBK459247, PMC4020673, PMC7050480, PMC7973386 and PMC12642005. An eleventh, NBK585056, downloaded and is not relied on in this round. Quotes from those are copied from the full text. Five sources were not downloaded and were read by a fetch agent only: PMC2821140, PMC10075255, PMC15198, PMC2699646 and the MeSH entry. vc-reviewer later downloaded PMC10075255 and PMC2699646 itself and verified their quotes; it could not verify the quotes from PMC2821140, PMC15198 or MeSH, so no wording below rests on those three. Limit: Vale searched the full texts by topic word and read the matching passages; Vale did not read every paper from first line to last. These would not download and are not relied on: PMC5737637, PMC5632578, PMC7963035, PMC6047018, PMC9209591, PubMed 17928588 and 18031173.

### The eleven, one by one

1. Tirzepatide, GIP is released after eating and its insulin effect depends on blood sugar. **Sourced, wording kept.** StatPearls, Physiology, Gastric Inhibitory Peptide, NBK546653: "Nutrient ingestion is the primary stimulus for GIP release." and "The principal action of GIP is on the endocrine pancreas, where it potentiates glucose-dependent insulin secretion." Also Seino and others, GIP and GLP-1, the two incretin hormones, J Diabetes Investig 2010, PMC4020673: "GIP secretion from K cells is enhanced in response to ingestion of meals or glucose."

2. Semaglutide, lasts much longer than the natural hormone. **Sourced, wording kept.** StatPearls, Semaglutide, NBK603723: "Both oral and subcutaneous semaglutide have an elimination half-life of approximately 1 week". Semaglutide from Bench to Bedside, PMC12642005: in a lab enzyme test, so lab support only, the changed molecule resisted breakdown for 24 hours "while native GLP-1 lost 50% activity within minutes"; the same paper gives a figure for semaglutide, "mean elimination half-life of approximately 160 h". For the natural hormone in the body, NBK546653 says GIP inactivation "occurs more slowly than with GLP-1, conferring a plasma half-life of 5 to 7 minutes", so natural GLP-1 lasts less than that. The 1.5 to 5 minute figure from the first check is in none of the downloaded files and is not relied on.

3. Weight pages, the parts of the brain involved in appetite. **Sourced, wording kept.** StatPearls, GLP-1 Receptor Agonists, NBK551568: "increased satiety through direct actions on the hypothalamus". PMC4020673: "GLP‐1R is expressed in the arcuate nucleus and other hypothalamic regions involved in regulation of food intake" and "In the brain, both GIP and GLP-1 are thought to be involved in memory formation as well as the control of appetite."

4. NAD+, found in every cell of your body. **Reworded.** The source says all living organisms, not every cell. PMC7050480, Interplay between compartmentalized NAD+ synthesis and consumption: "Nicotinamide adenine dinucleotide (NAD+) is found in all living organisms and is essential for life." New wording: found in all living things.

5. NAD+, carries energy released from that food. **Reworded around electrons,** as the first check asked. PMC7973386, Role of NAD+ in regulating cellular and metabolic signaling pathways: NAD+ and FAD "are responsible for accepting high-energy electrons and carrying them to the electron transport chain (ETC) to synthesize adenosine triphosphate (ATP)", and NAD+ "acts as a cofactor for enzymes involved in cellular energy metabolism and various metabolic pathways such as glycolysis, fatty acid oxidation, and the citric acid cycle". The same paper also speaks of "ATP generated via glycolytic reactions", so that part of the cell does not make all of the cell's usable energy, and the wording says a part. Used again and again: PMC7050480, "This reaction is catalytic and reversible (NADH is reoxidized to NAD+); therefore, NAD+ is not consumed by redox reactions in cells."

6. NAD+, from vitamin B3. **Reworded to name both routes.** PMC7050480: "In humans, the major source of NAD+ is from NA and NAM, collectively referred to as niacin (vitamin B3)." and "dietary tryptophan is also an important source of NAD+ in vivo."

7. Glutathione, one of the main antioxidants. **Reworded, the size word is dropped.** The fetch agent reported "a major antioxidant within the cells" from PMC2821140, but vc-reviewer could not verify that quote. PMC10075255, which the reviewer read, speaks of glutathione's "antioxidant function" and "antioxidant defense". New wording: an antioxidant inside your cells.

8. Glutathione, cells making energy also make unstable molecules as a by-product. **Reworded.** No source read uses the word by-product for these molecules. PMC10075255, verified by the reviewer: "the mitochondrial electron transport chain is the main cellular process of ROS generation in physiological circumstances", and glutathione "directly scavenges various oxidant molecules". The same paper says the first line of defense against the main reactive molecule is an enzyme, so glutathione is not the only one; the wording now says one of the molecules that neutralizes them, as the reviewer required.

9. Sermorelin, GHRH is made in the brain. **Sourced, wording kept.** Endotext, Normal Physiology of Growth Hormone in Normal Adults, NBK279056: "GHRH is a 44 amino-acid polypeptide produced in the arcuate nucleus of the hypothalamus." StatPearls, Physiology, Hypothalamus, NBK535380: "The hypothalamus is the region in the ventral brain which coordinates the endocrine system." The gland at the base of the brain: StatPearls, Physiology, Pituitary Gland, NBK459247: the pituitary "is attached to the base of the brain".

10. Sermorelin, the 29 amino acids are the working part. **Reworded to the count only.** The fetch agent reported quotes for working part from PMC15198 and the MeSH entry, but vc-reviewer could not verify either. Verified: PMC2699646 calls sermorelin "growth hormone releasing factor 1–29 NH2-acetate", and NBK279056 says GHRH is "a 44 amino-acid polypeptide". New wording: a copy of the first 29 of that hormone's 44 amino acids. Working part can return if someone confirms the PMC15198 passage by eye.

11. Sermorelin, acts on the same receptor as the natural hormone. **Reworded, the word same is dropped.** No source that would open says same receptor in so many words. PMC2699646: sermorelin works "by binding to specific receptors". NBK279056: "GHRH acts on the somatotrophs via a seven trans-membrane G protein-coupled stimulatory cell-surface receptor." New wording: it attaches to receptors on that gland.

### The three sections that change

Tirzepatide, Semaglutide and Microdosing GLP-1 stay exactly as in the plain word versions above.

NAD+

> NAD+ is a helper molecule found in all living things. As your cells break down sugars and fats, NAD+ picks up high-energy electrons and carries them to a part of the cell that makes usable energy. Then it goes back for more, so the same molecule is used again and again. Your body makes its own NAD+ from vitamin B3 and from tryptophan, an amino acid in food.

Glutathione

> Glutathione is an antioxidant inside your cells. When cells make energy, they also release reactive molecules, even under normal conditions, and glutathione is one of the molecules that neutralizes them. The cell then recycles the used glutathione so it can work again. Your body makes its own glutathione from three amino acids.

Sermorelin

> Your brain makes a hormone, called GHRH, whose job is to tell a gland at the base of the brain to release growth hormone. Sermorelin is a copy of the first 29 of that hormone's 44 amino acids. It attaches to receptors on that gland.

NAD+ fact line, changed to match: A helper molecule found in all living things. The other five fact lines stand.

### Where this stands

vc-reviewer BLOCKED the first version of this round on five items, Nov 30 2026: the method paragraph overstated what was downloaded; major rested on an unverified quote; neutralizes them read as if glutathione works alone; the part of the cell overstated; working part rested on unverified quotes. All five are fixed above with the reviewer's own suggested wording, and small is dropped from the gland. vc-reviewer then PASSED the fixed version on wording and sources, second pass the same evening: every new quote exact, nothing resting on the three unverified sources, compliance scan 0 fail. Its other notes: PMC2699646 is a commentary in a promotional voice, so a neutral source for the receptor sentence is wanted before the attorney sees it; tryptophan and vitamin B3 are new substance names, so run the scan on the built page; the word antioxidant stays an item for the attorney and LegitScript.

BUILT on Dourado's decision, Nov 30 2026. Offered an email to OpenLoop first, he answered "no jjust pput it on the site". The six sections, the shared line and the six fact lines are in tools/build_programs.py and on the six program pages, word for word as passed; vc-reviewer ship review PASS the same evening. OpenLoop's approval and the attorney's review were not obtained and stay open as risk, his call. The line below is the record of what the gates were before his decision.

Before his decision: not cleared to build. Needed, in order: OpenLoop's approval of the patient-facing wording, the attorney, Dourado's word.

FOR DOURADO, Velacore Health

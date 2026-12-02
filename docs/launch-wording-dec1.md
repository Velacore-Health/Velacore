# Launch-day wording for a twelve program site, drafts, Dec 1 2026

Dourado, this is the wording the site will use to describe itself on the day the six new programs launch. It is prepared only. No site file was edited for this. Nothing here goes on the site until the OpenLoop agreement is signed, vc-reviewer has cleared it, and you say yes.

How to read the counts:

- Every count includes spaces and punctuation.
- Counts were made by hand, one word at a time. Vale should confirm each with a quick length check before the build.
- Limits used: titles 60 or fewer, descriptions 155 or fewer.
- On the pages built from `tools/pages.py` the build adds " | Velacore Health" to the title, which is 18 characters. The home page title is typed whole.

## One thing to know first

The task said the six new programs are hidden. In the files on this machine they are not hidden. `tools/draft_programs.py` line 9 has all six in the `LIVE` list, and the pages in `public/` already carry them: the home page menu, the program cards, the pricing page and the gym page. The pricing page description already reads "Programs from $65 every 4 weeks". These are saved locally and marked do not push, so the real website is unchanged. But the next push would publish all six. I changed nothing. Vale should confirm this is on purpose before any push.

## How I handled goal words in a title

The question was whether a word such as weight or hair in a title reads as an outcome claim.

My call: a bare group word is a label, not a claim, when three things are true.

1. It is the plain noun the site already uses as a section name: Weight, Hair, Hormone. These are the same words as the menu.
2. No verb or result word sits beside it. Never weight loss, weight management, hair growth, regrowth, hormone balance, or anything that says what will happen to the patient. The Nov 18 ruling already bans weight loss and weight management in titles, and COMPLIANCE.md bans any promise about hair.
3. No drug name sits beside it. The Nov 18 worry was a title like a drug name plus a result. The home title names no drug at all.

Every option below keeps to those three. I also kept the word telehealth in the title so it says what Velacore is: a platform, not a clinic and not a seller. vc-reviewer should confirm this call, since the title is the most read line the site has and shows in search with no disclaimer beside it.

## Spot 1. Home page title

File and lines: `public/index.html` lines 14, 19 and 28. The same text goes in all three: title, og:title, twitter:title.

Text today, 46 characters:

    Velacore Health | GLP-1 and Peptide Telehealth

Your starting idea, 65 characters, which is 5 over the limit:

    Velacore Health | Online Telehealth for Weight, Hair and Hormones

The idea is sound. The only problems are length and one spare word. Telehealth already means online, so "Online" can go.

Recommended launch-day text, 58 characters:

    Velacore Health | Telehealth for Weight, Hair and Hormones

Reasoning: it is your line with one word removed, it fits, it names groups not drugs, and it makes no promise.

Alternative A, 53 characters:

    Velacore Health | Weight, Hair and Hormone Telehealth

Reasoning: same words in the shape of today's title, with no "for". Pick this if vc-reviewer feels "Telehealth for Weight" leans toward saying the service is a treatment.

Alternative B, 52 characters:

    Velacore Health | GLP-1, Hair and Hormone Telehealth

Reasoning: keeps GLP-1, the term people search for, and avoids the word weight entirely. It mixes a drug class with two goals, so it reads less evenly.

What the title leaves out, on purpose: sexual health and vitality. Five groups do not fit in 60 characters. Both are named in the description below. I have no search volume data, so the choice of which three groups lead is a judgment, not a measurement.

## Spot 2. Home page description

File and lines: `public/index.html` lines 15, 20 and 29. The same text goes in all three: description, og:description, twitter:description.

Text today, 149 characters:

    Online visits for Tirzepatide, Semaglutide, Microdosing GLP-1, NAD+, Glutathione and Sermorelin. A licensed clinician decides. Prescription required.

Recommended launch-day text, 144 characters:

    Online visits for GLP-1 weight, sexual health, hair, hormone support and vitality programs. A licensed clinician decides. Prescription required.

Reasoning: all five groups in the site's own order, no drug names, and "GLP-1 weight programs" is wording vc-reviewer already cleared, which keeps the search term the title gives up.

Alternative, 151 characters:

    Online visits for weight, sexual health, hair, hormone support and vitality programs. An independent licensed clinician decides. Prescription required.

Reasoning: drops GLP-1 and spends the room on the word independent, which matches the top bar. Pick this if you want no drug class in the description at all.

Both keep the clinician sentence and "Prescription required."

## Spot 3. Home page main heading

File and line: `public/index.html` line 88. The second half sits in a span and the span must stay.

Text today:

    <h1 id="hubTitle">GLP-1 and peptide <span>programs online</span></h1>

Recommended launch-day text:

    <h1 id="hubTitle">Weight, hair and hormone <span>programs online</span></h1>

Reasoning: it matches the new title word for word, changes only the first half, and makes no claim.

Fit warning: the first half grows from 17 characters to 24. This heading sits behind the vials in the top picture, so Vale must check it at 375 and 1280 before it is shown to you.

Fallback if it does not fit:

    <h1 id="hubTitle">Prescription programs <span>started online</span></h1>

Reasoning: 21 characters in the first half, puts the prescription fact in the biggest words on the page, and never goes stale because it names no group. "Started online" was chosen over "prescribed online", which would sound like a prescription is certain.

Related, a picture job and not a wording job: the top picture shows six vials, and the note above it in the file says six. At launch the picture either gains the new products or stays as a sample of the range. That is your call with Vale.

## Spot 4. About page, the programs sentence

File and line: `tools/pages.py` line 253, under the heading "What we offer access to".

Text today:

    Six programs: Tirzepatide, Semaglutide, Microdosing GLP-1, NAD+, Glutathione and Sermorelin. Every one is prescription only. Prescription required.

Each name is a link to its program page.

Recommended launch-day text, ready to paste as the Python line:

    'Programs in these groups: <a href="index.html#goals-weight">Weight</a>, <a href="index.html#goals-sexual">Sexual and women\'s health</a>, <a href="index.html#goals-hair">Hair</a>, <a href="index.html#goals-hormone">Hormone support</a> and <a href="index.html#goals-vitality">Vitality</a>. Every program is prescription only. Prescription required.',

Reasoning: no number and no program names, so adding or removing a program never makes it wrong. It uses the five group names exactly as the menu shows them, in the menu's order.

Two notes for Vale. First, the five link targets exist on the home page at line 115, but I could not test that each one opens its own group. If they do not, point all five at `index.html#goals`. Second, better still, build this sentence from the `GOALS` list in `tools/build_programs.py` so the group names are never typed twice.

The two lines after it stay as they are: the compounded medication sentence and the "See programs and prices" link.

## Spot 5. Pricing page title

File and line: `tools/pages.py` line 185. The build adds " | Velacore Health".

Text today, 32 characters, 50 with the ending:

    GLP-1 and Peptide Program Prices

Recommended launch-day text, 41 characters, 59 with the ending:

    Program Prices: Weight, Hair and Hormones

Reasoning: same three group words as the home title, so the two pages read as one site in search results.

Alternative, 27 characters, 45 with the ending:

    Prescription Program Prices

Reasoning: names no group, so it never goes stale, and it says prescription in the title. Pick this if 59 feels too close to the limit.

## Other lines that go stale at launch

You asked for a search of `public/faq.html`, `public/learn.html`, `public/gym.html`, `tools/pages.py` and `tools/articles.py`. I also looked at the rest of `public/index.html`. Lines that count programs or describe the site as only GLP-1 and peptides come first.

Lines that count programs or name the old scope:

- `public/index.html` line 16, `public/faq.html` line 16, `public/learn.html` line 16. The keywords tag on all three starts "peptide telehealth" and lists only the six current programs. Suggested launch-day text for all three: `telehealth, online visit, online prescription, GLP-1, semaglutide, tirzepatide, sermorelin, NAD+, sexual health, women's HRT, hair loss, licensed pharmacy`. Search engines ignore this tag, so removing it from all three is also fine.
- `public/index.html` line 254. "Three programs come in forms without one." With the hair programs and the sexual health tablets, three is wrong. Suggested: "Some programs come in forms without one." The rest of the line stays.
- `tools/pages.py` line 186, the pricing page description. "Programs from {{low_then}} every 4 weeks. One price covers medication, clinician reviews and shipping." Two problems at launch. The lowest price becomes the hair price, which is a From price. And shipping is not confirmed for the six new programs, which is why their own pages remove the shipping line. Suggested launch-day text, 129 characters: "Every program's price, shown before you start. No separate consultation fee. A licensed clinician decides. Prescription required."
- `tools/pages.py` lines 200 to 202. "Each program offers two plan types", month to month and prepaid. Not true for Sexual Health, priced per pack, or Women's HRT, billed every 12 weeks. Suggested: "Most programs offer two plan types." plus one line saying Sexual Health is priced per pack and Women's HRT is billed every 12 weeks.
- `public/gym.html` lines 15, 18 and 27, the title "Before You Start a GLP-1 Program", and line 74, the headings "GLP-1 programs" and "Also offered". This page is the gym landing page and is about GLP-1 on purpose, so the title can stay. But the "Also offered" block on this machine already shows all nine other programs. Decide whether a gym visitor should see all twelve or only the GLP-1 three.

Lines that do not count programs but only cover the first six:

- `tools/pages.py` line 58, How it works, eligibility: covers the GLP-1 programs only. Sexual Health is 21 and over. The closing sentence "Each program page states who the program is for" still holds.
- `tools/pages.py` lines 73 to 75, How it works, review schedule: names the six current programs only.
- `public/faq.html` line 123, "Who is eligible?", and line 37, the same answer in the page data: GLP-1 and microdosing only.
- `public/faq.html` line 127, "Do I need lab work?": does not say that HRT labs are paid by the patient.
- `public/index.html` line 233, the note under the program cards: says shipping is included and that all medications are prepared by a licensed compounding pharmacy. Neither is confirmed for the six new programs. It also ends "Individual results vary", which speaks of results; vc-reviewer should look at that phrase whether or not anything launches.
- Site wide: "licensed compounding pharmacy" in the About lede, `tools/pages.py` line 238, the How it works lede, line 15, and the page data in each head. Step 4 of `docs/launch-sexual-health-hrt.md` already covers this; the wording is broadened if OpenLoop says any new item is not compounded.

Checked and fine as they are:

- `tools/articles.py` line 194, "Velacore lists three GLP-1 programs". Still true at launch. None of the six new programs is a GLP-1.
- `public/learn.html` lines 14 and 85, and the "New to peptides?" teaser at `public/index.html` line 284. The Learn page is about peptides by design and does not describe the whole site.
- `tools/articles.py` has no line that counts all programs.

## What changed, what was verified, what is untested

What changed: this file was written. No other file was touched.

What was verified and how: each line number above was read in the file today. Each character count was done by hand; the method was checked against the Nov 18 count of 46 for today's title and matched.

What is untested: the compliance script was not run, because this agent cannot run scripts and the script scans `public/`, not `docs/`. The heading was not checked on a phone screen. The five About links were not clicked. No wording here has been through vc-reviewer.

The one next step: Vale sends this file to vc-reviewer, with the goal word question at the top, before you choose.

vc-copy

FOR DOURADO, Velacore Health

## Reviewer ruling, Dec 1 2026

vc-reviewer read this file the same night. The rulings below are for launch day only, after the agreement is signed and Dourado says yes.

- Home title, "Velacore Health | Telehealth for Weight, Hair and Hormones": PASS, 58 characters. Both alternatives pass too; the GLP-1 one is least preferred.
- Home description: the first draft was BLOCKED because "programs" covered only the first item, so support and vitality read as things the visit delivers. The reviewer's replacement is now the recommended text above, 144 characters: "Online visits for GLP-1 weight, sexual health, hair, hormone support and vitality programs. A licensed clinician decides. Prescription required." The alternative passes as written.
- Home headline, "Weight, hair and hormone programs online": PASS. Vale checked the fit in the browser: it takes the same three lines at 375 and two lines at 1280 as today's headline, nothing runs past the edge.
- About sentence with the five group links and no number: PASS. The five links work: the home page reads the goals address and opens that group.
- Pricing title, both versions: PASS.
- "Individual results vary" stays. It is a limiting disclaimer, not a claim.

Standing rule for goal words in a title, accepted by the reviewer. A bare group word is a label and not a claim when it is the menu's own word, no result word and no drug name sit beside it, the group has a live program that day, and there is no "your" or condition wording next to it. Only Weight, Hair, Hormone or Hormones and Sexual health may stand bare. Vitality and Hormone support need the word programs after them and never go in a title. The rule does not cover ads, and every new title still goes to the reviewer.

Launch blockers the reviewer found in other lines. Each must be fixed in the same batch as the launch.

- public/index.html line 233 and the hub line near line 101: "Shipping is included" and the compounding pharmacy sentence would cover all twelve programs. Neither is confirmed in writing for the six new ones.
- "Licensed compounding pharmacy" across the site, the About opening at tools/pages.py line 238 and How it works: waits for OpenLoop to say in writing which new items are compounded.
- tools/pages.py line 186, pricing description: use vc-copy's replacement above.
- tools/pages.py line 187, "Each program has one price", and the What one price includes list: not true for Sexual Health and Hair; video at no extra cost is in writing for the first six only.
- tools/pages.py lines 200 to 202, "Each program offers two plan types": not true for Sexual Health and Women's HRT.
- public/index.html line 254, "Three programs": becomes "Some programs".
- public/faq.html lines 37 and 123, eligibility: must say Sexual Health is 21 and over.
- public/faq.html line 127, labs: must say Women's HRT labs are paid by the patient.

Tidy-ups, not blockers: the keywords tags on the home, FAQ and Learn pages, the eligibility and review schedule lines on How it works, and the Also offered block on the gym page, which is Dourado's decision and goes back to the reviewer before any gym screen runs.

## Built as a switch, Dec 1 2026, late

Dourado said to fix the blocking lines in the local copy. They are built as one switch in tools/launch_swaps.py. Each line is kept in two versions, the wording for the first six programs and the wording for when the newer programs are live. The builders pick the side from LIVE in tools/draft_programs.py. Switching the newer programs off and rebuilding puts the first wording back; this was tested and gives back the committed home page and FAQ exactly.

On the launch side now: the home title, description and headline, the About sentence, the pricing title and description, the line under the Pricing heading, the home note under the cards, the needle-free count, the fees answer on the home page and the FAQ, the FAQ age and labs answers, the What one price includes opening, the two plan types line and the longer plans line. The six newer pricing cards link with About this program, and the hair rows in the full year table say From.

The reviewer blocked the first build on three points and gave the replacement wording, which is what is built: no line may say each program page lists what its price includes, because four of the newer pages do not; the line under the Pricing heading was typed in the builder and had not changed; and the fees answer contradicted the new labs answer.

Still blocking the launch, each waits on OpenLoop in writing. Add these to the next OpenLoop email.

- No separate consultation or physician fee on L-Carnitine and the two hair programs. Today that rests on the unsigned agreement draft.
- Shipping included for the six newer programs. Until then the launch side does not say it, and the refund policy and terms pages still say it with no limit: public/refund-policy.html lines 74 and 92, public/terms.html line 92.
- Refund if not prescribed for Sexual Health and Women's HRT. The site says it everywhere while those two pages say refund terms to be confirmed.
- A video visit at no extra cost for the newer programs: public/faq.html line 107, public/how-it-works.html line 92.
- Which newer items are compounded, and whether they ship to all 50 states. Licensed compounding pharmacy and the 50 states line stay as they are until then.
- Whether 24-week and 52-week plans exist on the newer programs, and how often Sexual Health packs refill and ship.
- The placeholders and safety text on the six newer program pages, the agreement signature and OpenLoop's approval of the pages.

## Same terms assumed, Dec 1 2026

Assume the newer programs are treated the same way as everything else. Built as SAME_TERMS = True in tools/draft_programs.py. The six newer program pages and Start pages now carry the same service lines as the first six: shipping included, refund in full if not prescribed, licensed compounding pharmacy, cancel any time, and the Draft placeholder wording is gone from the Sexual Health and Women's HRT answers. The home top, the note under the cards, the fees answer and the line under the Pricing heading say shipping is included for every program again. What is in writing as different stays different: Sexual Health is 21 and over and priced per pack, Women's HRT labs are paid by the patient, hair prices are From prices. This is an assumption, not OpenLoop's word in writing. vc-reviewer had held these lines back the same day and has not ruled on this version. Before any push, check each line against the signed agreement; setting SAME_TERMS to False and rebuilding puts the held back wording in place. The safety information on the six newer pages still waits for OpenLoop's clinical team.

So the list above, still blocking the launch, is no longer a list of questions to send. It is the list of lines to check against the signed agreement: consult fee, shipping, refund if not prescribed, video visit cost, compounding and the 50 states, and the longer plans.

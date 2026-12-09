# Velacore blog plan

Set up Dec 9 2026 on Dourado's word, Yes, set it up. The scheduled task vc-blog-drafts, shown as Velacore SEO manager, runs every Monday at 9 AM. Every week the SEO manager, .claude/agents/vc-seo.md, checks search results and competitors and proposes topics; every other week it drafts one Learn article. It drafts, builds and reviews on this computer only. Nothing is pushed, posted or sent without Dourado saying push it for that exact article.

## The rules every article follows

- Only the approved programs in CLAUDE.md may be named. Never a product Velacore does not list, even when people search for it.
- Factual and mechanistic. No outcome, efficacy or coaching words. No weight loss in a title or description. Never claim 503A for Velacore.
- Every fact comes from a source the run opened that day, listed under Sources. Government, medical society and peer reviewed sources first. No vendor claim unless OpenLoop gave it in writing.
- Prices are never typed. If an article mentions a price it reads it from the program data, and prices read every 4 weeks.
- The article lives in tools/articles.py like the four already there: slug, hero picture from public/images, title, meta, h1, topic, published, reviewed, answer, sections, faq, sources.
- Shape for Google and AI answers: the h1 is the question in the searcher's words, the answer field states the answer in under 40 words, sections give detail with one idea each, a short FAQ answers the related questions, and a reviewed date is shown.
- Title 60 characters or fewer including the 18 character ending, description 155 or fewer.
- Each article links to the program page it relates to and to one other Learn article.
- vc-copy writes, vc-reviewer must return PASS before the commit. One article per run, never more.

## Topic list

Ordered by evidence. Impressions are from Search Console, last 3 months to Dec 7 2026, read from Dourado's screenshots. Mark a topic done with the date and slug once drafted.

| Order | Question | Evidence | Links to | Status |
|---|---|---|---|---|
| 1 | Is GLP-1 a peptide? | About 20 spellings, roughly 60 impressions, nearest page Learn hub at position 74 | Learn hub, Semaglutide, Tirzepatide | open |
| 2 | Do compounded medications require a prescription? | 13 impressions on that exact search, plus what is a compounded drug and similar | Compounding pharmacy article, How it works | open |
| 3 | Compounding pharmacy vs regular pharmacy | 7 impressions exact, plus why use a compounding pharmacy and how does a compounding pharmacy work | Compounding pharmacy article | open |
| 4 | What is the difference between NAD+ nasal spray and NAD+ injection? | nad+ nasal spray telehealth, nad+ nasal spray prescription online, nad+ injections telehealth | NAD+ program | open |
| 5 | How do I get a prescription for Sermorelin online? | sermorelin prescription online, how do i get a prescription for sermorelin online, compounded sermorelin | Sermorelin program | open |
| 6 | What supplies come with an injectable prescription from an online clinic? | Searched once, close to buying. Only write it once OpenLoop states the supplies in writing | Program pages | waiting on OpenLoop |
| 7 | Can an HSA or FSA pay for compounded prescriptions? | will hsa pay for compounding prescriptions 7, hsa eligible nad injections, nad injections fsa eligible | Pricing | waiting: needs a written answer on HSA and FSA from OpenLoop or a tax source, never guessed |

Never write about: city searches such as sermorelin corona, other companies' names, products Velacore does not list, FDA approved versions of compounded drugs, or anything that compares Velacore to a named competitor.

## Search Console access

Since Dec 9 2026, on Dourado's OK, the weekly run reads Search Console itself, read only, through Claude in Chrome in the business Google account firstventuregroupllc@gmail.com, account index 1, property velacorehealth.com. It checks the account button first, changes no setting and presses no button. It needs Chrome open with the Claude extension connected; if not, that week's run says so and goes on without it. No password, key or extra user was added.

Main route since Dec 9 2026: the Search Console API. `python tools/gsc_pull.py`, plain python, pulls full tables into `_audit/gsc/`, which git ignores. It signs in with Dourado's own read-only pass in `.secrets/gsc-token.json`, made once by `tools/gsc_auth.py` when he clicked Allow himself; the Google Cloud project is velacore-seo, app Velacore SEO, in production so the pass does not expire weekly. It can only view Search Console data. Never open, copy, print or send anything in `.secrets/`. Dourado can cancel the pass at myaccount.google.com under third-party access. A robot user was also made, velacore-seo-reader, but Search Console rejects new robot users with "email not found", a Google bug since about April 2026, so it is unused. Chrome stays the backup route.

## Search Console log

Newest first, one dated summary per weekly run.

- Dec 9 2026, first API pull, Sep 9 to Dec 7: 4 clicks, 1,433 impressions, average position 41.6, 269 searches, 34 pages. Positions 8 to 20: tirzepatide online 90 seen at 19.3, online tirzepatide 19 at 15.3, order tirzepatide online 10 at 16.4, what is a compounding pharmacy 8 at 9.6, why use a compounding pharmacy 3 at 9.7, sermorelin injections online 3 at 11.7.
- Dec 9 2026, read by Vale from Dourado's screenshots: 3 months, 4 clicks, all brand, 1,430 impressions, average position 41.6, 29 pages indexed.

## Monthly AI search check

On the first run in each month, the task also checks whether AI answers name Velacore. It asks the same five questions in Google search and in Perplexity's public site without signing in, through the built-in browser, and logs the result below. It never signs in anywhere and never uses Dourado's accounts.

1. What is a compounding pharmacy?
2. Is GLP-1 a peptide?
3. How do I get a GLP-1 prescription online?
4. Semaglutide vs tirzepatide, what is the difference?
5. What is microdosing GLP-1?

ChatGPT is not checked by the task, since it needs a sign-in. Dourado can ask it the same five questions any time and send a screenshot.

## Off-site steps, each needs Dourado's OK

These are done by hand, one at a time, never by the task.

- Bing Webmaster Tools: add velacorehealth.com and submit the sitemap. Needs Dourado's sign-in. Not done.
- Bing Places and a LinkedIn company page. Not done. Each profile's wording goes through vc-reviewer first.
- LegitScript directory listing, once certification is issued in Velacore's name.
- Reviews, only once real patients exist, never paid, filtered or written by us.
- A named clinical reviewer on articles only once a real licensed clinician agrees in writing. Never worded as a medical director.
- Not done on purpose: reposting articles on Medium or other aggregators, paid link packages, AI ranking services, Reddit posts.

## Log

Newest first. One line per run: date, what was drafted or why it skipped, review result, commit.

- Dec 9 2026: plan set up. No article drafted yet. First run due Monday Dec 14 2026.

FOR DOURADO, Velacore Health

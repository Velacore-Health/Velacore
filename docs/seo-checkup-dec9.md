# SEO check up, Dec 9 2026

Read only. Nothing on the site was changed and nothing was pushed. Live site at dcd7aa0, checked from this computer the same day.

## The short answer

The site is in good shape for search. The basics are all correct on every page that should be found: titles, descriptions, one main heading, canonical addresses, sitemap, forwards, headers and speed. There is one real leak to fix, a handful of small tidy-ups, and a large gap that no script can fix: the site has almost no articles, so it can only be found by people who already search for a program by name.

Numbers I could not get without your sign-in are listed at the bottom. Those are the ones that tell us whether Google has actually indexed the pages and who is clicking.

## Update, Dec 9 evening: fixes are live, and the Search Console numbers are now exact

This section is newer than everything below it. Where they differ, trust this one.

### The fixes from the list below are live

The batch went out on your word. I checked the live site again tonight from this computer:

| Check | Result |
|---|---|
| / | 200, no forward |
| /index.html | one permanent 301 to / |
| /products/nad-injection | one 301 to /programs/nad |
| /collections/all | one 301 to /pricing |
| Made up address | true 404 |
| robots.txt and sitemap | both 200, sitemap lists 29 pages |
| Home page first byte | 0.26 seconds |

So fix 1 is done for the home page. The other .html twins, for example /faq.html, still answer 200 beside the clean address. The canonical tags settle which copy Google keeps. Leave it. Fix 2, the Refund Policy description, is live. Fixes 3, 4 and 5 are not done and are low value. The 376 links to index.html now point at /, so the forward costs no extra hop.

### Exact numbers, read through Google's API, Sep 9 to Dec 7

This replaces the numbers read from screenshots. They agree. 4 clicks, 1,433 impressions, average position 41.6, 269 different searches, 34 pages. Phones show 251 impressions at position 24.1. Computers show 1,177 at position 45.2. Impressions climbed from about 10 a day in mid November to 104 and 114 on Dec 5 and 6. The last two days Google has finished are Dec 6 and Dec 7, so the newest data is always about two days old.

Searches grouped by topic. Position is the average, weighted by impressions, lower is better:

| Topic | Searches | Impressions | Position |
|---|---|---|---|
| Tirzepatide | 62 | 360 | 31.4 |
| Compounding pharmacy | 78 | 323 | 42.4 |
| Semaglutide | 26 | 229 | 43.6 |
| Sermorelin and city searches | 12 | 185 | 72.8 |
| NAD+ | 25 | 130 | 67.9 |
| GLP-1 | 43 | 102 | 71.9 |
| Peptide | 31 | 93 | 70.7 |
| Brand, velacore | 2 | 34 | 3.4 |

Three findings that were not visible from screenshots:

1. The compounding pharmacy article shows page one for one search and no clicks, but the tags are not the cause. what is a pharmacy compounding lab shows 106 impressions at position 5.9, 0 clicks. The vc-seo read, later the same evening, found only 5 days of data for it, Dec 2 to Dec 6, desktop and US only, then 0 on Dec 7. The same words without a question mark rank at 91.2 while the question mark spelling ranks at 9.6, so a title cannot be the cause. All seven question mark searches on the site rank between 7 and 17.5 with no clicks, which looks like a different results surface or an automated source. This is judgment, not proven. Decision: tags unchanged. Recheck around Jan 6 2027 with python tools/gsc_pull.py. The better work on this page is fuller education on 503A and 503B, about 85 impressions at positions 20 to 60, through vc-copy and vc-reviewer.
2. Tirzepatide online is in striking distance now. 90 impressions at position 19.3, with the nearby spellings online tirzepatide at 15.3, order tirzepatide online at 16.4 and tirzepatide prescription online at 22.5. My earlier note said the method did not apply yet. For this one search it does. Still, do not rewrite the program title. Recheck in 4 to 6 weeks, since the site is new and rankings are still settling. Title wording on a program page is compliance wording and goes through vc-reviewer.
3. Mobile ranks better than computer, 24.1 against 45.2. Nothing to fix. Most of the ad plan is phone first anyway.

Still true from the earlier read: the biggest gap is a plain article answering is GLP-1 a peptide, about 60 impressions across 20 spellings, nearest page the Learn hub at 74. The first Monday run of the SEO manager, Dec 14, picks that topic. The searches for Corona, 161 impressions across three programs, are not worth chasing. 503A searches show 85 impressions, and the site never claims 503A for Velacore, so the article stays education only.

### What is still not measured

- Real visitor speed. Core Web Vitals needs more traffic first.
- Bing, since the site was never submitted there. That is the next step for you, one at a time: Bing Webmaster Tools with the sitemap.
- Links from other sites and the AI answer check. The first run of the SEO manager does the AI check.
- Whether Google accepted the new forwards. Look again in 4 to 6 weeks along with the program page positions.
- A real phone.

## What I measured

Every page in public/ was read by a script, 46 pages in all. 29 are meant to be found and 17 are hidden from search on purpose.

| Check | Result |
|---|---|
| Pages meant to be found | 29, every one in the sitemap, every one answers 200 on the live site |
| Hidden on purpose | 15 Start pages, the Crunch page and the 404 page, all marked noindex |
| Titles | All 29 are between 25 and 60 characters, none repeated |
| Descriptions | All 29 present, all unique. 28 fit in 155 characters, 1 does not, see item 2 |
| Main heading | Exactly one on every page |
| Canonical address | Present on every page and matches the clean address in the sitemap on all 29 |
| Share picture and card tags | Present on every page, share picture 124 KB |
| Picture descriptions | No picture is missing its description text |
| Language and phone tags | Present on every page |
| Structured data | Present on 25 of 29, see item 5 |
| Domain forwards | velacorehealth.com, http, velacore.health and the Netlify address all forward to https://www.velacorehealth.com in two steps for the bare and http forms and one step for the rest, every first step a permanent 301, read without following the forward |
| Old addresses | /gym goes to /crunch, and the old 503A article address goes to the new one, both permanent |
| Missing page | A made up address returns a true 404, not a soft 200 |
| robots.txt | Allows everything, names the sitemap |
| Security headers | HTTPS enforced, nosniff, frame and content rules all present |
| Speed, from this computer | The home page file is 54 KB, its first byte arrives in 0.10 seconds and the whole file in 0.15 seconds. Pictures and style sheet were not timed |
| Compliance check | 0 fail, 7 review, the same review items as before |
| Site audit, live included | 1 fail, the known Start placeholder links, and every rendered check at 375 and 1280 clean |

No title, description or share tag on any page contains weight loss, checked by script, which keeps the Nov 18 ruling in docs/seo-titles-nov18.md. The Online Visit title pattern is also still in place.

## What Search Console showed, Dec 9, from Dourado's screenshots

Pages screen: 29 indexed, 39 not indexed. The 29 indexed match the 29 pages meant to be found. The 39 are 13 noindex on purpose, 3 redirects, 22 not found and 1 blocked by robots.txt.

The 22 not found are old addresses Google remembers from earlier versions of the site, seen in the examples list. Today 16 of the 17 I tested on www still answer 404, and the 17th, /about, is a live page now. Groups:
- Old Shopify store paths: /cart, /collections/all, /policies/privacy-policy, /policies/terms-of-service, /pages/telehealth-consent, /pages/data-sharing-opt-out, /products/tirzepatide-program, /products/semaglutide-program, /products/sermorelin, /products/nad-injection, /products/glutathione-injection.
- Pages from the first version of the site: /wellness-education, /find-your-wellness-program, /medical-disclaimer, /refund-cancellation-policy, /home.
- Junk paths a store platform makes: /b, /cdn, /wpm and a broken address with a code fragment in it.

A 404 on a dead address costs nothing in ranking. The only thing worth doing is forwarding the ones that have a clear new home, so anyone with an old link or bookmark lands on the right page: the five product paths to their program pages, the policy and consent paths to the matching legal page, and /refund-cancellation-policy to /refund-policy. Leave the junk paths as 404. This is a netlify.toml change, needs your push OK, and is untested. The five program names are already public, so nothing new is named.

The 1 page blocked by robots.txt is /sf_private_access_tokens, an internal path from the old Shopify store, first noticed Nov 13. Nothing to fix.

Performance screen, last 3 months, Nov 11 to Dec 7: 4 clicks, 1,430 impressions, click rate 0.3 percent, average position 41.6, 269 different searches. Impressions grew from about 10 a day in mid November to about 120 a day on Dec 5. All 4 clicks, as far as the screens show, came from brand searches, mainly velacore, which sits at position 3.5. The Generative AI report shows 32 impressions and 1 click, led by the compounding pharmacy article with 13 and the home page with 10.

Which pages Google shows, position is the average, lower is better:

| Page | Impressions | Position | Clicks |
|---|---|---|---|
| Home | 74 | 7.9 | 4 |
| Tirzepatide program | 381 | 30.9 | 0 |
| Compounding pharmacy article | 332 | 39.5 | 0 |
| Semaglutide program | 244 | 43.4 | 0 |
| NAD+ program | 137 | 66.9 | 0 |
| Learn hub | 85 | 74.4 | 0 |
| Sermorelin program | 77 | 53.9 | 0 |
| Microdosing, Women's HRT, GLP-1 how to article | 12 to 15 each | 59 to 61 | 0 |
| FAQ, How it works, Clinicians | 5 to 11 each | 7 to 11 | 0 |
| Glutathione program | 9 | 16.0 | 0 |

What I read from it, as judgment and not measurement:
- The site is about four weeks old to Google and is being tested on page 3 to 5 for treatment searches. Position 31 for tirzepatide and 43 for semaglutide is normal for a new site against large competitors. A title rewrite will not fix that and the striking distance method does not apply yet, since it targets positions 8 to 20. Do not change the program titles now. Look again in 4 to 6 weeks and log what moved.
- Old Shopify addresses still show in search and now 404: /medical-disclaimer with 14 impressions, /cart with 3, /collections/all with 2, and /policies/privacy-policy with 1. That makes the forwards in the fix list below worth doing. /medical-disclaimer has no matching page now, so a forward there needs your call, since sending it to an unrelated page is treated by Google as a dead page anyway.
- A gap with real evidence: about 20 spellings of is GLP-1 a peptide, for example glp 1 s peptide, are glp1s peptides, is glp-1 a peptide, add up to roughly 60 impressions, and the closest page is the Learn hub at position 74. One plain article answering that question is the best single piece of new content. It must stay mechanistic with no outcome claims and go through vc-copy and vc-reviewer.
- The compounding pharmacy article is the page with the most search interest after the program pages and sits at position 39.5. It is education only and carries no 503A claim for Velacore. Improving it is the next best content job.
- Do not chase city searches such as sermorelin corona, which are about 160 impressions across three spellings. Velacore is not local. Do not chase searches for other companies with names like ours, or for products Velacore does not list.

## What to fix, in order

### 1. Two live copies of every page, a small leak. Fix first.

The live site answers 200 on both /index.html and /programs/nad.html. I tested /faq.html, /about.html and one Learn article the same way and all three also answer 200 next to their clean address. The rule in netlify.toml that forwards /index.html to the home page does not take effect, because Netlify serves a real file first unless the rule says force = true. The canonical tags tell Google which copy to keep, and Google obeys that most of the time, so the harm today is small. Still, one address per page is cleaner and costs nothing.

Fix, kept small on purpose: add force = true to the one exact /index.html rule and let the canonical tags handle the other .html twins. I would not add a forward for every .html address, because the existing rules that map a clean address to its .html file sit beside it and that setup can loop forever. This is untested until deployed, and a push needs your OK like any other.

### 2. One description is too long

The Refund Policy description, and its share and card copies, are all 158 characters and the limit used on this site is 155, so Google may cut it off at the end. It reads: Your program payment is refunded in full if the clinician does not prescribe. You can cancel any time, and any billing period not yet shipped can be refunded. Cut the last clause to "any billing period not yet shipped is refundable" and it fits. This is wording about refunds, so vc-reviewer should clear it.

### 3. Pictures and files are not remembered by the browser

The site tells browsers to check again on every visit for the style sheet, the script and the pictures. The check usually comes back as unchanged with no download, so the cost is small and I did not measure it. A longer life would save those checks for return visitors. Fix: one header rule in netlify.toml giving /images/* a long life. It is safe because every picture has a fixed name per program, with one catch: when you swap a product picture the name stays the same, so a long life would show the old picture to returning visitors. The honest options are a one week life on pictures, or leave it alone. My advice is one week on /images/* and leave the style sheet and script as they are.

### 4. The sitemap dates are half filled

Only the 4 articles carry a last changed date. The other 25 carry none. Google ignores wrong dates and trusts accurate ones, so either add the real last changed date to all of them from the build, or leave it as is. Low value, not worth a push alone.

### 5. The four legal pages are the odd ones out. They are hand written pages whose tags come from tools/seo_head.py.

privacy, terms, telehealth-consent and refund-policy have no structured data, and each has two images with no width and height set. The images are small, so no visible jump, but the rule in CLAUDE.md says every image carries both. Fix is in tools/seo_head.py and by hand in the four files. Low.

### 6. The FAQ question markup probably earns nothing now

12 program pages and several others carry FAQ structured data. Since August 2023 Google has shown FAQ rich results only for well known government and health authority sites. That is from my memory of Google's own announcement and I did not recheck it today, so treat it as unverified. If it is right, Velacore will not get the expandable answers in search. The markup is harmless as long as it matches the visible text word for word, which it appears to, so my advice is to leave it and not spend time on it.

## The bigger gap: very little to find

The site has 12 program pages, 7 stand-alone pages and 4 articles. A person who types a program name can find us. A person who asks a question first cannot, because we answer very few of them. This is my judgment, not a measurement. I have no search volume numbers for any of these, and I will not invent any.

What would help, written the way the site already writes, factual and mechanistic with no outcome claims:

- One plain article per program that explains what the compound is and how it is taken, in the same pass as the What it does section. The four existing articles are the pattern.
- State and eligibility questions, which the FAQ already answers in pieces and could become their own pages.
- Every new article needs vc-copy to write it and vc-reviewer to pass it, and the word prescription rules and no weight loss rule still hold.

None of this is urgent before LegitScript. Thin pages hurt more than none, so I would write few and good.

## Not checked, and why

- Real visitor speed data. The Core Web Vitals screen, updated Dec 7, says not enough usage data in the last 90 days for both mobile and desktop, so Google has no field numbers yet. Pages and Performance were read from Dourado's screenshots on Dec 9. A lab test with Google's PageSpeed Insights would fill the gap and was not run.
- Bing and other search engines, since nothing says the site was ever submitted there.
- Search Console query positions per search, since only the page level position was captured.
- Links from other sites. The marketing connector for that needs your sign in and is not connected.
- A real phone. All rendering checks ran in a computer browser at 375 and 1280 width.
- Google's own rich result and mobile friendly testers, which need a browser session I did not open.
- The Crunch page in search, which is noindex on purpose, so it will never appear there.

## Next step

Your word on whether the SEO manager should draft fuller 503A and 503B education for the compounding pharmacy article, through vc-copy and vc-reviewer, nothing pushed without your OK. The tags stay as they are. The earlier small fixes are already live.

## What changed, what was verified

Changed: this report only. Verified by script and by live requests from this computer, as listed above. Untested: everything in the list just above.

## Not changed

No file on the site changed. The two untracked drafts, docs/meta-launch-plan.md and docs/openloop-redline-reply-draft-dec8.md, were left alone.

FOR DOURADO, Velacore Health

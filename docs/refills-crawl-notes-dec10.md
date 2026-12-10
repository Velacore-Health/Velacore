# Refills crawl notes, Dec 10 2026

Raw facts from the deeper pass on refills.com. This was the input for the final write-up, docs/competitor-refills-assessment.md, which replaced the two earlier Refills files. Read only. Nothing built or pushed.

Method: the sitemap at refills.com/sitemap.xml lists 74 pages. Each was fetched as text and saved in the scratchpad, outside the repo. The disclaimer, menu and footer were stripped. About 15 pages were read in full or in large part, the rest were counted and sampled. Meta's public Ad Library was searched without signing in. Nothing was typed on their site and no quiz answer was given. Treat every Refills number as their claim, not a fact.

Naming rule held: this file names only treatments already on Velacore's approved list. Other products are described by category.

## What the sitemap shows

- 74 pages in total. 41 are articles under a health guide folder, about 12 are product pages, the rest are policies, legal, press, a glossary of about 70,000 characters, and a blog index.
- The article dates in the sitemap: 14 in April 2026, 2 in May, 2 in June, 9 in July, 6 in August, 5 in September, 3 in December. So they built a library fast in the first month and have kept a steady cadence of a few a month. Two of the articles are 25,000 to 42,000 characters long. The home page was updated Dec 4, the product pages Dec 2 to Dec 4, so the site is being edited weekly.
- Press page holds one release dated April 26 2026. It names a CEO and says the company was founded in April 2025. It describes itself as a new telehealth company with a growing catalog.
- A newer product page, dated Dec 4, sells a two product bundle in a category we do not carry. It lists $149 a month for each item and $269 a month for the pair, which is $29 under $298. So the ad's $29 line agrees with the site. The struck through $399 on the Instagram landing page does not match either number.

## What the articles are

The health guide folder is a search and trust engine. Topics seen in the titles: cost, eligibility, dosing and titration charts, timelines by month, plateaus, nausea, alcohol, heart, sleep, joints, microdosing, what happens if you stop, what to do on a missed dose, a plain comparison of the two main GLP-1 drugs, insurance coverage, travel, nutrition, longevity, hormone support for women, and several about products that are not on our list. Patterns:
- Long pages, a key takeaways box near the top, plain headings in question form, a one line disclaimer, links down to the matching product page.
- The cost guide anchors the price against branded list prices and cites a named outside source for that figure, then states its own price and says to check the product page since terms can change.
- Several pages carry a testimonial theme headed Real patient results, and one is a single patient story. Those are the ones we cannot copy.
- Titles lead with the question a person types, for example what to do if you miss a dose, week by week dosing, what it costs. That is the same method vc-seo already uses.
- Many guides cover dosing and titration. Whether we can publish dosing content is a compliance question, not a design one. COMPLIANCE.md and vc-reviewer decide.

## Product pages, as seen

- Each product has its own page with the same skeleton: a one line promise, three ticks under the button, what it is, benefits, who it is for, a four word what it does line, a three step process, a long wall of first name testimonials, a quality block, then an FAQ.
- The GLP-1 page carries 12 named testimonials with pounds lost, from 40 to 120 pounds, and nine more short quotes. It states a body fat loss per week figure with an asterisk. The weight loss hub says an average percent of body weight lost.
- A quality block lists four named tests, potency every 3 to 6 months within plus or minus 10 percent, sterility, pH and endotoxin, with the standards named, and says a patient can ask for a certificate of analysis. This is the best trust content on the site and it is factual. We can only write the same kind of block if OpenLoop's pharmacies confirm each test in writing.
- The daily health pages for NAD+ and Sermorelin use benefit language and a who it is for paragraph that we cannot use. The Sermorelin page calls it a safer alternative to other hormone products. A plain what it is paragraph, a what is included list and a vial size line are the parts that are fact only.
- Prices appear on the home page and product pages as a daily figure and a monthly figure, with a holiday promotion from $69 a month on the site bar. The GLP-1 product page titles say from $5 a day, and their own cost article says that works out to roughly $150 across a 30 day month.
- Subscription terms from the FAQ: pause, skip or cancel anytime in the account, a reminder email before every charge, no long term commitment, lower prices for subscribers, a clinician check at set points rather than every month. The Returns page says all prescription sales are final once the package is with the carrier, and a customer can cancel or change details before the order goes to the pharmacy.

## Site build

- Built on Webflow. A style sheet and fonts served from Webflow's CDN, a display serif and a sans for buttons.
- Intellimize, a page personalization and testing tool, is installed on the home page. That means the headline, offer or layout a visitor sees may differ by visitor. What I saw may not be what everyone sees.
- Every Get Started link on the home page carries a different tracking tag by position, hero, product row, mobile, 24 7 support, advantages and professionals. So they measure which button on which block earns the click.
- Offer links carry a promotion code in the address, for example the holiday offer, and open straight into a quiz at their app subdomain.
- Scripts on the home page include Facebook, TikTok, Pinterest, Snapchat, X, Bing, Google Ads, Taboola, MGID, Clarity and Northbeam. This is the broadest spread of ad tracking I have seen from a telehealth site in this research. Whether it is wise for us is for vc-ads and the attorney. We take none of it.
- Contact page lists a Delaware address, a toll free support line and separate mailboxes for press, employers and recruiting.

## Meta Ad Library, what it showed

- The Refills Health page, the one linked from their site, shows no active or past ads in the United States.
- A keyword search for the domain returns about 22,000 results that are mostly other advertisers using the word refills, so it is not usable.
- The ad Dourado saw came from a different page called Supplement ranked. An exact phrase search for that name returned about 30 ads from review style pages that rank supplements, such as top five lists written to look like a lab test. That is the same style of page. It suggests the ad ran through affiliate or partner pages and not through Refills' own page. This is an inference. I could not find the specific ad.
- Several ads in that search were hidden behind an age sign in. Not signed in, so not read.

## What the earlier two files should be corrected on

1. The $29 comparison in the ad is consistent with the site's own $149 each. Only the struck through $399 is out of line.
2. The ad did not come from a Refills page. Ranked and review style pages are a channel on their own, and the copy on those pages is not Refills' copy.
3. The first assessment called itself full. It was not. This pass covers the rest of the sitemap and the Ad Library.

## Still not read

- The quiz after its first screen, checkout, account area, emails and texts. Needs real answers or a payment, so it stops here.
- The body text of about 35 articles and the glossary, only counted and sampled.
- The privacy, HIPAA and consent pages, beyond their titles.
- Any ad, video, page or review outside the site itself, including Trustpilot.
- Page speed and behavior at widths other than 1280 and 375.

FOR DOURADO, Velacore Health

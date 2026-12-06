# SXO Findings: baagvaani.com (analysis date 2026-12-06)

SXO Gap Score is separate from the SEO Health Score. Page data comes from raw/crawl-summary.json. I reused the cache and did not re-fetch. Five WebSearch queries were run (budget about 8).

## Headline finding
Mismatch is MEDIUM overall, with one HIGH:
- Spray schedule: the SERP is dominated by government PDFs and news reprints (eudyan.hp.gov.in, Nauni, global-agriculture, krishakjagat). Baagvaani has an interactive, altitude-band HowTo page. The page type is aligned (reference/tool). The problem is trust and findability, not type.
- Disease page: the SERP is a mix of educational guides and extension PDFs. Baagvaani's page is aligned but thin (637 words).
- Rootstock page (HIGH, an opportunity): English and Hindi queries return only UK, US and Canadian extension pages. No India-specific rootstock comparison appears. The page type fits, but only if it states Himalayan suitability and where to buy.

## SERP Features & Question Signals
WebSearch hides live Google features. Rows marked (inferred) come from result mix. Rows marked (fallback) are labelled Question-mining fallback (live Google PAA box hidden in WebSearch).

| Feature | Observation |
|---|---|
| AI Overview | Not observable. Likely for "apple scab symptoms control" (inferred). |
| Featured Snippet | Likely a chemical-by-stage table from HP schedule PDFs (inferred) |
| PAA | Not observable. Fallback questions: when to spray for scab at green tip? Which fungicide at pink bud? What if it rains within 12 hours of spraying? M9 or MM106 for hills? Is M9 suitable for replanting? |
| Video/Image | Not observed |
| Local Pack | None. HP and J&K state-department intent only. |
| Discussions/Forums | None observed |
| Related Searches | Not exposed. Hindi queries show "schedule + year" patterns (2024, 2025). |

## SERP consensus
- "apple spray schedule Himachal/Kashmir": government PDF or reference table, about 70% confidence (7 of 10 results are eudyan, krishikosh, global-agriculture or krishakjagat). Annual freshness (2024, 2025 editions) is rewarded. Baagvaani did not appear.
- "apple scab symptoms control India": educational guide or extension PDF, about 60%. The results are NHB, Vikaspedia, BigHaat, slideshare and a journal.
- Rootstock (English and Hindi): UK/US/Ontario extension guides, about 80%. No Indian result. Hindi queries return English pages.
- Hindi scab query: weak, with a blog, a patent PDF and Vikaspedia Hindi. This is a low-competition Hindi opening.

## Target classification
| Page | Type | Words | Schema | Mismatch |
|---|---|---|---|---|
| /diseases/apple-scab | Educational guide / reference | 637 | Article, BreadcrumbList | ALIGNED to MEDIUM (thin vs guides) |
| /spray-schedule | Interactive reference tool (HowTo) | 4691 | BreadcrumbList, HowTo | ALIGNED. Duplicate title across 6 query-string URLs |
| /rootstock/m-9 | Reference/comparison entity page | 536 | Article, BreadcrumbList | MEDIUM. Lacks a hill-orchard decision frame |

## User stories (each cites a signal)
1. Awareness: a grower sees leaf spots and asks "what is this and is it scab?" (signal: scab symptom guides from NHB/Vikaspedia; Hindi snippets lead with leaf symptoms).
2. Decision: a grower asks "what do I spray this week at my altitude?" (signal: HP schedules organised by stage; PAA fallback on green tip and pink bud).
3. Decision: a grower asks "it rained after I sprayed; do I repeat?" (signal: the 12-hour rule repeated in 3 results).
4. Consideration: an orchardist asks "M9 or MM106/MM111 for my slope and soil?" (signal: only foreign guides rank; they discuss drainage, replant and fire blight).
5. Consideration: a dealer asks "which active ingredient and dose per 200 L?" (signal: dosage per 100 L vs 200 L conflict across sources).

## Gap analysis (average across the 3 pages, 100 points)
| Dimension | Score | Evidence |
|---|---|---|
| Page type | 12/15 | Matches reference/tool types |
| Content depth | 9/15 | Scab 637 words. Rootstock 291 words on the index. Spray page is deep but 4691 words of repeated stage blocks |
| UX | 9/15 | Duplicate titles and meta on filtered URLs. Band and stage filters give a phone-friendly pattern. Broken link /diseases/flyspeck (404) |
| Schema | 9/15 | HowTo on schedule is good. No FAQPage. Rootstock index has no Article. Variety pages share duplicate descriptions |
| Media | 8/15 | 5 of 5 images lack alt on the spray page. 5 of 27 on scab. No video |
| Authority | 7/15 | No visible citations to Nauni or HP schedule, and no author or review date seen in the crawl data |
| Freshness | 5/10 | No "schedule year" or last-updated signal, which competitors use in titles (2024, 2025) |
**SXO Gap Score: about 59/100.**

## Persona scoring (Relevance, Clarity, Trust, Action, 25 each)
| Persona | Rel | Clr | Trust | Act | Total |
|---|---|---|---|---|---|
| Smallholder on phone (Hindi-first) | 20 | 14 | 12 | 15 | 61 |
| Progressive orchardist | 21 | 16 | 12 | 14 | 63 |
| Agri-input dealer | 15 | 13 | 10 | 10 | 48 |

Recommendations, weakest persona first:
1. Dealer: show active ingredient, dose per 200 L and trade-name examples with a "buy or find nearby" link. Reconcile units and show the label caveat.
2. Smallholder: make Hindi pages equivalent and lead with a "do this now" card. Use big-tap band selectors, light pages and the app link. Fix missing alt text.
3. Orchardist: add rootstock decision tables (slope, soil, drainage, replant, staking) with Himalayan trial references.
4. All: cite Nauni and HP schedules and the release year, add reviewer and "updated" dates, and name a schedule year in the title, such as "Apple Spray Schedule 2026 (HP, J&K)".
5. Set canonicals so filtered URLs (?band=, ?fruit=, ?stage=) point to the main page, or give each a unique title.
6. Expand the scab page to 1200 or more words (symptom photos, timeline, resistant varieties, FAQ with FAQPage schema). Fix the /diseases/flyspeck 404.

Cross-skill: /seo schema (FAQPage, Dataset), /seo content (E-E-A-T on agronomic advice), /seo page.

## Limitations
- WebSearch is US-only and hides live PAA, AI Overview and local results. Rankings are approximated, and Baagvaani's own position was not measured.
- Search used 5 queries. Rendered DOM, Core Web Vitals and real user behaviour were not assessed. Page data comes from the crawl, which was truncated at 300 of 844 sitemap URLs.
- Sample covers one disease, one rootstock and the spray page. No browser sandbox warning was seen because no render was run.
- Agronomic accuracy of the page's chemical advice was not verified.

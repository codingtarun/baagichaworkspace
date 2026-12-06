# GEO / AI Search Readiness - baagvaani.com (2026-12-06)
Heuristic checklist score, not a predicted citation rate. AI readiness 68/100; citability 66/100.

| Dimension | Weight | Score |
|---|---|---|
| Citability | 25 | 66 |
| Structural readability | 20 | 78 |
| Multi-modal | 15 | 55 |
| Authority & brand | 20 | 45 |
| Technical accessibility | 20 | 90 |

## Crawler access (robots.txt: User-agent * with Allow /, only admin/login/cart/checkout disallowed)
- OAI-SearchBot (ChatGPT Search), Claude-SearchBot, PerplexityBot, Googlebot/Bingbot: allowed (no specific rules, wildcard applies)
- GPTBot, ClaudeBot, CCBot, Google-Extended, Applebot-Extended, cohere-ai (training / Gemini grounding): allowed, no opt-out. Owner decision.
- SSR: server-rendered HTML (PHP); content visible without JS. Sitemap: 844 URLs, EN + /hi hreflang pairs.
- /llms.txt: present (HTTP 200), well-formed, accurate. No hidden or prompt-like instructions; the "Notes for AI engines" section is plain glossary facts (altitude bands, strain definition, disclaimer): not a violation. No Google ranking weight.
- RSL 1.0: not found.

## Citability (pages sampled)
- /diseases/apple-scab: sections About / When it strikes / How to spot / Prevention / Organic treatment / Sprays that control it, Quick facts. Good structure; headings are topic labels, not questions; schema Article. Collapsed "fold" sections may hide text from some extractors; lacks visible author/reviewer and cited sources (no link to HP Horticulture / CIB&RC on page found).
- /spray-schedule: stage-wise H2 (Dormancy, Silver tip, Green tip...), HowTo schema, altitude bands. Strong and unique. Weakness: apple only for this URL, "verified sprays" lack year/source; filter URLs (?band=, ?fruit=) duplicate titles (crawl).
- /rootstock/fruit/apple: tile/table listing (B.9, G.41, EMLA 9...) with "HP Rec." column; little prose, no direct "which rootstock for altitude X" answer block.
- Blog (e.g. rootstock profitability post): named author (Tarun Chauhan), datePublished 2026-08-02, BlogPosting, TOC, numbered H2s. Best citability page type; headings are statements not questions.
- Note: the /disease/<slug> path 404s; real path is /diseases/<slug> (check internal links/hreflang).

## Entity clarity
- Organization + WebSite JSON-LD on home: name, alternateName (Hindi), logo, email, areaServed. NO sameAs, no founder/Person, no SoftwareApplication/MobileApplication schema, no foundingDate. About page names Tarun Chauhan and Pranav (RegenApples/RegenMeet founder) as co-founders.
- No Play Store link found on /app or home HTML (only beta access request modal); app appears to be beta / APK-only.
- Brand name is easily confused with Gramvaani, Bhagwaanji, Bharatavani.

## Search & Entity Grounding Check (WebSearch Proxy) - point-in-time; results vary by model, session, location
| query | type | appeared | domain_cited | sources_cited | factual_errors |
|---|---|---|---|---|---|
| apple scab spray schedule Himachal | use-case | No | No | eudyan.hp.gov.in, tribuneindia.com, global-agriculture.com, nhb.gov.in, ipm.ucanr.edu | none |
| best apple rootstock for high altitude Himalayan orchard | category | No | No | icar epubs, agris.fao.org, tribuneindia, freshplaza, vikaspedia | none |
| Baagvaani app | brand | No | No | apps.apple.com, play.google.com (unrelated Vaani apps) | engine suggested "Bhagwaanji" |
| baagvaani.com | brand | No | No | gramvaani.org, bharatavani.in, aawaz.com | engine could not identify site |
| apple scab control sprays Himachal green tip captan growers baagvaani | use-case | No | No | eudyan.hp.gov.in, nhb.gov.in, ipm.ucanr.edu | none |
| Baagvaani orchard advice Himalayan growers Play Store | brand+category | No | No | orchardly (appadvice/yourstory), play.google.com Plant Tech Agro | none; competitor Orchardly surfaced |
Result: 0/6 appearances; brand not recognized. recheck_date: 2027-01-05.

## Off-Site Entity Consistency Matrix (only what was found)
| platform | url | links_to_site | name_match | facts_status | notes |
|---|---|---|---|---|---|
| Google Play | not found | n/a | n/a | n/a | No listing surfaced in search or site HTML |
| Wikipedia/Wikidata | not found | n/a | n/a | n/a | no entity |
| Social profiles (X/FB/IG/YouTube/LinkedIn) | none linked from home HTML; none surfaced in search | n/a | n/a | n/a | not verified; owner should supply list |
| Third-party mentions | none found | n/a | n/a | n/a | brand searches return unrelated Vaani sites |
fact_contradictions: none observable (no profiles to compare).

## Platform readiness (qualitative; no paid-tool data)
Google AIO: good (crawlable, schema, bilingual). Bing/Copilot: good technically, no brand presence. ChatGPT / Perplexity: crawlable but unknown brand, and government PDFs dominate the queries. All dependent on off-site signals.

## Top 5 changes
1. Add sameAs + founder Person + MobileApplication/SoftwareApplication schema; create/link real profiles (YouTube, X, LinkedIn, Play listing). Codebase/CMS + Off-Site, 3h.
2. Publish a Play Store listing (or a clear APK page) and link from home/app. Off-Site, 1-2 days.
3. Add citations and "reviewed by / last updated" lines plus source links (HP Horticulture/UHF Nauni, CIB&RC) on disease, spray and rootstock pages; add dateModified. Codebase/CMS, 1 day.
4. Add direct answer blocks (40-60 words) and question headings, e.g. "Which apple rootstock suits above 8000 ft?", "When to spray for apple scab?", with FAQ content; open collapsed folds in HTML. Codebase/CMS, 1-2 days.
5. Off-site brand mentions: YouTube explainers, Reddit/r/IndianFarmers or hill-grower groups, RegenMeet/RegenApples cross-links, Hindi directories. Off-Site, ongoing. Also canonicalize ?band/?fruit URLs and fix /disease/<slug> 404.

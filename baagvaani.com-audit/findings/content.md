# Content quality / E-E-A-T: baagvaani.com

Score: 68/100. E-E-A-T weighted 60 (Exp 75, Expertise 55, Authority 45, Trust 65). AI citation readiness 70.

## [high] No named reviewer or credentials for agrochemical dosing advice (YMYL-adjacent)
- Evidence: About claims 'fact-checked by agronomists' and 'horticulture experts' but names none. Only team: Tarun Chauhan (software engineer, farmer family) and Pranav Rawat (regenerative farmer, 'chemical-free orcharding'). Blog author schema = Tarun Chauhan on agronomy posts. Chemical pages cite no source beyond 'checked against CIB&RC' and 'Drawing: PubChem'.
- Fix: Name the agronomist/horticulture reviewer(s) with credentials and institution; add reviewedBy + visible 'Reviewed by / last reviewed' to chemical, disease and spray-schedule pages; cite ICAR/CIB&RC/university schedule per dose; create author pages. (effort medium)
- Verify: Chemical page shows reviewer name, review date, source link; Person schema has jobTitle/sameAs

## [high] Chemical pages with no dose/data and one-word meta descriptions
- Evidence: /chemicals/aureofungin: 296 words, 'Problems 0', Dose/Wait/Re-entry all '-', meta description 'Fungicide'. Boscalid: Dose '-', Re-entry '-'. Roughly 33 of 40 chemical pages have meta description of just 'Fungicide'/'Miticide'/'Insecticide'; 3 more are raw 'Fungicide · dose' fields. Titles promise 'dose, waiting period and uses'.
- Fix: Fill dose and re-entry fields or noindex/hide incomplete pages; write real descriptions from page facts; do not promise dose in title when absent. (effort medium)
- Verify: No chemical page shows '-' for dose; meta descriptions >70 chars and unique

## [medium] Thin and duplicated listing/filter URLs
- Evidence: 15 crawled pages <300 words (blog tags/categories, /rootstock 291, /variety-strain 297, chemicals/aureofungin). ~190 of 300 crawled URLs are ?band=/&stage= variants of the homepage sharing identical title/description (canonical points to /). 6 spray-schedule param URLs share title/H1; apricot variant is titled 'Apple spray schedule'.
- Fix: Noindex or remove thin tag pages; keep param variants canonicalised and out of internal links/sitemap; fruit-specific title when ?fruit= has distinct content. (effort low)
- Verify: Crawl shows 0 duplicate titles among canonical URLs

## [medium] Variety template descriptions duplicated and factually off
- Evidence: 8+ variety pages share description 'Apple varieties and strains for hill orchards (1 listed)...' (Anna, Fuji, Gala, Honeycrisp...). Variety pages show '42 Diseases' for every variety and Anna shows 0 Pollinators despite 'Needs a pollinator'.
- Fix: Write per-variety descriptions (see CSV); remove the '(1 listed)' string; fix pollinator count or hide when 0. (effort low)
- Verify: Unique descriptions; pollinator field consistent

## [medium] Cross-page fact inconsistencies
- Evidence: About: '3 states', 'orchards at 6,000-10,000 ft' vs site bands (below 6,000 / 6,000-8,000 / above 8,000) and varieties listed at 1,000-5,000 ft. About: 'We read every message and reply within 24 hours'. Homepage meta says 'supplies' while About says 'quality supplies' but site has no shop. Hindi chemical list shows English names (Aureofungin, Flusilazole, Metiram, Copper sulphate with Mancozeb) and no Mancozeb page exists (/chemicals/mancozeb 404) though a Mancozeb mix is listed. /diseases/flyspeck is 404 but linked from pre-harvest stage pages.
- Fix: Align altitude range wording; remove 'supplies' claims or add the shop; fix 3 broken flyspeck links; add or unlink Mancozeb. (effort low)
- Verify: fact_contradictions list empty on re-crawl; 0 broken links

## [medium] Hindi quality: partial translation, English metadata on Hindi pages
- Evidence: Hindi titles and body on /hi, /hi/blog, /hi/app are proper Hindi (hi home 1,712 words vs en 874, so richer). But /hi/about meta description is English and identical to /about; Hindi chemical index leaves several names untranslated. Only 14 /hi URLs crawled; sitemap total 844 so Hindi coverage of disease/chemical/variety pages unverified. Only 4 blog posts have Hindi versions of 11 crawled.
- Fix: Translate remaining meta descriptions and chemical names; confirm Hindi detail pages exist for disease/chemical/rootstock/variety or limit hreflang to translated pages. (effort medium)
- Verify: All /hi pages have Hindi title and description; hreflang pairs resolve

## [low] Freshness signals present but dates not visible
- Evidence: Article schema has datePublished/dateModified (e.g. 2026-07-10 / 2026-11-20) but no visible byline/date text found in extracted page text on chemical pages; no author link on blog.
- Fix: Show 'Last reviewed' and author with link on articles and chemical pages. (effort low)
- Verify: Visible date and author link in rendered HTML

## [info] Strengths: original, specific, non-AI-sounding content
- Evidence: content_quality.py: about 85, captan 93, nursery blog 90; 0 filler, 0 AI patterns. Metadata templating: site_risk low, templated_ratio 0.0, 0 shared CTAs (234 canonical pages). Blog posts 1,000-2,100 words with first-hand perspective; disease/chemical pages include FRAC group, toxicity label, re-entry, tank-size dose calc, label disclaimers. Contact email present; privacy and terms pages exist.
- Fix: Keep. Blog posts below the 1,500-word floor (mite control 773, post-harvest 1,049, rootstock 1,110, HDP 1,231) are acceptable but could be expanded. (effort low)
- Verify: -

Fact contradictions:
- About 6,000-10,000 ft vs varieties at 1,000-5,000 ft and 3 altitude bands
- Anna: 'Needs a pollinator' vs 0 pollinators
- Mancozeb mix listed but /chemicals/mancozeb 404
- /diseases/flyspeck 404 linked from pre-harvest pages
- Homepage/About 'supplies' vs no shop
- Variety listing description '(1 listed)' on every variety page

Crawl covered 300/844 URLs; Hindi depth unverified. Spot-fetched: about, captan, boscalid, aureofungin, apple-scab, anna, fuji, nursery blog, hi/chemical.

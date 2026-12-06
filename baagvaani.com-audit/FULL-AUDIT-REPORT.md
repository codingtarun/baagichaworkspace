# SEO Audit: baagvaani.com

**Date:** 2026-12-06 · **Scope:** full site, English + Hindi · **Business type:** Publisher (bilingual orchard-advice reference) + mobile app · **Prepared with:** claude-seo 2.7.1, 11 specialist passes

---

## 1. Executive verdict

**SEO Health Score: 73 / 100.**

Baagvaani is technically sound and better built than most sites in its niche. It is server-rendered and fast at the server, with correct en/hi/x-default hreflang on all 844 sitemap URLs and valid JSON-LD on every template. Search engines barely know it exists, though:

- It appeared in **0 of 6** test searches, including searches for its own name.
- Common Crawl's link graph has **no record** of the domain.
- **No off-site profile** (Play Store, social, directory) points to it.

The problem is less "fix the pages" and more "become a known, trusted entity". The pages are ready to be found, but nothing outside the site vouches for them yet, and the dosing advice has no named expert behind it.

**Single biggest lever:** put a named, credentialed reviewer and source citations on the spray-schedule, chemical and disease pages, and connect the brand off-site: Search Console, Play Store, `sameAs` profiles and the first agri links. Trust is what stands between Baagvaani and the government PDFs that currently own these searches.

**Top 3 blockers**
1. **The `www` host is a full duplicate and is already being indexed.** `https://www.baagvaani.com/` returns 200 with no redirect, and a search engine returned `www.baagvaani.com/variety-strain/red-chief` as Baagvaani's result. Fix: a 301 to the bare domain.
2. **The agrochemical advice has no named reviewer, and some chemical pages are empty.** The About page says "fact-checked by agronomists" but names nobody. Aureofungin shows "-" for dose, wait period and re-entry. About 33 of 40 chemical meta descriptions are one word ("Fungicide").
3. **No entity footprint.** The Organization JSON-LD has no `sameAs`. There is no Play Store link, no social profiles and no third-party mentions, and brand searches return unrelated "Vaani" sites.

---

## 2. Coverage and data limitations

| Item | Value |
|---|---|
| Pages crawled | 300 (cap reached; **partial crawl**, so site-wide counts are lower bounds) |
| Crawl errors | 0 (one 404 found: `/diseases/flyspeck`) |
| Sitemap URLs | 844 (one urlset, 397 KB, valid) |
| URLs skipped by robots.txt | 10 (private paths, as intended) |
| Data sources used | render_page, crawl_site, sitemap_discovery, transport_check, page_checks, content_quality, metadata_template, preload_check, Playwright screenshots, WebSearch (about 30 queries in total), Common Crawl |
| **Unavailable** | Google Search Console, GA4, CrUX field data, PageSpeed Insights (no API key; the free quota returned 429), Lighthouse (Hostinger's CDN returns **403 to headless Chrome**), Moz/Bing link data, DataForSEO |
| Effect | **No measured LCP, INP or CLS.** The performance score is an estimate from headers, file sizes and code. No search volumes, no ranking positions and no backlink counts. |
| Browser sandbox | Normal (no sandbox warning) |

> **Check this first:** from this laptop, Hostinger's CDN returned **403** to the Googlebot and Bingbot user agents, while a normal Chrome user agent and OpenAI's search bot got 200. This is most likely the CDN's fake-bot protection: it checks that a "Googlebot" request really comes from Google's network, so genuine Googlebot from Google's IPs should pass. It has not been proven. Run a **Search Console → URL Inspection → Test live URL** on one disease page. If that fails, it is a Critical finding that outranks everything else in this report.

---

## 3. Weighted score breakdown

| Category | Weight | Score | Points | Takeaway |
|---|---|---|---|---|
| Technical SEO | 22% | 80 | 17.6 | Clean hreflang, canonicals, HTTPS, noindex on private pages. Held back by the `www` duplicate, `no-store` HTML, parameter URLs and one 404. |
| Content quality | 23% | 68 | 15.6 | Original, specific writing (0 filler or AI patterns). Weak on named expertise, empty chemical pages and some fact contradictions. |
| On-page SEO | 20% | 78 | 15.6 | Titles are mostly unique. About 33 chemical descriptions are one word, variety descriptions are boilerplate, and disease/blog titles are 68 characters long. |
| Schema | 10% | 68 | 6.8 | Valid JSON-LD everywhere. Deprecated HowTo on `/spray-schedule`, no `sameAs`, and the reference Articles have no image or `datePublished`. |
| Performance (estimate) | 10% | 72 | 7.2 | TTFB is 0.2–0.4 s and CSS/JS are lean. The homepage hero is a 211 KB PNG and a blog hero is a 616 KB JPEG. HTML can't be cached. |
| AI search readiness | 10% | 68 | 6.8 | `llms.txt` is present and correct, crawlers are allowed and pages are server-rendered. Authority and brand signals score 45. |
| Images | 5% | 58 | 2.9 | Alt text is missing on 13 of 25 homepage images and on all 5 spray-page images. Some heroes are PNG/JPEG, some images have no width/height, and disease pages show a placeholder image. |
| **Total** | 100% | | **72.5 → 73** | |

---

## 4. Keyword opportunities and questions

*Source: WebSearch (zero-paid-tool fallback). Search volume, difficulty and position are **unmeasured** and left blank on purpose.*

| Keyword | Cluster | Intent | Est. difficulty | Opportunity | Target |
|---|---|---|---|---|---|
| apple spray schedule himachal | Spray schedule | Informational | High (government PDFs) | High | /spray-schedule |
| apple spray schedule 2027 | Spray schedule | Informational | Medium (no 2026 version found) | High | /spray-schedule (year-stamped) |
| apple spray schedule above 8000 ft / by altitude | Spray schedule | Informational | **Low (no competitor bands by altitude)** | High | new clean URLs per band |
| सेब स्प्रे शेड्यूल हिमाचल | Hindi | Informational | Medium | High | /hi/spray-schedule |
| apple scab management himachal | Diseases | Informational | Medium-High | High | /diseases/apple-scab |
| marssonina / premature leaf fall apple | Diseases | Informational | Medium (India-specific results are thin) | High | new leaf-fall hub |
| alternaria leaf spot apple control | Diseases | Informational | Medium | Medium | /diseases/alternaria-leaf-spot |
| woolly apple aphid control | Pests | Informational | Medium | Medium | new pest page |
| apple rootstock for high density planting India | Rootstock | Commercial | Medium | High | /rootstock |
| M9 vs MM106 rootstock | Rootstock | Commercial | Medium (**only foreign extension guides rank**) | Medium-High | new comparison page |
| apple rootstock selection profitability | Rootstock | Informational | Low | Medium | existing blog post |
| low chill apple varieties (Anna, Dorsett Golden) | Varieties | Commercial | Low-Medium | High | /variety-strain |
| apple chilling hours by variety | Varieties | Informational | Medium | Medium | /variety-strain |
| royal delicious / gala strain for hill orchards | Varieties | Commercial | Medium | Medium | variety pages |
| captan waiting period apple | Chemicals | Informational | Medium | Medium-High | /chemicals/captan |
| hexaconazole dose per 200 litre apple | Chemicals | Informational | Medium | Medium-High | /chemicals/hexaconazole |
| improve apple colour without losing storage life | Fruit quality | Informational | Low-Medium | Medium | existing blog post |
| apple climate change himachal | Climate | Informational | Medium | Medium | existing blog post |
| apple orchard app India (Orchardly alternative) | Brand | Commercial | Medium | Medium | /app |
| सेब की बीमारियां और इलाज | Hindi | Informational | Not searched | Medium | /hi/diseases |
| बौना रूटस्टॉक | Hindi | Informational | Not searched | Medium | /hi/rootstock |
| apricot / plum / kiwi spray and variety | Other fruits | Informational | Low-Medium | Medium | /fruits |

Hinglish queries ("seb ka bagan spray…") returned unrelated results, so **Devanagari is the real Hindi target**.

**Grower questions** (question-mining fallback; live Google "People also ask" boxes were not visible)

| Question | Answered on site? |
|---|---|
| When should I spray apple trees in Himachal? | Partly (/spray-schedule) |
| What do I do if it rains within 12 hours of spraying? | Unknown |
| Which fungicide is best for apple scab at green tip? | Partly |
| What causes early leaf fall in apple in August? | Yes (blog) |
| Is M9 or MM106 better for Himalayan orchards? | Partly |
| How many chilling hours does Anna apple need? | No |
| How many days after spraying can I harvest? | Partly (chemical pages) |
| How do I control woolly apple aphid? | No |
| सेब में स्कैब की दवा कौन सी है? | Unknown |

---

## 5. Competitors and content gaps

| | Baagvaani | HP Horticulture eUdyan (+ YSPUHF Nauni) | Orchardly (Kashmir app) | global-agriculture / Krishak Jagat |
|---|---|---|---|---|
| Authority | No named experts, no links | Official, government | Press coverage (YourStory, FreshPlaza) | Republishes the government schedule |
| Spray schedule format | Interactive, **altitude bands**, bilingual | Yearly PDF, dose per 200 L | In-app advisories | Copied text |
| Year / freshness | No year, no visible "updated" date | Year in the title (2024, 2025) | n/a | Year in the title |
| Sources cited | "Checked against CIB&RC" | Is the source | n/a | Cites dept/Nauni |
| **Winner today** | | **eUdyan**, on trust | Orchardly, on brand searches | |

Baagvaani's own edge is the altitude bands, the per-chemical database with a tank calculator, Hindi that is richer than the English, and the app. No competitor offers any of these.

**Content gap matrix**

| Topic | Gap | Priority | Effort |
|---|---|---|---|
| Year-stamped, cited spray schedule (HTML, not a PDF) | Thin trust signals | **Critical** | Medium |
| Spray schedule per altitude band, on clean URLs | Missing page | High | Medium |
| Leaf fall / Marssonina hub (2 blog posts exist) | Missing hub | High | Medium |
| Rootstock comparison (M9 / MM106 / M793 / seedling) for Himalayan slopes | Missing comparison | High | Medium |
| Hindi spray, disease and rootstock guides (Devanagari) | Language | High | Medium |
| Dose per 200 L + waiting-period table on every chemical page | Missing data | High | Low |
| Low-chill varieties and chilling hours | Missing page | Medium | Medium |
| Pest pages (woolly aphid, mites, root borer) | Missing pages | Medium | Medium |
| Spray schedules for other fruits (apricot, plum, kiwi) | Expansion | Medium | Medium |
| App page positioned against Orchardly | Brand | Low | Low |

---

## 6. AI search, agent readiness and entity

**AI readiness 68/100** (citability 66, structure 78, multi-modal 55, authority and brand **45**, technical 90).

| Check | Status |
|---|---|
| robots.txt for AI crawlers | All allowed (one `*` group). Training opt-out is the owner's choice. |
| llms.txt | Present and accurate. Its "Notes for AI engines" section is a plain glossary, not hidden instructions. One line needs a format fix (`fixes/03-llms.txt`). |
| Server-rendered content | Yes (1,153 words without JavaScript) |
| Agent usability (homepage, disease page) | 100/100 heuristic. Lighthouse Agentic Browsing was **not run** (quota). |
| Markdown delivery, /.well-known files, WebMCP | Not present (optional, draft standards) |

**Search and entity check (WebSearch proxy, 2026-12-06, recheck 2027-01-05)**

| Query | Type | baagvaani.com appeared? | Who appeared instead |
|---|---|---|---|
| apple scab spray schedule Himachal | Use case | No | eudyan.hp.gov.in, tribuneindia, nhb.gov.in |
| best apple rootstock for high altitude Himalayan orchard | Category | No | ICAR, FAO Agris, Tribune |
| Baagvaani app | Brand | No | Unrelated "Vaani" apps; the engine suggested "Bhagwaanji" |
| baagvaani.com | Brand | No | gramvaani.org, bharatavani.in |
| apple scab control sprays … baagvaani | Use case + brand | No | eudyan, nhb |
| Baagvaani orchard advice … Play Store | Brand | No | **Orchardly (competitor)** |

*Point-in-time snapshot. Assistant answers vary by model, session and location.* A separate site-restricted search did return a Baagvaani page, under **www.** (see blocker 1).

**Off-site entity matrix:** Google Play, Wikidata, social profiles and third-party mentions were **all not found**. None were invented, and the list needs to come from you.

---

## 7. Top copy-paste fixes

Full files are in [`fixes/`](fixes/). Read [`fixes/README.md`](fixes/README.md) first.

**1. Redirect `www` to the bare domain** (in `.htaccess` at the top of `public_html`, or as a hPanel redirect)
```apache
RewriteEngine On
RewriteCond %{HTTP_HOST} ^www\.baagvaani\.com$ [NC]
RewriteRule ^ https://baagvaani.com%{REQUEST_URI} [R=301,L]
```

**2. Stop crawling filter variants** (append to robots.txt; they already canonicalise to the parent, so this only saves crawl budget)
```
Disallow: /*?band=
Disallow: /*?stage=
Disallow: /*?fruit=
Disallow: /*&stage=
```
Do this *only* after any band-specific content you want indexed has its own clean URL (see the action plan).

**3. Remove the deprecated HowTo on `/spray-schedule`** and replace it with WebPage + BreadcrumbList: `fixes/02-page-schema-spray-schedule.jsonld`.

**4. Organization entity with `@id` reuse**, so blog posts point to one publisher with a logo: `fixes/01-organization-schema.jsonld` and `fixes/02-page-schema-blogposting-publisher.jsonld`. Add `sameAs` once the profiles exist.

**5. Rewritten titles and descriptions** for boscalid, captan, aureofungin, anna, fuji, /hi/about and the apricot spray variant: `fixes/04-titles-and-descriptions.csv`. Apply the same idea to the template that generates one-word chemical descriptions.

---

## 8. Category findings

### Technical SEO (80)

**Working:**
- `http→https` is a single 301, on TLS 1.3.
- Canonicals are self-referencing.
- en/hi/x-default hreflang is reciprocal on every template checked and in the sitemap (2,532 alternates).
- `/login` and `/admin` send `X-Robots-Tag: noindex`.
- Unknown URLs return a true 404.
- CSP and HSTS are set.

| Sev | Finding | Fix |
|---|---|---|
| **High** | The `www` host returns 200 with no redirect, and a `www.` URL is already in a search index. | 301 `www` → apex (fix 1). |
| Medium | Public HTML is sent `Cache-Control: no-store` and every anonymous visitor gets a `baagicha_session` cookie. The CDN can't cache it, and the back/forward cache can't be used. | Start the session only on login/forms. Send `public, s-maxage=300, stale-while-revalidate=600` on anonymous pages. |
| Medium | 66 of 300 crawled URLs (22%) are `?band=` / `&stage=` / `?fruit=` variants (48 on the homepage alone). They canonicalise correctly and are absent from the sitemap, but they waste crawl budget. | Disallow them (fix 2) or switch the selectors to JS/POST. |
| Medium | `/diseases/flyspeck` is a 404, linked from the homepage pre-harvest stage view in all three bands. | Add the disease, or fix the stage data. |
| Low | HSTS has no `includeSubDomains`/`preload`. Two CSP headers are sent. There is no Permissions-Policy, and `X-Powered-By: PHP/8.5.13` is exposed. | Fix headers. Add `includeSubDomains` only once `test.` etc. are all HTTPS. |
| Low | IndexNow is not implemented. | Optional (Bing/Yandex). |
| Info | The "2010-12-21 publication date" the tool reported is an extraction artefact from the "21 Dec – 10 Mar" dormancy text. | None. |

### Content quality (68)
**Working:** copy is specific and original (content_quality.py scored 85–93 with 0 filler patterns). Blog posts run 1,000–2,100 words with first-hand perspective. Chemical pages show FRAC group, toxicity label, re-entry time and a tank calculator. Hindi core pages are real Hindi, and the Hindi homepage has 1,712 words against 874 in English.

| Sev | Finding | Fix |
|---|---|---|
| **High** | Dosing advice (YMYL-adjacent) has no named reviewer. About says "fact-checked by agronomists" with no names. The only people named are a software engineer and a regenerative farmer. | Name the reviewer(s) and their credentials. Add a visible "Reviewed by … · Last reviewed …" line and source links (HP Horticulture / YSPUHF schedule, CIB&RC label). |
| **High** | Some chemical pages are empty: Aureofungin shows "-" for dose, wait and re-entry. Boscalid has no dose. Titles promise "dose". | Fill the data, or drop "dose" from titles where it's unknown. Consider `noindex` until filled. |
| Medium | 15 pages are under 300 words (blog tags/categories). The apricot spray variant's title says "Apple". | `noindex` thin tag pages. Make the spray title follow the selected fruit. |
| Medium | Fact contradictions: About says "6,000–10,000 ft" but the site uses three bands and lists Anna at 1,000–5,000 ft. The homepage/About say "supplies" but there's no shop. Anna says "Needs a pollinator" but lists 0. | Align the copy. |
| Medium | `/hi/about` uses the English meta description. Only 4 of 11 crawled blog posts have Hindi versions. | Translate. |
| Low | Reference pages have no visible byline or updated date. | Show "Updated <date>". |

### On-page SEO (78)

| Sev | Finding | Fix |
|---|---|---|
| Medium | About 33 of 40 chemical meta descriptions are one word. 8+ variety pages share one boilerplate description containing "(1 listed)". | Template descriptions from real fields: target diseases, dose, waiting period. |
| Medium | Disease and blog titles are about 68 characters and get truncated. `/rootstock` has a 22-character title. | Shorten to ≤ 60 characters. Expand the rootstock title. |
| Low | Duplicate H1 on `/about` and `/hi/about`. | Translate the Hindi H1. |

### Schema (68)

| Sev | Finding | Fix |
|---|---|---|
| **High** | `/spray-schedule` emits **HowTo**, which Google deprecated, and 9 of its 15 steps have empty `text`. | Replace it (fix 3). |
| Medium | The Hindi blog post has `wordCount: 33` and an empty `keywords`. | Compute from the Hindi body. |
| Medium | The blog publisher is a bare Organization with no logo, and its name differs on Hindi pages. | Reference it by `@id` (fix 4). |
| Medium | Organization has no `sameAs`. | After the off-site profiles exist. |
| Low | Disease, chemical, rootstock and variety Articles have no `image` or `datePublished`, and their author is the Organization. | Add them once reviewers are named. |
| Info | No FAQPage. **Do not add one for Google**: FAQ rich results are retired. BreadcrumbList is correct everywhere. MobileApplication is present on `/app`. | n/a |

### Performance (72, estimated; no lab or field numbers)
**Working:** TTFB is 0.20–0.41 s. There is one 32 KB stylesheet and a 2.7 KB module, and brotli is on.

| Sev | Finding | Fix |
|---|---|---|
| **High** | The homepage and `/hi` hero (`hero-main.png`) is a 211 KB PNG with no WebP and no preload. It is the likely LCP element. | WebP/AVIF + `<link rel="preload" as="image" fetchpriority="high">`. |
| **High** | A blog hero is a 616 KB JPEG, and the original upload is the largest `srcset` candidate. | WebP variants (the photo pipeline already exists for fruits). Cap at 1200 px. |
| High | HTML can't be cached at the CDN (see Technical). | As above. |
| Medium | Disease and rootstock pages load `placeholder-large.webp` eagerly. Fonts aren't preloaded, and the icon font uses `font-display:block`. | Skip the placeholder or make it tiny. Use `font-display: swap` + preload. |
| Low | `ga.js` is synchronous. Static assets are cached for 7 days and are not `immutable`. | `defer`. Use a 1-year immutable cache for versioned files. |

### Images (58)
- 13 of 25 homepage images and all 5 spray-page images have no `alt`.
- 1 of 25 homepage images and 4 blog images have no width/height (a CLS risk).
- Heroes are PNG/JPEG, as listed above.
- On mobile disease pages, a blank leaf-icon placeholder fills the first screen.

### AI search: see section 6.

### Supplementary
- **Backlinks:** not in Common Crawl's Sep–Nov 2026 graph, and no link data source was available. The domain has an *insufficient-data* health rating, not a score. Connect Search Console and Bing Webmaster Tools to see real links.
- **Search experience (≈59/100):** the page types match what Google shows. The gaps are trust, freshness and depth. Persona fit: progressive orchardist 63, grower on a phone 61, **agri-input dealer 48** (dealers need dose per 200 L, trade names and a buy path). Rootstock searches return only foreign guides, which is the clearest unclaimed opportunity.
- **Visual/mobile:** the first screen is clear ("Know what your orchard needs this week", with three task tiles). There is no horizontal overflow at 375 px and no pop-ups. On desktop, 11–22 links per page are under 24 px tall (nav at 21 px, breadcrumbs at 19 px). Check that the "हिं" toggle has an `aria-label`. Screenshots are in [`screenshots/`](screenshots/).
- **Sitemap:** healthy. 38 of 38 sampled URLs return 200 and are self-canonical, and every URL has hreflang. `/weather`, `/privacy` and `/terms` are missing. 60% of `lastmod` values are the bulk date 2026-11-06, and 36 hub URLs have no `lastmod`.

---

Specialist detail is in [`findings/`](findings/). The prioritised plan is in [`ACTION-PLAN.md`](ACTION-PLAN.md).

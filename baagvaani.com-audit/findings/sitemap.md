# Sitemap findings: baagvaani.com

Single sitemap.xml, 844 URLs, 397 KB, valid.

## Passed
- XML valid, robots.txt-declared, 844 unique URLs, 0 duplicates, 0 invalid locs, no priority/changefreq
- 38 sampled URLs across all sections and /hi: all 200, no redirects, self-canonical, meta robots 'index, follow', no X-Robots-Tag
- hreflang en/hi/x-default via xhtml:link on all 844 URLs, reciprocal
- No robots.txt-disallowed or noindex URLs listed (disallows are admin/login/cart/checkout etc.)
- No parameter URLs in sitemap

## Findings

### S1 [Medium] Sitemap omits /weather, /privacy, /terms (and /hi equivalents)
- Evidence: Crawled 200 pages not in sitemap.xml: /weather, /privacy, /terms; also blog categories business-market and variety-rootstock, 15 blog tag pages (thin, correctly excluded).
- Recommendation: Add /weather and /hi/weather (public utility page, link magnet). Legal pages optional. Add the two missing blog categories only if they have posts and unique content.
- Effort: S
- Verify: grep sitemap.xml for /weather

### S2 [Medium] 60% of lastmod values are the same bulk date (2026-11-06) and 36 URLs have no lastmod
- Evidence: Dates: 2026-11-06 on 42/46 diseases, 107/134 rootstock, 92/169 variety pages; hubs, category pages and index pages (36 URLs) have none. Range 2026-11-06 to 2026-12-04.
- Recommendation: Drive lastmod from each record's updated_at (content change only, not deploy or import time). Give hub/category pages lastmod = newest child date.
- Effort: M
- Verify: lastmod_identical_share falls well below 0.6; lastmod_count == url_count

### S3 [Low] Blog posts are English-only content but listed with /hi alternates; verify the /hi posts are translated
- Evidence: 15 blog URLs each in en and hi with reciprocal hreflang. Duplicate H1 evidence on /about vs /hi/about suggests some /hi pages share English text.
- Recommendation: Confirm /hi pages are genuinely Hindi; if a page is untranslated, drop the hi alternate and the /hi URL from the sitemap.
- Effort: S
- Verify: Spot-check 10 /hi URLs for Hindi body text

### S4 [Low] Single 844-URL file; splitting is optional
- Evidence: 397 KB, well under 50k URLs / 50 MB limits. 296 image:image tags present.
- Recommendation: No split needed. Optional sitemap index with per-section children (rootstock, variety-strain, diseases, chemicals, blog, core) to read per-section indexation in Search Console.
- Effort: S
- Verify: Submit index; check per-child coverage in GSC

### S5 [Info] Broken internal link target is not in sitemap (good), but still 404
- Evidence: /diseases/flyspeck returns 404 and is linked from /?band=...&stage=apple-pre-harvest pages; sitemap has 0 flyspeck entries.
- Recommendation: Fix the link or create the disease page; if created, add it to the sitemap.
- Effort: S
- Verify: curl -I /diseases/flyspeck returns 200 or links removed

### S6 [Info] Parameter URLs correctly excluded; 66 parameter URLs crawled (spray-schedule?band=, ?fruit=, home ?band=&stage=)
- Evidence: 0 loc entries contain '?'. Duplicate titles/H1s across the parameter variants (crawl summary).
- Recommendation: Keep excluded. Ensure parameter pages canonical to the clean URL (checked only for sitemap URLs here).
- Effort: S
- Verify: Fetch a ?band= URL and check its canonical

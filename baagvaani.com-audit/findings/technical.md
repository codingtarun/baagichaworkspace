# Technical SEO findings: baagvaani.com

Technical score: 82/100. On-Page score: 84/100.

## [Medium] Parameter URLs crawlable, 66 of 300 crawled pages
- Evidence: Homepage ?band=&stage= and /spray-schedule?band=|?fruit= return 200 with canonical to parent and index,follow. Duplicate titles/H1s in crawl. Not in sitemap (844 URLs, 1 contains '?' char only incidentally).
- Recommendation: Canonicals handle indexing, but crawl budget is wasted and homepage-variant pages carry the flyspeck 404 link. Disallow /*?band= /*?stage= /*?fruit= in robots.txt or make the selectors POST/JS-only; keep canonical.
- Effort: S | Verify: curl param URL; check robots rule; crawl-summary pages with '?' = 0

## [Medium] Broken link to /diseases/flyspeck (404)
- Evidence: Only linked from ?band=*&stage=apple-pre-harvest homepage variants (3 sources: below_6000, 6000_8000, above_8000); /diseases/flyspeck returns 404.
- Recommendation: Create the flyspeck disease page or fix the stage data link; add a 404 check to the deploy script.
- Effort: S | Verify: curl -I /diseases/flyspeck = 200

## [High] www host does not redirect to apex
- Evidence: https://www.baagvaani.com/ returns 200 with no redirect (transport_check www-not-consolidated). Canonicals mitigate but the host is duplicated.
- Recommendation: 301 www -> https://baagvaani.com on the Hostinger/htaccess level.
- Effort: S | Verify: curl -sI https://www.baagvaani.com/ -> 301

## [Medium] Cache-Control no-store on public HTML, plus session cookie on every page
- Evidence: Cache-Control: no-store, no-cache, must-revalidate; Expires 1981; Set-Cookie baagicha_session on homepage; x-hcdn-cache-status DYNAMIC. Server time 0.28s upstream.
- Recommendation: Send a session cookie and no-store only on logged-in/private routes. For anonymous HTML use Cache-Control: public, max-age=300, s-maxage=3600 so hcdn caches; improves TTFB/LCP.
- Effort: M | Verify: curl -sI / shows cacheable, no Set-Cookie for anonymous

## [Low] HSTS missing includeSubDomains/preload
- Evidence: Strict-Transport-Security: max-age=31536000. Transport check also reports multiple CSP policies (only first graded) and no Permissions-Policy.
- Recommendation: Add includeSubDomains; preload only after confirming all subdomains (e.g. test.) are HTTPS. Merge CSP into one header; add Permissions-Policy. Also remove X-Powered-By: PHP/8.5.13.
- Effort: S | Verify: transport_check.py findings

## [Medium] Title length issues on templates
- Evidence: Disease page and blog post titles 68 chars (truncated in SERP); /rootstock title 22 chars ('Rootstocks — Baagvaani') and description 58 chars.
- Recommendation: Shorten the disease/blog title pattern (drop suffix when over 60); expand listing titles/descriptions with keyword context.
- Effort: S | Verify: page_checks title-too-long/short = 0

## [Medium] Duplicate meta descriptions on variety-strain and similar pages
- Evidence: crawl-summary: variety-strain/anna, dorsett-golden, fuji... share one generic listing description.
- Recommendation: Generate unique descriptions per entity (variety traits, altitude, chilling hours).
- Effort: M | Verify: crawl duplicate_descriptions empty

## [Low] Thin blog category/tag pages
- Evidence: blog/category/* and blog/tag/* under 300 words.
- Recommendation: Add intro text or noindex low-count tags; keep out of the sitemap if noindexed.
- Effort: S | Verify: thin_pages_under_300w

## [Low] Images without dimensions
- Evidence: Homepage 1/25 (home-orchard-grower-large.webp), blog post 3/11 lack width/height: CLS risk.
- Recommendation: Add width/height attributes to all content images.
- Effort: S | Verify: page_checks images-missing-dimensions

## [Info] publication_date 2010-12-21 is an extraction artifact
- Evidence: No datePublished in homepage HTML (0 matches, no '2010' string). The extractor parsed the text '21 Dec - 10 Mar' (dormancy stage dates).
- Recommendation: No site fix needed; optionally add datePublished/dateModified to Article JSON-LD (disease pages have Article).
- Effort: S | Verify: n/a

## [Low] IndexNow not implemented
- Evidence: /indexnow.txt 404; no key file found. Google ignores IndexNow, benefit is Bing/Yandex/Naver.
- Recommendation: Optional: add key file and ping on publish via existing cron-run.php.
- Effort: M | Verify: key file 200

## [Info] Hreflang, canonicals, robots and noindex are correct
- Evidence: en/hi/x-default reciprocal on home, disease, chemical, blog, rootstock, /hi pages; self canonicals; sitemap has 844 URLs with 2532 xhtml:link alternates; /login and /admin send X-Robots-Tag noindex,nofollow; http->https single 301; TLS 1.3, cert valid 67 days (Let's Encrypt, renew auto); viewport set; SSR HTML; JSON-LD Article/BreadcrumbList/WebSite/Organization valid. Home hreflang hi = /hi (no slash) consistent.
- Recommendation: Keep. Note: crawl truncated at 300/844 pages, so unverified for remaining 544.
- Effort: - | Verify: -

## [Info] Sitemap valid; crawl budget fine overall
- Evidence: sitemap.xml 200 valid urlset declared in robots.txt; common fallbacks 404 as expected.
- Recommendation: None.
- Effort: - | Verify: -


# Action plan: baagvaani.com

Audit date 2026-12-06 · Health score 73 · Recheck on **2027-01-05**

Surfaces: **Code** = `baagicha_php/` (edit `baagicha_php/public`, never `public_html/`). **Hosting** = hPanel or `.htaccess`. **Off-site** = accounts outside the site.

---

## Step 0: Confirm Google can actually fetch the site (15 minutes, do first)

| | |
|---|---|
| Why | Hostinger's CDN returned 403 to the Googlebot and Bingbot user agents from a laptop. This is probably fake-bot protection, but it isn't proven. |
| Do | Search Console → URL Inspection → *Test live URL* on `https://baagvaani.com/diseases/apple-scab`. Do the same in Bing Webmaster Tools. If Search Console isn't set up yet, verify the domain property now. It also unlocks indexing, query and link data for every later step. |
| Verify / falsify | The live test shows "URL is available to Google" with a rendered screenshot. If it shows a 403, **stop and fix the CDN bot setting with Hostinger** before anything else. |
| Leading indicator | Search Console → Settings → Crawl stats shows 200 responses and no 403s. |

---

## Quick wins (days 1–7)

| # | Task | Priority | Surface | Effort | Unblocks / depends on | Verify / falsify | Leading indicator |
|---|---|---|---|---|---|---|---|
| 1 | 301 `www.baagvaani.com` → `baagvaani.com` (`fixes/README.md`) | High | Hosting | Low | Consolidates signals for everything below | `curl -sI https://www.baagvaani.com/` returns 301 with `Location: https://baagvaani.com/` | `www` URLs drop out of the Search Console Pages report |
| 2 | Replace HowTo on `/spray-schedule` with WebPage (`fixes/02-page-schema-spray-schedule.jsonld`) | High | Code | Low | n/a | Rich Results Test shows no HowTo and no errors | Search Console Enhancements shows no HowTo warnings |
| 3 | Fix `/diseases/flyspeck`: add the disease, or remove it from the pre-harvest stage data | Medium | Code | Low | n/a | The crawl shows 0 broken internal links | Search Console "Not found (404)" count |
| 4 | Fill or hide the empty chemical data (Aureofungin, Boscalid); stop titles promising "dose" when there isn't one | High | Code / data | Low | Feeds #9 | No chemical page shows "-" for dose | n/a |
| 5 | Generate chemical and variety meta descriptions from real fields; apply `fixes/04-titles-and-descriptions.csv`; make the spray-schedule title follow `?fruit=` | Medium | Code | Low | n/a | The crawl shows 0 one-word descriptions and 0 "(1 listed)" | CTR in Search Console (after 4 weeks) |
| 6 | Add `alt` to the homepage and spray-page images; add width/height to blog images | Medium | Code | Low | n/a | `images_missing_alt` = 0 on those pages | n/a |
| 7 | Convert `hero-main.png` and blog heroes to WebP and preload the LCP image | High | Code | Low | n/a | Homepage hero under 80 KB, and PSI LCP element is the preloaded hero | PSI mobile LCP |
| 8 | Fix copy contradictions: "6,000–10,000 ft", "supplies" with no shop, Anna's pollinator; English meta on `/hi/about` | Medium | Code | Low | n/a | Read-through | n/a |
| 9 | Apply the corrected `fixes/03-llms.txt`; add `/weather` (+ `/hi/weather`) to the sitemap | Low | Code | Low | n/a | Sitemap includes `/weather` | n/a |

## Strategic investments (weeks 2–8)

| # | Task | Priority | Surface | Effort | Unblocks / depends on | Verify / falsify | Leading indicator |
|---|---|---|---|---|---|---|---|
| 10 | **Named expert review.** Get an agronomist or horticulturist (e.g. a YSPUHF graduate or KVK scientist) to review the spray schedule and chemical pages. Show "Reviewed by <name>, <credential> · <date>" plus source links (HP Horticulture/YSPUHF schedule, CIB&RC label) on those pages. Add a reviewer section to About. | **Critical for growth** | Code + off-site | Medium | Depends on #4. Unblocks #11 and #13. | A reviewer name and date are visible on every chemical and disease page; Article JSON-LD has `reviewedBy`/author Person | Impressions for "spray schedule" queries in Search Console |
| 11 | **Year-stamped spray schedule.** "Apple spray schedule 2027: Himachal, by altitude". Publish when HPDH/Nauni releases theirs, cite it, and show your altitude bands. | High | Code | Medium | Depends on #10 | Title contains the year, and a source link is visible | Position for "apple spray schedule 2027" |
| 12 | **Clean URLs for altitude bands** (e.g. `/spray-schedule/above-8000-ft`) with their own titles and intro text, linked from `/spray-schedule`. Then add the robots.txt `Disallow` for the leftover `?band=`/`?stage=`/`?fruit=` parameters. | High | Code | Medium | After #11 | Each band URL is self-canonical, in the sitemap, with a unique title | Impressions for "… above 8000 ft" |
| 13 | **Entity footprint:** Play Store listing (or a clear APK page), plus a few real profiles (YouTube or Instagram for orchard videos, Facebook page). Add them to Organization `sameAs` (`fixes/01-organization-schema.jsonld`) and the footer. Copy is in `fixes/05-copy-and-offsite.md`. | High | Off-site + code | Medium | Unblocks #16 | The brand query "baagvaani" returns the site first | Branded impressions in Search Console |
| 14 | **Make public pages cacheable:** start the session only on login/forms; send `public, s-maxage=300, stale-while-revalidate=600` on anonymous HTML | Medium | Code | Medium | n/a | `curl -sI` on a disease page shows no `Set-Cookie` and a public cache header; `x-hcdn-cache-status` is HIT on the second request | TTFB in PSI/CrUX |
| 15 | **Content hubs:** leaf-fall/Marssonina hub (link the 2 blog posts); rootstock comparison M9 vs MM106 vs M793 vs seedling for Himalayan slopes; dose per 200 L + waiting-period table on every chemical page; pest pages (woolly aphid, mites); low-chill varieties | High | Code / content | High | Strongest after #10 | Pages live with internal links from hubs | New queries appearing in Search Console |
| 16 | **First links:** YSPUHF/KVK or department mentions, grower associations, agri news (Krishak Jagat, Tribune Himachal) on the altitude-band angle, app directories | High | Off-site | High | After #13 | Search Console Links shows referring domains > 0 | Referring-domain count |
| 17 | **Hindi depth:** translate the remaining 7 blog posts; make sure Hindi spray, disease and rootstock pages use Devanagari terms growers search for | Medium | Content | Medium | n/a | Each English post has a `/hi` pair | Impressions on `/hi/` URLs |
| 18 | Headers: one CSP, Permissions-Policy, hide `X-Powered-By`, HSTS `includeSubDomains` once all subdomains are HTTPS; `noindex` thin blog tag pages; `lastmod` from real `updated_at` | Low | Code / hosting | Low | n/a | securityheaders.com grade | n/a |

Not recommended:
- Adding **FAQPage** or **HowTo** markup. Two specialists suggested it. FAQ rich results are retired and HowTo is deprecated. Write questions and answers as plain on-page text instead.
- Indexing the current `?band=` URLs. Give bands clean URLs instead (#12).

---

## 30-day recheck protocol: **2027-01-05**

1. **Fetch:** URL Inspection live test on `/`, `/diseases/apple-scab` and `/hi/spray-schedule` all succeed. `curl -sI https://www.baagvaani.com/` returns 301.
2. **Indexing:** the Search Console Pages report shows the indexed count rising toward 844. No `www` or parameter URLs are indexed.
3. **Assistant and search queries:** re-run these six and record whether baagvaani.com appears.
   - apple scab spray schedule Himachal
   - best apple rootstock for high altitude Himalayan orchard
   - Baagvaani app
   - baagvaani.com
   - apple scab control sprays Himachal green tip captan
   - Baagvaani orchard advice Himalayan growers Play Store

   **Success:** both brand queries return the site.
4. **Schema:** the Rich Results Test on `/spray-schedule`, a blog post and `/` shows 0 errors and no HowTo.
5. **Performance:** PSI mobile on `/` and a disease page (add a Google API key so the audit tool can run it). **Target:** LCP < 2.5 s, CLS < 0.1, INP < 200 ms.
6. **Re-crawl:** `/seo audit https://baagvaani.com`. **Target:** 0 broken links, 0 one-word descriptions, health score ≥ 80.

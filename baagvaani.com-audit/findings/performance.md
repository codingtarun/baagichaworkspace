# Performance / Core Web Vitals: baagvaani.com (2026-12-06)

**Method and limits.** No PSI/CrUX key, so there is **no field data** (LCP/INP/CLS pass/fail is not determined). `lcp_subparts.py` is CrUX-only, so it was not usable. Local Lighthouse 13.5.0 returned HTTP 403 (ERRORED_DOCUMENT_REQUEST) for HeadlessChrome, so there is no lab LCP/CLS/INP number. Evidence below is HTML/header/asset inspection (curl, br) plus `preload_check.py` and `render_page.py`. All timings are single-run lab, from one location. The scores are heuristic estimates, not Lighthouse scores.

## Scores (estimated, lab/static inspection)
- Performance: **72/100**
- Images: **58/100**

## Measured
| Page | TTFB (curl) | HTML (decoded) | Eager/LCP candidate |
|---|---|---|---|
| / | 0.41s | 74 KB | `/images/hero-main.png` 1200x675, **211 KB PNG**, fetchpriority=high, no `<link rel=preload>` |
| /diseases/alternaria-leaf-spot | 0.20s | 67 KB | eager `placeholder-large.webp` (1.6 KB; no real photo) |
| /rootstock/actinidia-arguta | 0.23s | 56 KB | eager `placeholder-large.webp` |
| /blog/post/diversification-... | 0.28s | 54 KB | eager hero **616 KB JPEG** (1600w original) |
| /hi/ | 0.39s | 85 KB | same PNG hero as home |

- Brotli on HTML and CSS/JS. HTTP/1.1 on curl; alt-svc h3 advertised.
- Render-blocking: one stylesheet, `/build/app.css` (32 KB br), plus a `type=module` app.js (2.7 KB, deferred by nature) and a sync `/js/ga.js` (347 B, classic script without defer, in the head or body). GTM is async. These are lean.
- Fonts: Poppins woff2 (latin and devanagari, 400/500/600) with `font-display:swap`, but **no preload**. Icon font `site-icons.woff2` uses `font-display:block` (invisible icons until loaded).
- Static caching: `max-age=604800` (7 days) on all assets, versioned `?v=` query strings. Not `immutable`, and only 7 days. Several assets show `x-hcdn-cache-status: MISS` on first request, which is normal.
- HTML: `Cache-Control: no-store`, DYNAMIC, and a `Set-Cookie: baagicha_session` on public pages. This blocks CDN caching and bfcache.

## Findings
| # | Sev | Finding | Evidence | Recommendation | Effort | Verify |
|---|---|---|---|---|---|---|
| 1 | High | Homepage/Hindi LCP image is a 211 KB PNG, not preloaded | `/images/hero-main.png`; `/images/hero-main.webp` is 404 | Serve AVIF/WebP at 480/800/1200 via srcset (target <60 KB mobile). Add `<link rel=preload as=image fetchpriority=high imagesrcset ...>` | S | Re-measure LCP on PSI/CrUX; hero bytes <60 KB |
| 2 | High | Blog post hero is 616 KB JPEG; the srcset top candidate is the original upload | `/uploads/media/112/...jpg` 616,120 B | Generate WebP/AVIF 800/1200 conversions; cap the original at 1200w; make `sizes` truthful | S | Hero <120 KB on mobile |
| 3 | High | `Cache-Control: no-store` plus a session cookie on public HTML | headers on `/`; `preload_check` flags bfcache ineligible (score 50) | Use `public, max-age=0, s-maxage=300, stale-while-revalidate` for anonymous GETs; only start sessions on login/forms | M | `x-hcdn-cache-status: HIT`; bfcache eligible in DevTools |
| 4 | Medium | Disease/rootstock pages ship the eager placeholder as the main image | `placeholder-large.webp` with `loading=eager`, width 1200 | Real photos where available. Otherwise do not render a blurred placeholder as the "main" image; make LCP the text or a small ink hero. Keep width/height | M | Check the LCP element in DevTools |
| 5 | Medium | Home page is 74 KB HTML (85 KB on /hi/) and 26 img tags | home HTML | Acceptable. Trim the slide and grid markup if DOM >1,500 nodes (not measured) | S | DOM node count in Lighthouse |
| 6 | Medium | Fonts not preloaded; icon font `font-display:block` | app.css @font-face | Preload latin-400 and 600 woff2 (crossorigin). Use `swap`/`optional` on the icon font, or inline SVG. Drop the unused .woff fallbacks and unused weights | S | Font request starts in the first 100 ms of the waterfall |
| 7 | Medium | Blog body images lack width/height (4 lazy imgs; others OK) | blog HTML | Add dimensions or `aspect-ratio` to avoid CLS | S | Lab CLS <0.1 |
| 8 | Low | No Speculation Rules | `preload_check` | Add prefetch/prerender with `moderate` eagerness for internal links | S | Chrome DevTools Application, Speculative loads |
| 9 | Low | Static cache is 7 days, not `immutable` | asset headers | `max-age=31536000, immutable` for `?v=` versioned build/images | S | Header check |
| 10 | Low | `ga.js` is a sync classic script | HTML | Add `defer` (or merge into app.js) | S | Waterfall shows no parser block |
| 11 | Info | TTFB 0.20-0.41s lab, upstream ~0.2-0.28s | curl | Good (<0.8s). Home and /hi/ run slightly slower, so cache per finding 3 | | |
| 12 | Info | INP: only 2.7 KB module JS plus GTM, so risk looks low. This is unmeasured (no field data) | n/a | Check the CrUX INP once the site has traffic | | |

## Environment note
`render_page.py` ran without a sandbox warning. Lighthouse HTTP 403 for headless Chrome suggests hcdn bot filtering. Test via PSI or a real browser DevTools trace to get true LCP/CLS numbers.

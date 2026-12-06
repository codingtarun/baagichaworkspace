# Schema audit: baagvaani.com (2026-12-06)

Score: 68/100. JSON-LD throughout, valid syntax, https context, absolute URLs, ISO dates, Hindi pages use hi-IN.

## Detected per template
| Template | Types | Notes |
|---|---|---|
| Home / hi home | WebSite, Organization | WebSite lacks SearchAction (fine, no site search verified); Org lacks sameAs |
| /about, /hi/about | AboutPage, Organization, BreadcrumbList | OK |
| /app, /hi/app | MobileApplication, BreadcrumbList | No publisher/offers/rating; no Play Store link found |
| Blog post (en/hi) | BlogPosting, BreadcrumbList | Good: author Person, dates, image, hi-IN. Issues below |
| diseases/chemicals/rootstock/variety-strain detail | Article, BreadcrumbList | No datePublished, no image, author=Organization, no publisher |
| /fruits/apple | BreadcrumbList only | OK, optional CollectionPage |
| /spray-schedule | HowTo, BreadcrumbList | PROBLEM (below) |
| /weather, list pages, privacy/terms | none / BreadcrumbList | /weather has no schema (low value) |

## Issues
1. High: /spray-schedule emits HowTo (deprecated, rich results removed Sept 2023) and 9 of 15 HowToStep entries have empty `text` (invalid/thin). Remove; replace with WebPage (fixes/02-page-schema-spray-schedule.jsonld). Same HTML duplicated for ?band=/?fruit= variants.
2. Medium: Hindi blog post wordCount=33 for a full post (wrong value, likely counting the wrong field). Fix the calculation or drop wordCount. Also empty `"keywords":""` on Hindi post; omit when empty.
3. Medium: BlogPosting/Article `publisher` is a bare Organization with no logo and a different name on hi (बागवाणी vs Baagvaani). Reference the Organization by @id (has logo).
4. Medium: Organization has no `sameAs`; none found on the site (no social links in homepage footer). Not invented, see TO CONFIRM.
5. Low: Entity pages (Article) lack image and datePublished; variety-strain "Anna" description is a generic listing blurb ("1 listed"), not entity-specific. Article on reference pages could be left as is; datePublished only if real creation date stored.
6. Low: WebSite on en home only "en-IN"; site is bilingual. Add array or per-language entries (see fix 01). hi pages' Organization is English-only; add knowsLanguage.
7. Low: Blog post author Person lacks url/sameAs; link to an author/about page.
8. Info: no FAQPage found (good). No HowTo recommended.
9. Info: BreadcrumbList present on essentially all templates with correct absolute URLs; final item has no `item` (allowed).
10. Info: Rendered with raw fetch; JSON-LD is server-side, no SPA issue.

## Missing opportunities
- MobileApplication: add publisher, and offers/aggregateRating/downloadUrl only once verified.
- Chemical pages: could use Product only if brand/price verified; not recommended without data.
- Hindi/English alternates are hreflang concern, not schema.

## TO CONFIRM (not emitted)
- Organization sameAs (Facebook, Instagram, YouTube, Play Store URL)
- Founder/founding date, phone/contact point, physical address
- App: Play Store URL, price (free?), rating, review count, download count, version, screenshots
- Author bio, jobTitle, sameAs for Tarun Chauhan
- Entity page datePublished values

## Fix files
fixes/01-organization-schema.jsonld, 02-page-schema-spray-schedule.jsonld, 02-page-schema-blogposting-publisher.jsonld, 02-page-schema-app.jsonld, 02-page-schema-entity-article.jsonld

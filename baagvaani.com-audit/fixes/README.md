# Fix kit: baagvaani.com (2026-12-06)

Make the changes in `baagicha_php/public` (or in the PHP templates that output these tags), never in `public_html/`. Then commit and run `bash bin/deploy.sh`.

| File | What | Where it goes | Ready? |
|---|---|---|---|
| `01-organization-schema.jsonld` | Organization + WebSite `@graph` with `@id`s, logo, bilingual names | Homepage `<head>` (replaces the two current blocks) | Yes, but `sameAs` is left out until the profiles exist |
| `02-page-schema-spray-schedule.jsonld` | WebPage instead of the deprecated HowTo | `/spray-schedule` and `/hi/spray-schedule` (`inLanguage: hi-IN`) | Yes |
| `02-page-schema-blogposting-publisher.jsonld` | BlogPosting publisher as an `@id` reference | Blog post template | Yes |
| `02-page-schema-app.jsonld` | MobileApplication for `/app` | `/app` template | No. Price, rating and download count are left out (TO CONFIRM) |
| `02-page-schema-entity-article.jsonld` | Article pattern for disease, chemical, rootstock and variety pages | Those templates | Partly. Add the reviewer Person once named |
| `03-llms.txt` | Your existing llms.txt with the Hindi line turned into a `[name](url)` link | `/llms.txt` | Yes |
| `04-titles-and-descriptions.csv` | 7 rewritten titles and descriptions, using facts from the pages only | Content data / templates | Yes. Also fix the generating template |
| `05-copy-and-offsite.md` | About-page trust copy and off-site profile bio | About page, Play Store, social profiles | Draft |

## `www` → apex redirect

Pick one of these, not both:

- **hPanel:** Domains → Redirects → `www.baagvaani.com` → `https://baagvaani.com`, 301.
- **`.htaccess`** at the top of the web root:

```apache
RewriteEngine On
RewriteCond %{HTTP_HOST} ^www\.baagvaani\.com$ [NC]
RewriteRule ^ https://baagvaani.com%{REQUEST_URI} [R=301,L]
```

Verify with `curl -sI https://www.baagvaani.com/diseases/apple-scab`, which should return `301` and `location: https://baagvaani.com/diseases/apple-scab`.

## robots.txt addition (only after band pages get clean URLs, step 12 of the action plan)

```
Disallow: /*?band=
Disallow: /*?stage=
Disallow: /*?fruit=
Disallow: /*&stage=
```
Keep the existing rules. These patterns also match `/hi/…?band=`.

## Verification commands

- Schema: <https://search.google.com/test/rich-results> on `/`, `/spray-schedule` and a blog post
- Live fetch: Search Console → URL Inspection → Test live URL
- Headers: `curl -sI https://baagvaani.com/diseases/apple-scab`

## TO CONFIRM (not put into any live markup)

- Organization `sameAs` URLs (Play Store, YouTube, Instagram, Facebook, LinkedIn…)
- Founder details for a Person entity (Tarun Chauhan, Pranav): role, bio, profile links
- Founding date, postal address, phone (only if you want them public)
- Play Store URL, app price, rating, review count, download count, version
- Name and credential of the agronomist reviewer for dosing content
- Real `datePublished` for the reference pages (disease, chemical, rootstock, variety)
- Whether the site actually sells "supplies". The copy says so, but there is no shop

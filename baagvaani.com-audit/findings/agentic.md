# Agent readiness: baagvaani.com (checked 2026-12-06)

## Lighthouse Agentic Browsing
Not run: PSI returned HTTP 429 (daily quota, no API key) for mobile and desktop. No X/N reported. Fix: configure a Google API key (/seo google setup) and re-run.

## Agent-UX heuristic (separate from Lighthouse), status complete
- Homepage: 100/100 (1032 a11y nodes, 72 interactive, 0 unnamed, 0 div-onclick widgets)
- /diseases/san-jose-scale: 100/100 (767 nodes, 53 interactive, 0 unnamed)
- Note: 8 inputs without aria attributes on both pages (labels present; low risk).

## Access policy (robots.txt, single * group)
- Training crawlers: allowed (no named groups; * allows all but private paths)
- Search crawlers: allowed
- User-triggered agents: allowed (Claude-User honours robots; ChatGPT-User/Perplexity-User/Google-Agent may ignore it)
- Private paths disallowed: /admin, /login, /cart, /checkout etc. Sitemap declared.
- Content-Signal: absent (draft/proposal, checked 2026-09-23; Google does not act on it). Optional.

## Findings
- P0 none. Server-rendered (1153 words without JS), robots.txt 200, true 404s.
- P1 pass: llms.txt present (200, 2162 bytes, Lighthouse rules pass). Format hygiene only: line 21 Hindi item is not a [name](url) link; "Notes for AI engines" H2 holds non-link bullets. Tidied copy: fixes/03-llms.txt (only facts already in the live file).
- P2 opportunity: no WebMCP (0 registerTool, no navigator.modelContext). 3 unannotated forms: /weather/near, /app/beta, /newsletter/subscribe. WebMCP is a draft (checked 2026-09-23).
- P2/P3 opportunity: no Markdown delivery (Accept: text/markdown returns HTML, no .md sibling, no alternate link), no /.well-known api-catalog, oauth, agent-card, ucp, ai-catalog.json (draft). Not defects.
- llms-full.txt 404 (optional).

No ranking, citation or traffic effect is promised by any item.

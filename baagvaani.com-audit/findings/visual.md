# Visual / mobile audit - baagvaani.com (2026-12-06)

Pages: /, /hi, /diseases/san-jose-scale, /blog/post/mite-control-starts-with-plant-health-not-pesticides.
Screenshots: ../screenshots/{homepage,hi,disease,blog}-{desktop,mobile}.png (desktop 1920x1080, mobile 375x812 @2x).
Browser sandbox: normal (no warning seen).

## Strengths
- Homepage above the fold is clear: H1 "Know what your orchard needs this week", sub-line naming Himachal/Uttarakhand/Kashmir growers, three CTA tiles (Spray schedule, Disease check, Orchard weather). Real grower photo, good contrast.
- No horizontal overflow at 375px on any of the 4 pages (scrollWidth 375). Viewport meta correct.
- EN/Hindi switcher visible in the header on desktop and mobile; hreflang en/hi/x-default present.
- No interstitials or cookie banners. Mobile bottom nav (Home/Knowledge/Account) is clear.
- Mobile homepage interactive targets: 0 under 24px.

## Issues
1. Disease page (mobile): the fold shows breadcrumb, 7 chips, title, then a large blank placeholder (leaf icon) instead of a photo; the actual treatment content is far below. Medium.
2. Desktop text links under 24px height (header nav 21px, footer email 21px, breadcrumbs 19px, blog tags 20px): 11 on home, 15 on disease, 22 on blog. WCAG 2.2 SC 2.5.8 spacing exception may apply for inline text, but nav links and tag chips should be enlarged. Low/Medium.
3. Mobile breadcrumbs (19px high) on disease and blog pages are under 24px (3 each). Low.
4. Small text: about 44 elements at 12px and 58 at 14px on the homepage; 12px on stage dates and metadata. Body copy is 16px+. Low.
5. Homepage CTAs are three equal tiles with no single primary action, and no sign-up/app prompt above the fold on mobile (Login only in desktop header; Account in bottom nav). Low.
6. Mobile fold shows fixed header (64px) plus bottom nav (64px), leaving about 684px; the fold is still adequate. Informational.
7. Hindi switcher shows "hi" glyph only (no "Hindi" label); acceptable but screen-reader name should be checked. Low.
8. Mobile stage-pill and altitude-pill rows scroll horizontally (intentional carousel), with the third item clipped as a scroll cue. Informational.

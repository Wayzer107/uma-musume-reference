# Task 7 implementation report

## Delivered

- Added repository and site attribution for Erzzy, celery, KuromiAK, the
  published source, Erzzy's Ko-fi, and CC BY-NC 4.0.
- Added the shared Sphinx attribution footer and responsive footer styling.
- Added regression coverage for attribution, footer configuration, strict audit,
  source URL preservation, local assets, and internal fragments.
- Normalized straight, typographic, and mojibake apostrophe forms in the audit;
  Project L’Arc provenance now uses the source's typographic apostrophe.
- Updated the obsolete Task 3 provenance assertion to use the strict audit's
  current consolidated-provenance contract.

## Verification

- `python -m pytest -q` — 26 passed (one existing pytest cache permission warning).
- Strict migration audit — no diagnostics.
- `python -m scripts.site_tasks html` — Sphinx build succeeded with no warnings.
- Parsed all 21 rendered HTML pages: every page contains the attribution footer.

## Visual QA limitation

The available browser runtime reported `No browser is available`, so interactive
desktop/mobile screenshot inspection could not run in this environment. The
rendered HTML and responsive footer CSS were validated statically; no visual
defects were observed through the available checks.

## Review-finding correction

- Replaced the abbreviated LICENSE with the complete CC BY-NC 4.0 legal code,
  including Sections 1--8 and the Creative Commons notice.
- Extended the attribution/license regression test to cover the numbered legal
  sections and representative mandatory terms.
- Re-ran the focused license test, full pytest suite, strict audit, and HTML
  build successfully (pytest continues to emit the existing cache-permission
  warning after passing).

## Final-review QA recovery attempt (2026-07-17)

- Rebuilt `docs/_build/html` successfully before attempting rendered QA.
- Target flow: home loads, sidebar navigation opens a representative guide,
  and desktop/mobile pages render without layout, hierarchy, image, overlay,
  or console defects.
- The required in-app Browser runtime was invoked first and returned
  `No browser is available`. Its documented troubleshooting inventory then
  returned an empty browser list (`[]`).
- The workflow-permitted standalone Playwright fallback was attempted next,
  but initialization failed with
  `EPERM: operation not permitted, lstat 'C:\Users\Jamie\AppData\Local\OpenAI\Codex'`.
  `npx` is not installed, and Python has no Playwright, Selenium, or
  Pyppeteer package available.
- Consequently, the requested Task 7 desktop/mobile matrix, screenshots,
  console inspection, and navigation interaction were **not performed** in
  this session. No visual result is claimed. Static verification did confirm
  one rendered H1 per mapped destination, successful image copying, nonempty
  MyST image alt text, and a warning-free Sphinx build.

## Parent matrix and supplemental Training check

The parent recovery session later completed all 28 representative desktop and
mobile checks in headless Edge: zero missing images, missing alt text, H1
errors, framework overlays, or relevant console events; navigation/footer
present on every route; and Home → Scenario Guides navigation succeeded.
Mobile Mechanics' one-pixel document metric had no visual or element offender
and was treated as rounding.

Mobile Training exposed two real offenders: formula URLs parsed into an
unbreakable `<em>`, and a 521px Required Stamina table expanding beyond the
viewport. After converting the formulas to explicit links and making each
table a 100%-wide border-box scroll container, a focused 390px Edge/CDP probe
observed:

- first formula: `<a>`, right edge x=344;
- table viewport: client width 321px, right edge x=349;
- table content: scroll width 522px, retained behind local horizontal scroll;
- body: `scrollWidth == clientWidth == 375`.

No screenshot was added to the repository. The parent matrix runner should
perform the final post-fix document-width confirmation because the isolated
CDP override also included wider theme/off-canvas `documentElement` geometry
unrelated to the two Training content offenders.

## Final post-fix matrix result

The parent matrix rerun completed after the supplemental overflow fix:

- 28/28 desktop/mobile route checks completed in headless Edge;
- every route had one H1, navigation, footer, meaningful content, and no
  framework overlay;
- zero missing images or image alt text and zero relevant console events;
- the Home -> Scenario Guides navigation interaction reached the expected
  route, title, and H1;
- desktop and mobile screenshots for every representative route were visually
  inspected, with focused formula, table, and footer captures;
- mobile formula links wrap; the stamina table scrolls locally without
  expanding `body`; no clipping, unreadable scaling, broken nesting, or image
  defect remained.

The only wider `documentElement` measurements came from hidden RTD-theme
off-canvas geometry. `body.scrollWidth == body.clientWidth == 390`, the
document roots already hide horizontal overflow, no Mechanics element crossed
the viewport, and the Training table's wide descendants remain inside its
local scroll container.

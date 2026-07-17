# Final review fix report

Date: 2026-07-17

## Root-cause verification

1. `build_inventory()` copied every in-range PDF outline entry without checking
   whether the title contained visible characters. The canonical PDF produced
   15 whitespace-only entries. Those same 15 identities existed in the source
   map and as empty provenance/anchor artifacts in the documentation.
2. The migration audit searched independently for a same-page provenance
   prefix, the normalized title anywhere in the document, and the mapped
   anchor anywhere in the document. Those three unrelated facts could produce
   a false pass.
3. The four consolidated review, breeding, competitive, and mechanics
   destinations retained migrated top-level headings beneath their page title,
   producing multiple H1 elements.
4. Local-image coverage parsed Markdown images only; it did not inspect MyST
   `{image}` directives or require their `:alt:` options.
5. `scripts/audit_migration.py` contained two unused `_identifier` helpers.

## Fixes and files changed

- `scripts/source_inventory.py`: filters only whitespace-only outline titles,
  preserving valid title text verbatim.
- `data/source-inventory.json`: regenerated from the canonical ignored
  `Uma Musume Reference.pdf`, pages 42–237, with the checked-in overrides.
  The regenerated inventory has identical nonblank headings and all 94 URLs;
  only the 15 defective outline entries were removed.
- `data/source-map.yml`: removed the corresponding 15 ghost mappings.
- `scripts/audit_migration.py`: requires an exact normalized page/title marker
  immediately followed by its mapped anchor, rejects blank inventory/map
  titles, and removes both dead `_identifier` definitions.
- Migrated documentation: removed ghost provenance/anchors and replaced
  aggregate page-only provenance with exact heading-to-anchor markers where
  needed.
- `docs/reviews/index.md`, `docs/breeding/index.md`,
  `docs/competitive/index.md`, and `docs/mechanics/index.md`: demoted migrated
  headings and their descendants by one level while retaining one page H1.
- `tests/test_source_inventory.py`, `tests/test_audit_migration.py`, and
  `tests/test_generated_site.py`: added inventory, adversarial provenance,
  blank-title, hierarchy, and MyST image/alt regressions; updated prior H1
  expectations.
- `.superpowers/sdd/task-7-report.md`: appended the actual browser QA attempt
  and its environment blockers.

## RED/GREEN evidence

- Inventory RED: whitespace-only fixture remained in `inventory["headings"]`.
- Audit RED: unrelated/swapped anchors and same-page wrong-heading provenance
  incorrectly returned no diagnostics; blank inventory/map titles were
  accepted.
- Hierarchy RED: `reviews/index.md` contained two H1 headings.
- MyST coverage was added alongside the existing Markdown-image check; the
  current directives already had valid local targets and nonempty alt text.
- Initial focused RED command:
  `python -m pytest -q tests/test_source_inventory.py tests/test_audit_migration.py tests/test_generated_site.py -k "whitespace or unrelated_anchor or wrong_heading or blank_inventory or consolidated_destinations or all_local_images"`
  — 5 failed, 1 passed.
- Inventory/audit GREEN:
  `python -m pytest -q tests/test_source_inventory.py tests/test_audit_migration.py`
  — 12 passed.
- Combined focused GREEN:
  `python -m pytest -q tests/test_source_inventory.py tests/test_audit_migration.py tests/test_generated_site.py`
  — 23 passed.

## Full verification

- `python -m pytest -q` — 33 passed; one existing pytest cache-permission
  warning and a post-run temporary-directory cleanup permission message.
- `python -m scripts.audit_migration --inventory data/source-inventory.json --map data/source-map.yml --docs docs`
  — exit 0, no diagnostics.
- `python -m scripts.site_tasks html` — exit 0; Sphinx 9.1.0 build succeeded
  without warnings and copied all referenced images.
- `git diff --check` — exit 0.
- Explicit identity check — zero whitespace-only inventory entries, zero
  whitespace-only map entries, and no `source-heading-*` ghost anchors.

## Visual QA environment and result

- Intended target: freshly built local files under `docs/_build/html`.
- Intended matrix: home; URA; Aoharu; Make a New Track; Grand Live;
  Grandmasters; Project L'Arc; uniques; reviews; competitive; mechanics; wide
  table; Credits, at desktop and mobile.
- In-app Browser invocation: failed with `No browser is available`.
- Browser troubleshooting inventory: `[]`.
- Permitted standalone Playwright fallback: failed with
  `EPERM: operation not permitted, lstat 'C:\Users\Jamie\AppData\Local\OpenAI\Codex'`.
- No browser screenshots, console inspection, or navigation interaction could
  be performed, so no rendered-matrix pass is claimed.

## Remaining limitation

The complete desktop/mobile rendered matrix must be rerun in a session with an
available Browser runtime (or an already-installed permitted fallback). All
automated, audit, build, hierarchy, image-target, alt-text, and diff checks are
green.

## Commit

This report is included in the fix-wave commit. The commit SHA returned by the
implementer is authoritative.

## Supplemental rendered-QA overflow fix

The parent QA session subsequently completed the 28-check desktop/mobile
matrix in headless Edge. It observed zero missing images/alt text/H1 errors,
zero framework overlays or relevant console events, navigation and footer on
all routes, and a successful Home → Scenario Guides interaction. Its only
actionable defect was horizontal overflow on mobile Training:

- The Stats paragraph rendered a single unbreakable `<em>` because literal
  `*` characters in bare WolframAlpha URLs were parsed as Markdown emphasis.
- The Required Stamina table retained its intrinsic width instead of making
  the table element itself the bounded scroll viewport.

RED:

- Added
  `test_training_formula_links_and_tables_are_mobile_safe`.
- `python -m pytest -q tests/test_generated_site.py -k training_formula_links_and_tables_are_mobile_safe`
  — 1 failed because the formula URLs were not explicit autolinks.

GREEN:

- Wrapped all six WolframAlpha formula URLs in Markdown autolink delimiters.
  Their exact outbound URL strings remain unchanged in source and rendered
  `href` values for migration-audit coverage.
- Added `box-sizing: border-box` and `width: 100%` to the existing block table
  scroll rule; `overflow-x: auto` remains local to each table.
- Focused test — 1 passed.
- Fresh HTML inspection — formula references render as `<a>` elements, with
  no URL-spanning `<em>`.
- Focused headless Edge/CDP probe after the build:
  formula tag `A`, formula right edge x=344; table client width 321px,
  intrinsic/scroll width 522px, table right edge x=349. At the exact 390px
  override, `body.scrollWidth == body.clientWidth == 375`, showing both
  reported content offenders are contained. Chromium reported a wider
  `documentElement` from separate theme/off-canvas geometry, so the parent
  matrix runner remains the authoritative final document-width recheck.

Supplemental commit: the SHA returned by the implementer is authoritative.

## Authoritative post-fix rendered QA

The parent recovery session reran the complete rendered matrix after the
supplemental fix using installed headless Microsoft Edge:

- viewports: 1440x1000 desktop and 390x844 mobile;
- routes: home; all six substantive scenarios plus Other Scenarios; uniques;
  reviews; competitive; mechanics; Training/wide table; and Credits;
- 28 route/viewport checks total;
- screenshots captured for every route and viewport, plus focused mobile
  formula/table and footer states;
- zero missing images, missing alt text, extra/missing H1s, framework overlays,
  or relevant console events;
- navigation and attribution footer present on every route;
- Home -> Scenario Guides click reached `scenarios/index.html`, with the
  expected page title and H1.

Visual inspection found no clipping, unreadable scaling, broken nesting, or
image defects. Formula links wrap within the mobile content column. The
Required Stamina table retains its 522px intrinsic content behind a local
horizontal scrollbar inside a 336px table viewport; surrounding prose remains
inside the mobile content column.

Chromium's `documentElement.scrollWidth` continues to include hidden
Read-the-Docs off-canvas/theme geometry on mobile Mechanics and Training.
This is not user-visible page overflow: `html` and `body` use hidden
horizontal overflow, `body.scrollWidth == body.clientWidth == 390` in the
authoritative matrix, no Mechanics element exceeded the viewport, and the
Training table's only wide descendants are contained by its own
`overflow-x: auto` viewport.

The in-app Browser remained unavailable (`[]`), so the permitted installed
headless Edge fallback was used. QA screenshots and controller scripts remain
uncommitted under `_build/`.

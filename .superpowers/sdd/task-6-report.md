# Task 6 implementer report

## Delivered

- Replaced the four remaining shell destinations with source-grounded, anchored reference content.
- Kept the outdated support-card tier-list warning and source URLs.
- Marked all 99 remaining source-map entries migrated and reviewed after source comparison.
- Added a regression test for Task 6 destinations, unique source identities, completion flags, and local image targets.

## Verification

- `python -m pytest tests\\test_generated_site.py -q` — 4 passed (one existing pytest cache-permission warning).
- `python scripts\\audit_migration.py --inventory data\\source-inventory.json --map data\\source-map.yml --docs docs` — passed with no diagnostics.
- `python -m scripts.site_tasks html --output _build\\task6-html-verified` — Sphinx HTML build succeeded.
- `git diff --check` — passed.

## Notes

No new raster asset was needed: the migrated material is text and tables, while the original embedded figures are either explanatory UI screenshots or are already represented by the prose.

## Review-fix addendum

- Restored the page 67–74 build guidance, its remote visual/card/video references, and the MANT build meaning.
- Restored all eleven page 109 recorded-run links.
- Extracted the page 199 emote translation sheet to `docs/_static/images/community/emote-translations.png`, added descriptive alt text, and visually inspected the extracted asset.
- Reconstructed the Required Stamina Chart as a Markdown table.

Verification after the review fixes:

- `python -m pytest tests\\test_generated_site.py -q` — 5 passed (one existing pytest cache-permission warning).
- `python scripts\\audit_migration.py --inventory data\\source-inventory.json --map data\\source-map.yml --docs docs` — passed with no diagnostics.
- `python -m scripts.site_tasks html --output _build\\task6-review-fix` — Sphinx HTML build succeeded.
- `git diff --check` — passed.

# Task 4 implementation report

## Completed

- Migrated URA, Aoharu, Make a New Track, Grand Live, Grandmasters, and Project L'Arc scenario material from canonical PDF pages 67–109.
- Preserved scenario hierarchy, source tables, advice, warnings, example runs, and exact outbound URLs; added the five referenced source images with descriptive filenames.
- Kept Other Scenarios as its five outbound links only and did not create external-only pages.
- Migrated **What Uniques to Inherit** as the standalone uniques page section from page 167.
- Marked the assigned scenario and uniques source-map entries migrated and reviewed.
- Added focused regression coverage in `tests/test_scenario_guides.py`.

## Verification

- `python -m pytest tests/test_scenario_guides.py -q` — 3 passed (one pre-existing pytest-cache permissions warning).
- `python -m scripts.audit_migration --allow-incomplete --inventory data/source-inventory.json --map data/source-map.yml --docs docs` — executed; it reports only expected repository-wide incomplete URL coverage outside this task.
- `python -m scripts.site_tasks html --output _build\\task4` — succeeded.

## Source comparison

Performed side-by-side comparison against PDF pages 67–109 and 167. Corrected the Project L'Arc provenance apostrophe mechanically so the migration audit recognizes the source-map identity.

## Review fixes

- Extracted and placed every required source support-build diagram: Project L'Arc (pp. 67), Grandmasters and Grand Live (pp. 68–69), Make a New Track support builds (pp. 70–71), MANT items (p. 90), and the two nickname schedules (p. 91).
- Restored the exact Grand Live card/image references, MANT schedule/nickname/race references, and Grandmasters Twitter reference identified in review.
- Rechecked all added diagrams and URLs side-by-side with the cited source pages before retaining `reviewed: true` for Task 4 map entries.

### Review-fix verification

- `python -m pytest tests/test_scenario_guides.py -q` — 4 passed (the existing pytest-cache permissions warning remains).
- `python -m scripts.audit_migration --allow-incomplete --inventory data/source-inventory.json --map data/source-map.yml --docs docs` — executed in progress mode; Task 4’s added URLs and provenance no longer appear in diagnostics. Remaining diagnostics are outside Task 4.
- `python -m scripts.site_tasks html --output _build\\task4-review-fix` — succeeded.

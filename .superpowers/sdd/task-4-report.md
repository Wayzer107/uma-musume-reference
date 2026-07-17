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

# Task 2 implementation report

## Implementation

- Added `scripts.source_inventory` to inventory inclusive one-based PDF page ranges, outline headings, and exact URI link annotations. Its CLI can apply JSON heading overrides.
- Added `scripts.extract_assets` to extract original embedded image bytes, deduplicate by SHA-256, and write a placement manifest for every requested-page use.
- Added `scripts.audit_migration` to validate JSON inventory and YAML source maps against Markdown destinations, anchors, source markers, completion flags, and URL preservation. Diagnostics are sorted and the CLI configures UTF-8/backslash-safe stdout where available.
- Generated `data/source-inventory.json` from `Uma Musume Reference.pdf`, pages 42--237, and added the page-105 outline override for `Run! Mecha Umamusume`.
- Added focused tests for inventory, extraction, and audit behavior.

## TDD evidence

1. Added the three focused test modules before production modules existed.
2. Ran `python -m pytest tests/test_source_inventory.py tests/test_extract_assets.py tests/test_audit_migration.py -q`; it failed with the expected three `ModuleNotFoundError` imports (8 failed).
3. Implemented the modules, fixed the image-fixture constructor and the test fixture's accidental spelling mismatch discovered during the first green run, then reran the focused suite successfully (8 passed).

## Verification

- Focused suite: `8 passed in 0.39s`.
- Full suite: `9 passed in 1.98s`.
- `git diff --check` produced no whitespace errors.

## Changed files

- `scripts/source_inventory.py`
- `scripts/extract_assets.py`
- `scripts/audit_migration.py`
- `data/source-inventory.json`
- `data/source-inventory-overrides.json`
- `tests/test_source_inventory.py`
- `tests/test_extract_assets.py`
- `tests/test_audit_migration.py`

## Self-review and concerns

- Confirmed the audit identifier normalizer intentionally changes only left/right typographic apostrophes.
- Confirmed source inventory uses inclusive, one-based PDF pages and preserves URI strings verbatim.
- Pytest exits successfully but emits a non-test failure warning because the workspace's `.pytest_cache` and pytest temporary cleanup locations are access-denied in this environment. This does not affect the 9 passing tests; it should be resolved by restoring write access to those cache directories if pristine pytest output is required.

## Review-fix report

- Replaced title-only audit grouping with a stable source identity: normalized heading title, exact source page, and optional one-based `source_occurrence` for duplicate title/page pairs.
- A mapping whose title exists but whose page or occurrence does not match inventory now emits an `incorrect source identity` diagnostic; it cannot satisfy another occurrence merely by being in scope.
- Added regression coverage proving same-title headings on pages 42 and 43 each require one mapping on their own page, and coverage that extraction rejects page 0 and page 3 for a two-page fixture.
- TDD evidence: the same-title regression failed before the identity fix with title-only `duplicate mapping: Repeated` / `unmapped heading: Repeated` diagnostics; it passes after the fix. The extractor range-validation test passed immediately because validation was already implemented.
- Verification: `python -m pytest tests/test_audit_migration.py tests/test_extract_assets.py -q` exited 0 with `7 passed in 0.30s`; pytest emitted the pre-existing cache/temp permission warning noted above. `git diff --check` produced no whitespace errors.
- Review-fix changed files: `scripts/audit_migration.py`, `tests/test_audit_migration.py`, `tests/test_extract_assets.py`, and this report.

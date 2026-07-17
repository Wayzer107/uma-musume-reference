# Task 3 implementation report

## TDD evidence

1. Added `test_navigation_and_source_map_skeleton_are_auditable` before creating the navigation, map, or destination shells.
2. Ran `python -m pytest tests/test_sphinx_build.py -q`; it failed as expected because the required root toctree destinations did not exist.
3. Generated the navigation/map skeleton, then added the external-only scenario-link assertion before implementing those links.  The focused test failed as expected because the list was empty.
4. Added the minimal generator support for the five preserved external scenario links and reran the focused test successfully.

## Changes

- Added `scripts/generate_navigation.py` to deterministically generate the source map and documentation shells from the committed inventory.
- Added `data/source-map.yml`, mapping every inventory heading exactly once with page-aware anchors, incomplete migration/review flags, and the `outline_missing` marker for Run! Mecha Umamusume.
- Created category and scenario Markdown shells with source provenance comments and nested MyST navigation.
- Added the required root sidebar order and the six substantive individual scenario pages.
- Consolidated U.A.F., Great Food Festival, Run! Mecha Umamusume, Twinkle Legends, and Design Your Island into `scenarios/other-scenarios.md` as external links only.
- Extended the Sphinx test module to verify navigation order, one Other Scenarios entry, external-only page absence/links, map shape, and exact page-aware provenance.

## Verification

- `python -m pytest tests/test_sphinx_build.py -q`: 2 passed.
- `python -m scripts.site_tasks html`: successful Sphinx HTML build, no Sphinx warnings.
- `python -m pytest -q`: 13 passed.
- Pytest emits a Windows `PytestCacheWarning` and an atexit cleanup `PermissionError` for the shared cache/temp directories; both commands still return zero and this is unrelated to repository behavior.

## Self-review and concerns

- Map entries intentionally remain `migrated: false` and `reviewed: false`: Task 3 supplies an auditable shell, while later tasks complete source comparison and transcription.
- The full URL-presence audit is expected to remain incomplete until later migration tasks preserve the rest of the PDF's outbound URLs.

## Review follow-up

### Root cause and correction

The original generator selected a destination from broad page ranges after handling only the explicit advanced-strategy headings.  It therefore sent the support-build scenario subsections to Support Cards and sent MANT/Grand Live follow-on headings to Aoharu.  The routing now assigns the five support-build scenario names to their individual pages, maps pages 91--97 to Make a New Track, pages 98--102 to Grand Live, and pages 108--109 to Aoharu's detailed scenario material.  General Support Card Builds, Debuff Builds, and Consistency vs Perfection remain under Support Cards.

### Follow-up TDD evidence

Added assertions for all scenario support-build destinations plus MANT schedules, Grand Live tokens, Aoharu detailed material, and the general Debuff Builds exception.  The focused test failed first because Project L'Arc was mapped to Support Cards.  After correcting the generator and regenerating map/shell provenance, it passed.

### Follow-up verification

- `python -m pytest tests/test_sphinx_build.py -q`: `2 passed` (pytest reports its existing Windows cache permission warning).
- `python -m scripts.site_tasks html`: Sphinx completed successfully with `build succeeded` and no Sphinx warnings.

The navigation test now compares `Counter((source_heading, source_page))` for the map and inventory rather than comparing only their lengths.

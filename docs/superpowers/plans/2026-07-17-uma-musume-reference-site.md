# Uma Musume Reference Site Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a faithful, auditable Sphinx documentation site for the supplied Uma Musume reference PDF, covering the Gacha section through Technical Information, ready for GitHub Pages.

**Architecture:** A Python-first, Windows-compatible toolchain builds a Sphinx/MyST site and validates it against a committed inventory of PDF headings and URL annotations. A source map assigns each in-scope heading exactly once to a Markdown destination; focused content batches transcribe, review, and mark those mappings complete. GitHub Actions runs the same Python commands used locally before publishing the static artifact.

**Tech Stack:** Python 3.13, Sphinx 9, MyST Parser, sphinx-rtd-theme, PyMuPDF, PyYAML, Beautiful Soup, pytest, GitHub Actions.

## Global Constraints

- Treat `Uma Musume Reference.pdf` as the canonical snapshot; include only PDF pages 42 through 237, beginning with Gacha.
- Preserve wording, hierarchy, warnings, links, named credits, tables, and asset meaning. Correct only mechanical extraction defects.
- Keep externally linked documents external; retain every original outbound URL even when link checking reports it unavailable.
- Use `python -m ...` commands only. Do not require GNU Make or other Unix-only tools for local development.
- Keep source PDF and temporary extraction output ignored by Git. Commit generated inventories, source maps, site sources, tests, and selected site assets.
- Main navigation order is: Scenario Guides, What Uniques to Inherit, Uma Musume Reviews, Breeding, Competitive Play, Skills and Race Mechanics, Gacha and Progression, Support Cards, Training Fundamentals, Circles and In-Game Events, Credits and Licence.
- Give URA, Aoharu, Make a New Track, Grand Live, Grandmasters, and Project L'Arc individual scenario pages. Put U.A.F., Great Food Festival, Run! Mecha Umamusume, Twinkle Legends, and Design Your Island together on Other Scenarios as external links only.
- Mark a source-map entry `migrated: true` and `reviewed: true` only after a human-readable source comparison is complete for that heading.
- Preserve attribution to Erzzy, celery, and KuromiAK. License adapted written content as CC BY-NC 4.0 while excluding third-party game assets, trademarks, and externally linked resources.
- Do not push, create a public repository, or claim the Pages site is live without explicit user approval and successful remote verification.

---

## File Structure

```text
.
|- .github/workflows/pages.yml
|- .gitignore
|- LICENSE
|- README.md
|- requirements.txt
|- requirements-dev.txt
|- Uma Musume Reference.pdf              # local source, ignored
|- data/
|  |- source-inventory.json
|  |- source-map.yml
|  `- source-inventory-overrides.json
|- scripts/
|  |- __init__.py
|  |- source_inventory.py
|  |- extract_assets.py
|  |- audit_migration.py
|  `- site_tasks.py
|- tests/
|  |- test_source_inventory.py
|  |- test_extract_assets.py
|  |- test_audit_migration.py
|  |- test_sphinx_build.py
|  `- test_generated_site.py
`- docs/
   |- conf.py
   |- index.md
   |- credits-license.md
   |- _static/{custom.css,images/}
   |- _templates/layout.html
   `- {scenarios,uniques,reviews,breeding,competitive,mechanics,progression,support-cards,training,community}/
```

### Task 1: Establish a Windows-compatible, reproducible site foundation

**Files:** Create `.gitignore`, `requirements.txt`, `requirements-dev.txt`, `scripts/site_tasks.py`, `docs/conf.py`, `docs/index.md`, `docs/_static/custom.css`, and `tests/test_sphinx_build.py`.

**Interfaces:** `python -m scripts.site_tasks html|linkcheck|test` invokes Sphinx or pytest from the active Python interpreter. `html` writes `docs/_build/html` and treats warnings as errors.

- [ ] **Step 1: Write the failing test.** Assert `python -m scripts.site_tasks html --output <tmpdir>` returns zero, creates `index.html`, includes `Uma Musume Reference`, and contains `sphinx_rtd_theme`.
- [ ] **Step 2: Run `python -m pytest tests/test_sphinx_build.py -q`.** Confirm it fails because `scripts.site_tasks` does not exist.
- [ ] **Step 3: Add pinned dependencies.** Runtime dependencies are Sphinx, MyST Parser, sphinx-rtd-theme, PyMuPDF, and PyYAML; development dependencies add pytest and Beautiful Soup.
- [ ] **Step 4: Implement `site_tasks.py`.** Use `subprocess.run([sys.executable, '-m', 'sphinx', '-W', '--keep-going', '-b', builder, 'docs', output])` for `html` and `linkcheck`; use `subprocess.run([sys.executable, '-m', 'pytest', '-q'])` for `test`; return each child exit code unchanged.
- [ ] **Step 5: Configure the initial Sphinx site.** Enable `myst_parser`, select `sphinx_rtd_theme`, set `collapse_navigation=False`, `sticky_navigation=True`, `navigation_depth=4`, and add responsive CSS for images, tables, and long URLs.
- [ ] **Step 6: Run `python -m pytest tests/test_sphinx_build.py -q` and `python -m scripts.site_tasks html`.** Confirm both commands pass without Sphinx warnings.
- [ ] **Step 7: Commit `build: scaffold cross-platform Sphinx site`.**

### Task 2: Build the PDF inventory, asset extractor, and strict migration audit

**Files:** Create `scripts/source_inventory.py`, `scripts/extract_assets.py`, `scripts/audit_migration.py`, `data/source-inventory-overrides.json`, and their three focused test modules.

**Interfaces:**
- `build_inventory(pdf_path: Path, start_page: int, end_page: int) -> dict`
- `extract_page_images(pdf_path: Path, page_numbers: list[int], output_dir: Path) -> list[Path]`
- `audit(inventory_path: Path, map_path: Path, docs_path: Path, allow_incomplete: bool = False) -> list[str]`

- [ ] **Step 1: Write failing inventory and asset-extraction tests.** Generate two-page PyMuPDF fixtures, assert one-based page numbering, exact URI annotation preservation, page-bound validation, original image dimensions, and SHA-256 deduplication with placement records in `manifest.json`.
- [ ] **Step 2: Write failing audit tests.** Cover unmapped and duplicate headings, missing destination/anchor/provenance, missing URL, pre-scope destination, false migration/review flags, and one strict passing fixture. Assert progress mode permits incomplete entries only.
- [ ] **Step 3: Run the three test modules and confirm the expected missing-module failures.**
- [ ] **Step 4: Implement the three interfaces.** Inventory reads the outline and `LINK_URI` annotations with PyMuPDF; extractor deduplicates byte-identical embedded images while retaining placements; audit loads JSON/YAML, normalizes only typographic apostrophes for identifiers, and emits deterministic diagnostics.
- [ ] **Step 5: Add UTF-8 console handling.** The audit CLI writes diagnostics through `sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')` when supported so diagnostics never crash in a Windows cp1252 console.
- [ ] **Step 6: Run the focused tests, then generate `data/source-inventory.json` from `Uma Musume Reference.pdf` for pages 42-237.** Commit the inventory and the override which records the outline-missing Run! Mecha Umamusume heading.
- [ ] **Step 7: Commit `test: add auditable PDF migration tooling`.**

### Task 3: Create the complete navigation and source-map skeleton

**Files:** Create every Markdown destination in the File Structure, `data/source-map.yml`, and extend `tests/test_sphinx_build.py`.

**Interfaces:** Every map item has `source_heading`, `source_page`, `destination`, `anchor`, `migration_kind`, `migrated`, and `reviewed`. Every destination begins with its title and an exact `<!-- source: pages N; headings: Heading -->` marker.

- [ ] **Step 1: Write failing tests for sidebar order, exact single appearance of Other Scenarios, absence of external-only scenario pages, and page-aware provenance for every source-map item.**
- [ ] **Step 2: Run the focused navigation test and confirm it fails before destinations exist.**
- [ ] **Step 3: Generate the source map from the committed inventory.** Assign each in-scope heading exactly once; assign external-only scenario headings to `scenarios/other-scenarios.md`; include `outline_missing: true` for Run! Mecha Umamusume.
- [ ] **Step 4: Create the Markdown shells and nested MyST toctrees.** The root toctree must use the required order, and the category toctrees must expose only intended child pages.
- [ ] **Step 5: Run `python -m pytest tests/test_sphinx_build.py -q` and `python -m scripts.site_tasks html`.**
- [ ] **Step 6: Commit `docs: establish auditable site navigation`.**

### Task 4: Migrate scenario guides and inherited uniques

**Files:** Modify `docs/scenarios/*.md`, `docs/uniques/index.md`, selected `docs/_static/images/scenarios/*`, `data/source-map.yml`, and add `tests/test_scenario_guides.py`.

**Interfaces:** Each substantive scenario contains all assigned support build, strategy, detail, schedule, item, and example-run content. Other Scenarios has only five heading-plus-link entries.

- [ ] **Step 1: Write failing tests that assert the six substantive pages, the five exact Other Scenarios outbound URLs, and the absence of external-only scenario pages.**
- [ ] **Step 2: Transcribe and compare URA, Aoharu, Make a New Track, Grand Live, Grandmasters, and Project L'Arc from the PDF.** Preserve source sequence within each moved subsection; use descriptive local filenames only for assets actually used.
- [ ] **Step 3: Transcribe What Uniques to Inherit as the standalone second top-level section, without duplicating it under Stadium.**
- [ ] **Step 4: Update each completed map entry to migrated and reviewed.**
- [ ] **Step 5: Run the focused tests, `python -m scripts.audit_migration --allow-incomplete --inventory data/source-inventory.json --map data/source-map.yml --docs docs`, and the HTML build.**
- [ ] **Step 6: Commit `docs: migrate scenarios and inherited uniques`.**

### Task 5: Migrate reviews, breeding, competitive play, and mechanics

**Files:** Modify `docs/reviews/*`, `docs/breeding/index.md`, `docs/competitive/*`, `docs/mechanics/*`, `data/source-map.yml`, and `tests/test_generated_site.py`.

**Interfaces:** Reviews remain review-only; Breeding is its immediate next sibling; Competitive Play contains Stadium, Champion's Meeting, League of Heroes, Monthly Match, recommendations, and competitive rankings; Mechanics contains skills, strategy, races, and Technical Information.

- [ ] **Step 1: Write failing generated-site assertions for review/breeding order, unique-section non-duplication, required mapped anchors, and Technical Information presence.**
- [ ] **Step 2: Transcribe all review headings into their star/rating pages and all breeding headings into the breeding page.**
- [ ] **Step 3: Transcribe Competitive Play and Skills/Race Mechanics, preserving every annotated outbound link and table meaning.**
- [ ] **Step 4: Mark only side-by-side reviewed source-map headings complete.**
- [ ] **Step 5: Run the focused tests, progress audit, and HTML build.**
- [ ] **Step 6: Commit `docs: migrate competitive and review content`.**

### Task 6: Migrate progression, support cards, training, and community content

**Files:** Modify `docs/progression/*`, `docs/support-cards/*`, `docs/training/*`, `docs/community/*`, `data/source-map.yml`, and `tests/test_generated_site.py`.

**Interfaces:** These four categories cover every remaining in-scope heading; no map entry remains assigned to a shell-only destination after this task.

- [ ] **Step 1: Write failing assertions that every mapped destination exists, each local image target exists, and no source heading has more than one map entry.**
- [ ] **Step 2: Transcribe Gacha/Progression and Support Cards, retaining warnings that tier lists are outdated.**
- [ ] **Step 3: Transcribe Training Fundamentals and Circles/In-Game Events, reconstructing wide tables with an HTML wrapper class only where MyST tables cannot represent the source safely.**
- [ ] **Step 4: Copy only needed extracted PDF assets into `docs/_static/images/`, add useful alt text, and mark reviewed map entries complete.**
- [ ] **Step 5: Run focused tests, the progress audit, and the HTML build.**
- [ ] **Step 6: Commit `docs: migrate remaining reference content`.**

### Task 7: Finalize attribution, strict validation, and responsive quality

**Files:** Create `LICENSE`, `README.md`, `docs/_templates/layout.html`, and `docs/credits-license.md`; modify `docs/conf.py`, `docs/_static/custom.css`, `data/source-map.yml`, and `tests/test_generated_site.py`.

**Interfaces:** Strict audit returns no diagnostics; footer appears on every rendered page; README and Credits name Erzzy, celery, KuromiAK, the published source, Ko-fi, and CC BY-NC 4.0.

- [ ] **Step 1: Write failing tests for the persistent footer, licence/credit text, local image existence, internal fragment resolution, strict source-map completion, and URL-presence coverage.**
- [ ] **Step 2: Add the verbatim CC BY-NC 4.0 licence text and complete repository/site attribution.**
- [ ] **Step 3: Add the Sphinx layout override with a mobile-readable attribution footer.**
- [ ] **Step 4: Resolve mechanical migration defects found by strict audit; do not rewrite unavailable external URLs.**
- [ ] **Step 5: Run `python -m pytest -q`, the strict audit, and `python -m scripts.site_tasks html`.**
- [ ] **Step 6: Inspect representative desktop and mobile renders: home; every scenario; uniques; one review; competitive; mechanics; a wide table; and Credits. Correct only clipping, overflow, unreadable scaling, broken list nesting, or heading-level defects.**
- [ ] **Step 7: Re-run the full verification commands and commit `docs: complete audited reference migration`.**

### Task 8: Add a GitHub Pages workflow and perform the explicit publishing gate

**Files:** Create `.github/workflows/pages.yml`; modify `README.md`; add workflow assertions to `tests/test_generated_site.py`.

**Interfaces:** Workflow triggers on `main` and manual dispatch, installs Python 3.13 and project dependencies, runs `python -m pytest -q`, strict audit, and HTML build, uploads `docs/_build/html`, and deploys with the GitHub Pages environment.

- [ ] **Step 1: Write a failing test that parses the workflow and asserts `checkout@v6`, `setup-python@v6`, `configure-pages@v5`, `upload-pages-artifact@v4`, `deploy-pages@v4`, required Pages permissions, `-W --keep-going`, and `.nojekyll` creation.**
- [ ] **Step 2: Implement the two-job build/deploy workflow using the repository's Python commands rather than Make.**
- [ ] **Step 3: Run all local verification commands and commit `ci: deploy verified Sphinx site to GitHub Pages`.**
- [ ] **Step 4: Stop for explicit user approval before creating/pushing `Wayzer107/uma-musume-reference`, enabling Pages, or observing deployment.**
- [ ] **Step 5: After approval and user confirmation that Pages uses GitHub Actions, verify the successful workflow and inspect the live site before reporting its URL.**

## Final Verification

Run these commands from the repository root after Task 7 and again after Task 8:

```powershell
python -m pytest -q
python -m scripts.audit_migration --inventory data/source-inventory.json --map data/source-map.yml --docs docs
python -m scripts.site_tasks html
```

Expected result: all tests pass, the strict audit produces no diagnostics, and Sphinx completes with no warnings.

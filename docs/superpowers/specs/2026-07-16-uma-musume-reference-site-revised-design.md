# Uma Musume Reference Site Design

## Purpose

Create a public, static documentation website from the supplied `Uma Musume Reference.pdf` and publish it through GitHub Pages. The site will use the genuine Read the Docs Sphinx theme and will contain all source material beginning with the PDF's Gacha section on page 42 through page 237. Material before Gacha is out of scope.

The migration is a faithful reformatting and reorganization. It must not silently update, reinterpret, or editorially rewrite the guide.

## Repository and public URL

- GitHub owner: `Wayzer107`
- Repository: `uma-musume-reference`
- Visibility: public
- Default branch: `main`
- Intended Pages URL: `https://wayzer107.github.io/uma-musume-reference/`

The repository will contain the editable documentation sources, extracted assets, build configuration, validation scripts, licence and attribution files, and the GitHub Actions deployment workflow.

## Technical architecture

The documentation will be built with:

- Sphinx as the static-site generator.
- MyST Markdown for human-editable content files.
- `sphinx-rtd-theme` for the authentic Read the Docs appearance and normal theme behavior.
- GitHub Actions for reproducible builds and GitHub Pages deployment.

The output is static HTML. Normal theme functionality such as sidebar navigation, mobile navigation, breadcrumbs, search, and previous/next links is allowed and expected. There is no server-side application or custom interactive feature set.

Project-style Pages hosting must be accounted for so that navigation, images, search assets, and styles work correctly below `/uma-musume-reference/`. The published artifact will include the appropriate `.nojekyll` behavior.

## Source scope and fidelity

The supplied PDF is the canonical source snapshot. The included scope begins at the Gacha section on PDF page 42 and continues through the final Technical Information content on page 237.

The conversion will preserve:

- Heading hierarchy and paragraph order within each relocated section.
- Original wording, spelling, recommendations, warnings, rankings, and scenario-specific claims.
- Emphasis, lists, formulas, tables, screenshots, icons, and diagrams.
- Existing notices that information is outdated.
- Internal cross-references, rewritten to point to their new site destinations.
- External link destinations from the PDF annotations.
- Named attributions contained in the source.

Permitted corrections are limited to mechanical conversion defects: artificial line breaks, split URLs, duplicated extraction fragments, character-encoding problems, malformed whitespace, and table-cell misalignment. Grammar and phrasing will not be lightly edited.

External documents are not part of the migration. When the PDF points to a separate Google document, spreadsheet, website, video, calculator, or guide, the site will reproduce the source text and link outward without importing that external resource.

## Navigation and information architecture

The home page will precede the content navigation and provide a concise introduction, source-snapshot note, navigation explanation, attribution, and licence summary.

The main sidebar order is:

1. Scenario Guides
2. What Uniques to Inherit
3. Uma Musume Reviews
4. Breeding
5. Competitive Play
6. Skills and Race Mechanics
7. Gacha and Progression
8. Support Cards
9. Training Fundamentals
10. Circles and In-Game Events
11. Credits and Licence

### Scenario Guides

The Scenario Guides category appears first. Scenarios with substantive content in the PDF receive their own pages:

- URA
- Aoharu
- Make a New Track
- Grand Live
- Grandmasters
- Project L'Arc

Each scenario page combines all applicable material that was separated in the PDF, using subsections such as Support Card Builds, Advanced Training Strategy, Schedules, Items, Detailed Mechanics, and Example Runs. The exact subsections depend on what the PDF contains for that scenario.

After those individual pages, the Scenario Guides navigation contains one additional sidebar entry titled **Other Scenarios**. The scenarios for which the PDF only provides a heading and an external guide link do not receive individual pages, nested navigation entries, or additional structural subdivisions. The single Other Scenarios page contains one simple heading and the preserved outbound guide link for each of:

- U.A.F.
- Great Food Festival
- Run! Mecha Umamusume
- Twinkle Legends
- Design Your Island

The linked external guides are not reproduced. Project L'Arc remains an individual scenario page because the PDF contains substantive L'Arc support-card-build content in addition to its external advanced-strategy link.

General Support Card Builds introductory material, Debuff Builds, and Consistency vs Perfection are not scenario-specific and remain in the Support Cards category.

### What Uniques to Inherit

What Uniques to Inherit is a standalone top-level section immediately after Scenario Guides. It is removed from beneath PvP - Stadium and is not duplicated there.

### Uma Musume Reviews

Uma Musume Reviews is a standalone section containing only the review material, including the 1-star, 2-star, 3-star, and most-recent-review organization represented in the source. Breeding content is not nested here.

### Competitive Play

Competitive Play contains Stadium, Champion's Meeting, League of Heroes, Monthly Match, current recommendations, and the competitive skill-ranking material. Stadium retains its other subsections but no longer contains What Uniques to Inherit.

### Skills and Race Mechanics

This category contains general skill conditions and types, skill-effectiveness calculations, Stadium PvP skill rankings, Uma racing strategies, race mechanics, gate blocks, hidden stat checks, and Technical Information.

### Remaining categories

- Gacha and Progression contains Gacha, Training Pass, Training Umas, Inheritance, Finding Friends, Support Card Restrictions, Currencies, and the outdated support-card tier-list material.
- Support Cards contains general build guidance not relocated to a scenario page, Debuff Builds, Consistency vs Perfection, Group Cards, and Support Cards in Detail.
- Training Fundamentals contains Telling Time, Fan Goals, Optional Races, Training Events, Conditions, Basic Training Strategy, Micro-optimizations, Stats, Aptitudes, event probabilities, Uma ranks and score, racing series/triple crowns, and Speedrunning Trainings.
- Breeding contains Beginning Breeding Strategy, Advanced Breeding Strategy, and Parents to Try Making.
- Circles and In-Game Events contains Circles, ranking rewards, emote translations, and every in-game event section in scope.

## Assets, tables, and accessibility

Text will remain native, selectable HTML rather than being published as page screenshots. Tables will be reconstructed as MyST/HTML tables where necessary so that their structure remains readable and responsive. Raster images, icons, screenshots, and diagrams will be extracted from the PDF at the best available embedded quality and stored as site assets.

Images will receive concise alt text when the visual meaning can be identified from the surrounding source. Decorative assets may use empty alt text. Table overflow and wide images must remain usable on narrow screens.

## Attribution and licensing

The adapted written content will be licensed under Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0), matching the source document's stated licence.

Attribution will appear in all of the following places:

- A concise footer visible on every site page.
- A full Credits and Licence site page.
- A dedicated Source, attribution, and licence section in `README.md`.

The full attribution will:

- Identify Erzzy as the original reference-document author/compiler.
- Link to the original published document.
- Link to Erzzy's Ko-fi page as the source does.
- Describe the website as a reorganized derivative of the supplied PDF snapshot dated 16 July 2026.
- Link to the CC BY-NC 4.0 licence.
- Preserve named attributions in the body, including the Technical Information document by KuromiAK and the Project L'Arc guide credited to celery.

Third-party game artwork, screenshots, trademarks, and externally linked resources are excluded from the site's CC licence claim unless their own rights information expressly says otherwise. They remain subject to their respective owners' terms.

## Source mapping and completeness controls

A machine-readable or consistently structured source map will record each heading and subsection in scope, its PDF page range, and its destination document and anchor. Every source section must be represented exactly once unless the design explicitly calls for a cross-reference rather than duplicated content.

The source inventory must account for visible headings that are incomplete or missing in the PDF outline, including Run! Mecha Umamusume. It must also ensure that no content before the Gacha section is included.

The PDF's outbound-link inventory will be compared with the migrated link inventory. Repeated source links may remain repeated where their surrounding text requires them, while external documents remain external.

## Build validation

Automated validation will include:

- A Sphinx build with warnings treated as errors and `--keep-going` enabled for complete diagnostics.
- Broken internal-reference detection.
- Missing-image and missing-asset detection.
- Duplicate-anchor and malformed-MyST detection.
- Navigation-tree validation.
- Source-map coverage validation.
- Outbound-link inventory comparison.
- A check that content before the Gacha section is absent.

Sphinx's external link checker will run separately. An external URL that is already unavailable will be reported but will remain unchanged and will not block deployment. Broken internal links and missing repository assets will block deployment.

## Visual verification

Visual inspection will cover representative:

- Text-heavy pages.
- Large and complex tables.
- Image-heavy Uma review pages.
- Reorganized scenario pages.
- Credits and licence presentation.
- Desktop and mobile viewport sizes.

The review will check sidebar depth, heading hierarchy, table overflow, image sharpness, responsive behavior, breadcrumbs, previous/next navigation, and search presentation.

## Deployment flow and manual Pages gate

The deployment sequence is:

1. Create the new public repository under `Wayzer107`.
2. Push the locally verified source, build configuration, validation tooling, and GitHub Actions Pages workflow to `main`.
3. Inspect whether GitHub Pages is enabled and configured to use GitHub Actions.
4. If it is not correctly configured, stop and ask the user to select **Settings -> Pages -> Source -> GitHub Actions**.
5. Wait for the user to confirm the setting change.
6. Trigger or observe the deployment workflow only after that confirmation.
7. Verify the public Pages URL, navigation, search, styling, assets, licence links, and a representative set of internal and external links.

The project must not be described as publicly deployed until the live URL has been successfully inspected. Failed or unavailable Pages configuration will not be worked around by repeatedly triggering deployments.

## Completion criteria

The project is complete when:

- All PDF content from Gacha through Technical Information is represented according to the source map.
- The requested navigation order and scenario consolidation are implemented.
- What Uniques to Inherit and Uma Musume Reviews are standalone high-priority sections.
- External documents remain external links.
- Attribution and CC BY-NC 4.0 notices are present in the footer, site page, README, and repository licence material.
- Local builds and automated validation pass.
- Representative desktop and mobile pages pass visual inspection.
- The repository is public under `Wayzer107/uma-musume-reference`.
- GitHub Pages has been enabled by the user if required.
- The live site has been verified after successful deployment.

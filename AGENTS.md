# Repository guidance

## What lives here

This repository builds and publishes the ALM4Dataverse documentation site. Product documentation
stays in each source repository; this repository contains the shared theme, build scripts,
compatibility data, landing-page templates and publishing workflows. Maintainer and agent
instructions for the site live here.

## User documentation style

- Landing pages under `projects/<project>/templates/index.md` are user-facing entry points. Keep them
  focused on what the user can do and where to start. Do not put maintainer steps, build/release
  instructions, architecture/implementation details or maintainer-only links on landing pages; link
  to dedicated guides or reference sections instead.
- Landing-page copy must match the published source docs: headings and anchors must exist in the
  generated guide, links must point at the intended page/section, and requirements/feature claims
  must match the current README and docs. Do not promise troubleshooting or features that are not
  published.
- Use short, plain-language sections and user-benefit descriptions. Avoid unexplained acronyms,
  implementation jargon, stale marketing wording and duplicated cards that point to the same or
  wrong anchor.
- Use only screenshots copied from the source repository's real documentation images. Captions and
  gallery text must accurately describe the images actually shown; do not claim a screen is present
  when its image is not.
- Keep landing-page links to the main project documentation targeted at the release version the tool
  uses. ALM4Dataverse ToolBox reads `pptb/setup/pinned-release.json`; PowerShell ToolBox reads the
  default `ModuleVersion` from `scripts/build.ps1`. Update those readers if the source pin location
  changes and add/update validation where practical.
- Any user-facing README or example in this repository must follow the same style: accurate
  commands, current headings/anchors, no contradictory or stale instructions, and no implemented
  behavior described vaguely.

## Publishing and versioning

- When the product task map changes, place each page in `build_alm4dataverse_nav` and
  review `projects/alm4dataverse/compatibility-map.json` against the product version
  profiles. Check a current and an older source tree: no current feature should be
  stranded under More, and older builds must not link to missing pages. Keep the
  warning index and diagnostic pages together. List design notes that shouldn't be
  published in `UNPUBLISHED_PAGES` and redirect their old URLs. The product homepage should link
  directly to the two quickstarts and the task map.
- Landing templates in `projects/*/templates/` also build older releases. Wrap a section about pages
  that older releases don't have in `<!-- if path/to/page.md -->` and `<!-- endif -->`.
- The Enterprise ALM for Power Platform guide was folded into the ALM4Dataverse concept, component
  and feature pages. `projects/_retired/enterprise-alm-for-power-platform.json` gives every old page
  and heading its own new home, and assembly writes a redirect for each. When a target page or
  heading moves in the product, update the file; `validate.yml` fails if any target is missing.
  Old PDF and EPUB downloads have no replacement.
- `/` is the organisation landing page generated during assembly (`home_page_html` in
  `scripts/build.py`). `_home_features_html` puts ALM4Dataverse first and its planning pages beside it;
  the other tools come from `PROJECT_ORDER`/`HOME_PROJECT_COPY`. It uses the generic mark in
  `theme/assets/images/alm4dataverse-mark.svg`. Keep its project titles in step with the
  `PROJECTS` table (for example **Dataverse PowerShell ToolBox** in the switcher, cards and
  page titles).
- `/stable/` is the latest stable release; `/latest/` is the `main` preview; `/vX.Y.Z/` is an
  immutable release path. Projects without a stable release redirect `/stable/` to `/latest/`.
- Unversioned documentation URLs redirect to `/stable/`; links between pages stay in the selected
  version; source links point to the matching release tag. Pages removed or merged
  generate redirect pages to their new targets. Keep `LEGACY_PAGE_REDIRECTS` in `scripts/build.py`,
  `projects/_retired/` and the validation checks in step with renames and page removals.
- Older release documentation shows a notice linking to the current stable documentation and its
  GitHub release. Keep notification behavior, styles and documentation in sync when changing it.
- Floating-version entries from another origin show the shared version chooser dialog once per
  tab session for every project, with the latest stable release selected by default; immutable release paths and same-origin
  navigation do not. Keep referrer handling, dialog styling and documentation in sync when
  changing entry behavior.
- Search-engine indexing is limited to each project's current stable documentation (or `/latest/`
  until a project has a stable release). `/latest/` and older release builds must keep
  `noindex, follow`, and the assembled site must publish one root canonical `sitemap.xml`,
  `robots.txt` and custom `404.html`. Keep per-page meta descriptions, titles, social cards,
  canonical URLs, redirect handling and structured data in sync when changing the theme or
  build/assemble logic.
- Package metadata and generated release-note links in source repositories must point at the
  matching versioned docs path, not a floating URL. Update the build/theme/template/workflow code,
  README and tests together when changing publishing behavior.
- Roslyn analyzer diagnostic help links are the deliberate exception: they target the project's
  latest stable docs path (`/stable/...`) so diagnostics from any package version open the current
  explanation instead of a frozen snapshot. Rule documentation must therefore record per-version
  behavior differences in the rule page itself (a `## Version notes` section in the source docs),
  and the source repository's maintainer notes must require that every analyzer behavior change
  updates the stable rule page and its version notes. Do not remove older version details when the
  stable page moves ahead.
- Before merging a landing, template, theme or build-script change, run the local site build or
  validation workflow, check generated links/anchors and confirm no horizontal overflow or broken
  mobile navigation. Report validation and any known limitations in the PR.

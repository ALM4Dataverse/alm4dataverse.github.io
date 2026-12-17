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
- For Power Platform Enterprise ALM Bible changes, follow the source repository's `AGENTS.md` for
  the author's British English voice, implementation-tab format, page-size limits, glossary,
  anti-patterns, diagram rules and section landings. The book covers enterprise ALM in every
  chapter through three implementation routes: ALM4Dataverse, custom Azure DevOps pipelines
  and custom GitHub Actions workflows. Power Platform Pipelines, manual delivery and
  Dataverse Git integration are context and comparison only, never a fourth implementation
  route or implementation tabs. Repeated provider setup belongs in the shared standard
  implementation setup chapter, `implementation-setup.md`, linked from chapter tabs; tabs add
  only topic-specific notes and quirks. Keep the Power Platform Enterprise ALM Bible landing
  copy, navigation labels, implementation-tab description and styling, and PDF/EPUB ebook
  output in step with that source. Do not introduce an ALM4Dataverse-primary heading on
  Power Platform Enterprise ALM Bible pages; keep all three implementation tabs.

## Publishing and versioning

- `/stable/` is the latest stable release; `/latest/` is the `main` preview; `/vX.Y.Z/` is an
  immutable release path. Projects without a stable release redirect `/stable/` to `/latest/`.
  Power Platform Enterprise ALM Bible publishes only the latest stable tag and `main`, hides
  the docs version selector for this project, and defaults users to `/stable/` while keeping
  `/latest/` reachable by URL. Keep its version limits in the project configuration and
  publish workflow.
- Unversioned documentation URLs redirect to `/stable/`; links between pages stay in the selected
  version; source links point to the matching release tag.
- Older release documentation shows a notice linking to the current stable documentation and its
  GitHub release. Keep notification behavior, styles and documentation in sync when changing it.
- Search-engine indexing is limited to each project's current stable documentation (or `/latest/`
  until a project has a stable release). `/latest/` and older release builds must keep
  `noindex, follow`, and the assembled site must publish one root canonical `sitemap.xml`,
  `robots.txt` and custom `404.html`. Keep per-page meta descriptions, titles, social cards,
  canonical URLs, redirect handling and structured data in sync when changing the theme or
  build/assemble logic.
- Package metadata and generated release-note links in source repositories must point at the
  matching versioned docs path, not a floating URL. Update the build/theme/template/workflow code,
  README and tests together when changing publishing behavior.
- Before merging a landing, template, theme or build-script change, run the local site build or
  validation workflow, check generated links/anchors and confirm no horizontal overflow or broken
  mobile navigation. Report validation and any known limitations in the PR.

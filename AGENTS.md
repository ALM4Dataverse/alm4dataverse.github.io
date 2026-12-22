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
- For Enterprise ALM for Power Platform changes, follow the source repository's `AGENTS.md` for
  the author's British English voice, configuration-section format, page-size limits, glossary,
  anti-patterns, diagram rules and section landings. The guide is titled
  **Enterprise ALM for Power Platform** with subtitle **Using ALM4Dataverse**. It promotes
  ALM4Dataverse as the primary enterprise implementation route this guide uses and recommends.
  Every chapter has `## Configuring in ALM4Dataverse` containing the
  `how-alm4dataverse-approaches-this` anchor, describing what ALM4Dataverse does during
  EXPORT, BUILD and DEPLOY, then naming the guided-setup path, the specific options/values
  to set and `alm-config.psd1` underneath (short; enforced by the source checker),
  followed by `## Implementing this in your own Azure DevOps or GitHub pipelines`
  (brief, platform-specific, YAML snippets where relevant, key points only where the
  platform makes automation unrealistic), then references and related reading. There are
  no capability comparison sections; route comparison lives in the
  approach-comparison chapter's general explanation. Section landings (`pro-code-shift.md`, `foundations.md`, `delivery-pipeline.md`,
  `components-and-platforms.md`, `adjacent-technologies.md`, `operations.md`,
  `reference.md`) and reference pages (`anti-patterns.md`, `tools-and-building-blocks.md`,
  `glossary.md`) are exempt from the chapter implementation/own-pipelines contract and should
  stay focused on orientation, signposting, lookup or catalogue material. Keep the seven
  sections' intents distinct: The pro-code shift (team decisions and external coding agents),
  Foundations (decisions before tooling), Delivery lifecycle
  (the ALM4Dataverse pipeline stages), Components and platforms (component/platform
  playbooks), Adjacent technologies (non-solution technologies), Operations and security
  (supply chain, governance and operations) and Reference (anti-patterns, tools, glossary).
  Do not reintroduce the removed quick-answers, choose-a-route, separate hub or repeated
  anti-pattern detail pages; their URLs redirect through `LEGACY_PAGE_REDIRECTS`.
  Custom Azure DevOps and GitHub Actions remain alternatives with honest extension
  costs; ALM4Dataverse's own responsibilities and limits stay explicit.
  Be explicit in intro copy that Power Platform Pipelines
  and manual export/import do not fit enterprise ALM: manual export/import depends on a person,
  is non-repeatable and gives weak review, audit and evidence; Power Platform Pipelines is an
  in-product, maker-led, single-solution deployment tool with managed-target and licensing
  constraints, one development environment per solution, no multi-solution dependency builds,
  no arbitrary data, assets or hooks, no custom build logic, limited repository review and no
  cross-tenant delivery, so it suits simple single-solution cases rather than enterprise
  delivery. Keep them comparison and context only, never configuration sections or an
  implementation route, and link the source repository's `approach-comparison.md` page as the
  base comparison. Dataverse Git integration is comparison and context only where relevant.
  Setup belongs in ALM4Dataverse documentation, not in the guide: the former shared
  `implementation-setup` chapter is removed (its URL redirects to the overview), and
  configuration sections add only short topic-specific notes, quirks and
  limits linked to ALM4Dataverse detail pages — never a shared baseline link. The split of labour is strict: the guide teaches concepts,
  best practices and why (technology-independent first) plus a short ALM4Dataverse approach
  per chapter; detailed feature behaviour belongs in ALM4Dataverse product docs, linked from
  the guide, and ALM4Dataverse detail pages link back to the guide chapters for the concepts.
  Configuration sections are short notes (aim 60-120 words, hard limit 150 words
  enforced by the source checker's word count, no code blocks, config catalogues, commands or
  version numbers); never
  turn them into feature tours. Keep the Enterprise ALM for Power Platform landing page,
  navigation labels, configuration-section description and styling, and PDF/EPUB ebook output
  in step with that source. In user-facing landing, ebook and README copy, call the
  configuration guidance "Configuring in ALM4Dataverse" and the own-pipelines section
  "Implementing this in your own Azure DevOps or GitHub pipelines". Route comparison
  lives in the approach-comparison chapter; do not use tab terminology in reader-facing prose.
  Never use the words "provider" or "caller" in guide prose: name Azure DevOps or GitHub,
  the platform, or generated workflow and pipeline files as appropriate.
  The landing page's perspective note explains that the guide is written by the author of
  ALM4Dataverse and uses it as the primary route; do not restore a neutrality claim that
  contradicts the guide's stated perspective.

## Publishing and versioning

- When the product task map changes, place each page in `build_alm4dataverse_nav` and
  review `projects/alm4dataverse/compatibility-map.json` against the product version
  profiles. Check a current and an older source tree: no current feature should be
  stranded under More, and older builds must not link to missing pages. Keep the
  warning index and diagnostic pages together. The product homepage should link
  directly to the stable enterprise guide as well as the two quickstarts.
- Check that the guide overview map, navigation and ebook order agree. Preserve
  stable links in both directions and verify their meaning against the product tag,
  especially defaults, permission boundaries, preview status and recovery.

- The Enterprise ALM for Power Platform guide's landing page and PDF/EPUB labels show the
  concrete release version from `resolve_guide_version` (`VERSION` in the guide source,
  release manifest stable tag, build tag or nearest git tag), never a hard-coded edition.
  Keep the template `{{GUIDE_VERSION}}` placeholder and `build_enterprise_alm_ebooks(...,
  guide_version=...)` wiring in step. PDF links use the deep teal underlined link style so
  they stand out from body text; keep EPUB links underlined too.
- `/` is the organisation landing page generated during assembly (`home_page_html` in
  `scripts/build.py`) from `PROJECT_ORDER`/`HOME_PROJECT_COPY`, using the generic mark in
  `theme/assets/images/alm4dataverse-mark.svg`. Keep its project titles in step with the
  `PROJECTS` table (for example **Dataverse PowerShell ToolBox** and **Enterprise ALM for
  Power Platform Guide** in the switcher, cards and page titles).
- `/stable/` is the latest stable release; `/latest/` is the `main` preview; `/vX.Y.Z/` is an
  immutable release path. Projects without a stable release redirect `/stable/` to `/latest/`.
  Enterprise ALM for Power Platform publishes only the latest stable tag and `main`, hides
  the docs version selector for this project, and defaults users to `/stable/` while keeping
  `/latest/` reachable by URL. Keep its version limits in the project configuration and
  publish workflow.
- Unversioned documentation URLs redirect to `/stable/`; links between pages stay in the selected
  version; source links point to the matching release tag. Retired project prefixes, old
  ebook filenames and pages removed or merged during the restructure generate
  redirect pages to their new targets. Keep `LEGACY_PROJECT_PREFIXES`,
  `LEGACY_PAGE_REDIRECTS` and `LEGACY_EBOOK_FILENAMES` in `scripts/build.py` and the
  validation checks in step with renames and page removals.
- Older release documentation shows a notice linking to the current stable documentation and its
  GitHub release. Keep notification behavior, styles and documentation in sync when changing it.
- Floating-version entries from another origin show the shared version chooser dialog once per
  tab session for every project except the Enterprise ALM for Power Platform guide, with the
  latest stable release selected by default; immutable release paths and same-origin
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

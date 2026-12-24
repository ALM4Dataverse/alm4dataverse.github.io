# ALM4Dataverse documentation site

This repository builds and publishes the documentation site at
[alm4dataverse.github.io](https://alm4dataverse.github.io/). It contains only the shared
site theme and build tooling. Product documentation stays in its source repository.
Maintainer and agent instructions, including the user documentation style for landing
pages and published docs, are in [AGENTS.md](AGENTS.md).

| Project | Source repository | Published path |
| --- | --- | --- |
| ALM4Dataverse | [alm4dataverse/alm4dataverse](https://github.com/alm4dataverse/alm4dataverse) | `/` |
| Enterprise ALM for Power Platform Guide | [ALM4Dataverse/Enterprise-ALM-for-Power-Platform](https://github.com/ALM4Dataverse/Enterprise-ALM-for-Power-Platform) | `/enterprise-alm-for-power-platform/` |
| Rnwood.Dataverse.Data.PowerShell | [alm4dataverse/Rnwood.Dataverse.Data.PowerShell](https://github.com/alm4dataverse/Rnwood.Dataverse.Data.PowerShell) | `/powershell/` |
| Migration4Dataverse | [alm4dataverse/Migration4Dataverse](https://github.com/alm4dataverse/Migration4Dataverse) | `/migration4dataverse/` |
| ALM4Dataverse Azure DevOps Extensions | [alm4dataverse/ALM4Dataverse-AzDOExtensions](https://github.com/alm4dataverse/ALM4Dataverse-AzDOExtensions) | `/azdo-extensions/` |
| ALM4Dataverse ToolBox plugins | [alm4dataverse/ALM4Dataverse-ToolboxPlugins](https://github.com/alm4dataverse/ALM4Dataverse-ToolboxPlugins) | `/alm4dataverse-toolbox/` |
| Dataverse PowerShell ToolBox | [alm4dataverse/Rnwood.Dataverse.Data.PowerShell-ToolboxPlugins](https://github.com/alm4dataverse/Rnwood.Dataverse.Data.PowerShell-ToolboxPlugins) | `/powershell-toolbox/` |
| ALM4Dataverse.DataverseAnalyzers | [ALM4Dataverse/ALM4Dataverse.DataverseAnalyzers](https://github.com/ALM4Dataverse/ALM4Dataverse.DataverseAnalyzers) | `/dataverse-analyzers/` |
| Fake4Dataverse | [ALM4Dataverse/Fake4Dataverse](https://github.com/ALM4Dataverse/Fake4Dataverse) | `/fake4dataverse/` |

## Shared site theme

The existing project sites use the White Utility reference theme defined by
`theme/assets/stylesheets/brand.css`, `overrides/partials/header.html`,
`overrides/main.html` and `theme/assets/javascripts/site.js`. It uses light
chrome, transparent product logos displayed directly on the header surface,
compact project and version selectors, inline search with a `Ctrl+K` shortcut,
and landing pages built around guided setup, card navigation and reference
links. Project landing pages under `projects/<project>/templates/index.md`
supply their content while the shared theme keeps typography, colors, cards,
tables and diagrams consistent.

## How publishing works

The [Publish Documentation workflow](.github/workflows/publish.yml) runs on pushes to
`main`, on a schedule four times a day, and on manual dispatch. It polls the public
source repositories for recent stable tags, builds each version in a matrix, and
assembles one GitHub Pages artifact.

For each project:

- `/stable/` is the latest stable release. Projects without a stable release yet redirect
  `/stable/` to `/latest/`.
- `/latest/` is the `main` documentation preview.
- `/vX.Y.Z/` is an immutable release path for recent tags.
- `/` is the organisation landing page generated during assembly: a short title, a
  call to action for the Enterprise ALM for Power Platform Guide, and links to every
  project section. ALM4Dataverse documentation itself starts at `/stable/`; each
  project root such as `/powershell/` redirects to that project's `/stable/` path.
- Unversioned documentation URLs redirect to the matching `/stable/` page. Retired project
  prefixes (`/power-platform-alm/`) redirect to the equivalent
  `/enterprise-alm-for-power-platform/` stable, latest or unversioned page, including old
  ebook filenames, and pages moved between sections keep their old URLs redirecting.
- Older release documentation shows a notice linking to the current stable documentation
  and its GitHub release.
- Search engines only index each project's current stable documentation. `/latest/` and
  older release paths are served with `noindex, follow`, so users can still open shared links
  without those copies competing with the stable pages.
- The assembled site publishes one root `/robots.txt`, one root `/sitemap.xml` listing only
  canonical indexable pages, and a custom root `404.html` linking to each project. Redirect
  pages use absolute canonical URLs and are marked `noindex`.
- Every page has a unique meta description (from frontmatter `description` or derived from
  the first useful paragraph), duplicate-free titles, Open Graph and Twitter metadata, and
  structured `JSON-LD` data. Add repository variables `GOOGLE_SITE_VERIFICATION` and
  `BING_SITE_VERIFICATION` to emit the matching Search Console and Bing Webmaster
  verification tags.
- Links between documentation pages stay in the selected version. Source links point to
  the matching release tag.
- When a visitor opens a floating version (`/stable/` or `/latest/`) from another site,
  the shared theme shows a version chooser dialog once per tab session for every project
  except the Enterprise ALM for Power Platform guide, with the latest stable release
  selected by default. It uses `document.referrer` to distinguish external entries from
  same-site navigation; immutable `/vX.Y.Z/` pages do not prompt. Cross-origin referrer
  policies can shorten the referrer to the source host, so the dialog cannot reliably
  infer the source page's release tag.
- Toolbox pages link to the version of the main project documentation that the toolbox
  targets. ALM4Dataverse ToolBox reads `pptb/setup/pinned-release.json`; PowerShell
  ToolBox reads the default `ModuleVersion` from `scripts/build.ps1`, so the links follow
  future version changes.

**Enterprise ALM for Power Platform: Using ALM4Dataverse** is a separate branded project
with its own landing page, navigation group, palette, logo, favicon and social card. It
publishes only the latest stable tag and `main`: `/stable/` is the default entry point,
`/latest/` is reachable by URL, older tags are not built, and the docs version selector is
hidden for this project. Its content is opinionated enterprise ALM guidance for Power Apps
and Dynamics 365 rather than ALM4Dataverse product documentation. ALM4Dataverse is the
primary enterprise implementation route the guide uses and recommends. The guide is
organised into seven sections: The pro-code shift, Foundations, Delivery lifecycle,
Components and platforms, Adjacent technologies, Operations and security, and Reference.
The pro-code shift section contains plain-language briefing pages for teams moving from
low-code to pro-code with AI agents. Its non-landing pages conclude with the same short
ALM4Dataverse configuration and custom-pipeline sections as chapters. Every chapter has
`## Configuring in ALM4Dataverse` section linked to ALM4Dataverse product
documentation, followed by `## Implementing this in your own Azure DevOps or GitHub pipelines`
for custom Azure DevOps and GitHub pipelines. Section landings explain each section's intent and
reading order; reference pages are lookup material (consolidated anti-patterns, the tools
catalogue and the glossary). The guide also covers Fabric and Power BI, Azure infrastructure,
SharePoint templates and scaling across many repositories. Power Platform Pipelines and
manual export/import are comparison context only: the guide says where Pipelines is enough
and is written for releases that have outgrown it. See the
[comparison of approaches](https://alm4dataverse.github.io/enterprise-alm-for-power-platform/stable/approach-comparison/).
Follow the Enterprise ALM for Power Platform source repository's `AGENTS.md` for its
British English voice, page structure, section intent, glossary, anti-patterns and
illustration rules. The docs-site build loads its project-specific stylesheet and social
card from `theme/assets/stylesheets/brand-enterprise-alm.css` and the source repository's
`brand/` directory. The Enterprise ALM for Power Platform landing page is customised in
`projects/enterprise-alm-for-power-platform/templates/index.md`; it links to the seven
section landing pages and the generated PDF/EPUB downloads. The ebook files are produced by
`scripts/enterprise_alm_ebook.py` during the Enterprise ALM for Power Platform build and
must stay in step with the site's palette, configuration guidance and content structure.

The ALM4Dataverse project also exports compatibility information from
`setup/common/version-profiles.ps1`. Its feature pages show the versions that support a
feature, and the header **Version** selector compares a selected ALM4Dataverse
version with those ranges. The PowerShell module documentation has its own **Docs**
version selector but no compatibility selector. Its section includes the module guides
and the generated cmdlet reference from the module repository, including cmdlet syntax,
parameters and examples.

## Local preview

For a product documentation change, check the task navigation against the source
repository's Start Here page. `build_alm4dataverse_nav` omits missing optional pages
for older releases and groups individual warning pages under Configuration warnings.
Add new destinations to their task group and map version-gated features in
`projects/alm4dataverse/compatibility-map.json`. Validate the product entry point,
guide link and mobile menu on the current release and a previous tag.

From PowerShell 7.2 or newer (or a shell with Python 3 and Git):

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe scripts/build.py versions --project alm4dataverse --source-repo https://github.com/alm4dataverse/alm4dataverse.git --limit 10 --output artifacts/manifests/alm4dataverse.json
.venv/Scripts/python.exe scripts/build.py versions --project powershell --source-repo https://github.com/alm4dataverse/Rnwood.Dataverse.Data.PowerShell.git --limit 10 --output artifacts/manifests/powershell.json
```

Build one version from a local source checkout:

```powershell
.venv/Scripts/python.exe scripts/build.py build `
  --project alm4dataverse `
  --source-root ..\alm4dataverse `
  --catalog-root ..\alm4dataverse `
  --output-dir artifacts/build/alm4dataverse/latest `
  --version latest `
  --selector-version latest `
  --ref main `
  --versions-file artifacts/manifests/alm4dataverse.json `
  --site-url http://localhost:8000/latest/
```

Use `--project powershell` with the module checkout for the module section. Then
assemble the built versions with `scripts/build.py assemble --versions-dir
artifacts/build --manifests-dir artifacts/manifests --output-dir artifacts/site
--allow-missing` and serve `artifacts/site` with a static file server.

## Repository settings

Enable GitHub Pages with **GitHub Actions** as the source in this repository's settings.
The workflow requires `contents: read`, `pages: write` and `id-token: write`.

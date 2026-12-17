# ALM4Dataverse documentation site

This repository builds and publishes the documentation site at
[alm4dataverse.github.io](https://alm4dataverse.github.io/). It contains only the shared
site theme and build tooling. Product documentation stays in its source repository.
Maintainer and agent instructions, including the user documentation style for landing
pages and published docs, are in [AGENTS.md](AGENTS.md).

| Project | Source repository | Published path |
| --- | --- | --- |
| ALM4Dataverse | [alm4dataverse/alm4dataverse](https://github.com/alm4dataverse/alm4dataverse) | `/` |
| Power Platform Enterprise ALM Bible | [ALM4Dataverse/PowerPlatform-ALM-Fieldbook](https://github.com/ALM4Dataverse/PowerPlatform-ALM-Fieldbook) | `/power-platform-alm/` |
| Rnwood.Dataverse.Data.PowerShell | [alm4dataverse/Rnwood.Dataverse.Data.PowerShell](https://github.com/alm4dataverse/Rnwood.Dataverse.Data.PowerShell) | `/powershell/` |
| Migration4Dataverse | [alm4dataverse/Migration4Dataverse](https://github.com/alm4dataverse/Migration4Dataverse) | `/migration4dataverse/` |
| ALM4Dataverse Azure DevOps Extensions | [alm4dataverse/ALM4Dataverse-AzDOExtensions](https://github.com/alm4dataverse/ALM4Dataverse-AzDOExtensions) | `/azdo-extensions/` |
| ALM4Dataverse ToolBox plugins | [alm4dataverse/ALM4Dataverse-ToolboxPlugins](https://github.com/alm4dataverse/ALM4Dataverse-ToolboxPlugins) | `/alm4dataverse-toolbox/` |
| PowerShell ToolBox plugins | [alm4dataverse/Rnwood.Dataverse.Data.PowerShell-ToolboxPlugins](https://github.com/alm4dataverse/Rnwood.Dataverse.Data.PowerShell-ToolboxPlugins) | `/powershell-toolbox/` |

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
- `/` for ALM4Dataverse (and `/powershell/` for the module) redirects to that project's
  `/stable/` path.
- Unversioned documentation URLs redirect to the matching `/stable/` page.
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
- Toolbox pages link to the version of the main project documentation that the toolbox
  targets. ALM4Dataverse ToolBox reads `pptb/setup/pinned-release.json`; PowerShell
  ToolBox reads the default `ModuleVersion` from `scripts/build.ps1`, so the links follow
  future version changes.

**Power Platform Enterprise ALM Bible** is a separate branded project with its own landing
page, navigation group, palette, logo, favicon and social card. It publishes only the latest
stable tag and `main`: `/stable/` is the default entry point, `/latest/` is reachable by URL,
older tags are not built, and the docs version selector is hidden for this project. Its
content is neutral enterprise ALM guidance for Power Apps and Dynamics 365 rather than
ALM4Dataverse product documentation. Every chapter gives implementation tabs for
ALM4Dataverse, custom Azure DevOps pipelines and custom GitHub Actions workflows.
Power Platform Pipelines, manual delivery and Dataverse Git integration are context and
comparison only, never a fourth implementation route or documented in implementation
detail. The shared standard implementation setup chapter, `implementation-setup.md`, holds
the repeated provider setup baselines for the three routes; chapter tabs link to it and add
only topic-specific notes and quirks.
Follow the Power Platform Enterprise ALM Bible source repository's `AGENTS.md` for its
British English voice, page structure, implementation-tab format, glossary, anti-patterns
and illustration rules. The docs-site build loads its project-specific stylesheet and
social card from `theme/assets/stylesheets/brand-power-platform-alm.css` and the source
repository's `brand/` directory. The Power Platform Enterprise ALM Bible landing page is
customised in `projects/power-platform-alm/templates/index.md`; it links to the four section
landing pages and the generated PDF/EPUB downloads. The ebook files are produced by
`scripts/fieldbook_ebook.py` during the Power Platform Enterprise ALM Bible build and must
stay in step with the site's palette, implementation tabs and content structure.

The ALM4Dataverse project also exports compatibility information from
`setup/common/version-profiles.ps1`. Its feature pages show the versions that support a
feature, and the header **Version** selector compares a selected ALM4Dataverse
version with those ranges. The PowerShell module documentation has its own **Docs**
version selector but no compatibility selector. Its section includes the module guides
and the generated cmdlet reference from the module repository, including cmdlet syntax,
parameters and examples.

## Local preview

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

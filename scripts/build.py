#!/usr/bin/env python3
"""Build and assemble the multi-project ALM4Dataverse documentation site.

The site repository owns the shared theme, navigation and build tooling while
each product documentation source stays in its own repository. Project pages
are built from a source checkout at a specific release ref, with links pinned
to that ref and shared documentation links kept within the selected version.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import unquote

DEFAULT_SITE_URL = "https://alm4dataverse.github.io/"
DEFAULT_SOCIAL_IMAGE_URL = "https://alm4dataverse.github.io/stable/assets/images/logo.png"

# Retired project prefixes stay reachable through generated client-side redirects.
LEGACY_PROJECT_PREFIXES = {
    "power-platform-alm": "enterprise-alm-for-power-platform",
}
# Pages moved within a project keep their old unversioned, stable and latest URLs working.
# Design notes kept beside the product docs for contributors. They describe plans, not the
# released product, so the site doesn't publish them; links to them go to the source file.
UNPUBLISHED_PAGES = {
    "alm4dataverse": {
        "development/platform-cli-plan.md",
        "development/powerbi-fabric-integration-plan.md",
    },
}
LEGACY_PAGE_REDIRECTS = {
    "alm4dataverse": {
        "concepts/static-analysis": "setup/static-analysis",
        "development/platform-cli-plan": "cli/overview",
        "development/powerbi-fabric-integration-plan": "usage/powerbi-fabric",
        "development/powershell": "start-here",
        "development/setup-e2e": "start-here",
        "maintainers": "start-here",
        "setup/assets-and-hooks": "usage/writing-hooks",
        "setup/azdo-automated-setup": "setup/automated-setup",
        "setup/cmr": "usage/copilot-managed-runtime-apps",
        "setup/data-configuration": "usage/versioning-configuration-data",
        "setup/deployment-assurance": "usage/deployment-assurance",
        "setup/environment-value-sources": "usage/environment-value-sources",
        "setup/fabric": "usage/powerbi-fabric",
        "setup/github-setup": "setup/automated-setup",
        "setup/infrastructure-modules": "usage/adding-azure-resources",
        "setup/launcher-integration": "start-here",
        "setup/playwright-tests": "usage/adding-ui-tests",
        "setup/provider-limitations": "setup/platform-limitations",
        "setup/security-assignments": "usage/security-assignments",
        "setup/shared-repository-updates": "usage/updating",
        "setup/sharepoint-pnp": "usage/sharepoint-pnp-templates",
    },
    "enterprise-alm-for-power-platform": {
        "adjacent-technologies": "components/outside-dataverse",
        "adjacent/azure-infrastructure": "components/outside-dataverse",
        "adjacent/fabric-and-power-bi": "components/outside-dataverse",
        "adjacent/sharepoint-pnp-templates": "components/outside-dataverse",
        "adjacent/sharepoint-templates": "components/outside-dataverse",
        "anti-patterns/approval-after-deployment": "anti-patterns",
        "anti-patterns/broad-long-lived-credentials": "anti-patterns",
        "anti-patterns/desktop-zip-releases": "anti-patterns",
        "anti-patterns/editing-production-directly": "anti-patterns",
        "anti-patterns/giant-or-uncontrolled-solutions": "anti-patterns",
        "anti-patterns/rebuilding-for-every-environment": "anti-patterns",
        "anti-patterns/solutions-only-thinking": "anti-patterns",
        "anti-patterns/successful-import-as-working-release": "anti-patterns",
        "anti-patterns/target-values-and-secrets-in-git": "anti-patterns",
        "anti-patterns/unmanaged-customizations-downstream": "anti-patterns",
        "approaches": "approach-comparison",
        "approvals-recovery": "approvals-and-promotion",
        "artifact-management": "build-process",
        "artifacts/azure-infrastructure": "components/outside-dataverse",
        "artifacts/code-apps": "components/code-components",
        "artifacts/configuration-reference-data": "data-assets-hooks",
        "artifacts/custom-connectors": "components/custom-connectors",
        "artifacts/deployment-hooks-scripts": "data-assets-hooks",
        "artifacts/desktop-flows-rpa": "components/desktop-flows",
        "artifacts/environment-settings-secrets": "settings-and-secrets",
        "artifacts/plugins-controls-identities": "components/code-components",
        "artifacts/power-pages-sites": "components/power-pages",
        "artifacts/release-artifacts-evidence": "build-process",
        "artifacts/security-roles-assignments": "deployment-identities",
        "artifacts/sharepoint-templates": "components/outside-dataverse",
        "artifacts/solution-layers-and-component-inclusion": "solution-layers",
        "artifacts/solutions-and-packages": "solutions",
        "artifacts/web-resources-frontend": "components/code-components",
        "assessing-an-existing-process": "principles",
        "branches-and-reviews": "source-control",
        "branching-strategies": "solutions",
        "build-and-artifacts": "build-process",
        "choose-a-route": "overview",
        "choosing-an-approach": "approach-comparison",
        "components-and-platforms": "overview",
        "composing-delivery-actions": "your-own-pipelines",
        "connections-and-connection-references": "settings-and-secrets",
        "copilot-harness-quirks": "components/copilot-studio",
        "copilot-managed-runtime": "components/copilot-managed-runtime",
        "copilot-studio-agents": "components/copilot-studio",
        "copilot-studio-environments-and-source-control": "components/copilot-studio",
        "copilot-studio-harnesses": "components/copilot-studio",
        "core-principles": "principles",
        "data-assets-approaches": "data-assets-hooks",
        "data-movement-principles": "data-migration-and-reconciliation",
        "dataverse-for-teams": "overview",
        "delivery-pipeline": "release-story",
        "dependencies-and-pinning": "release-supply-chain",
        "deployment-settings": "settings-and-secrets",
        "environments-and-solutions": "environment-topology",
        "foundations": "overview",
        "implementation-setup": "overview",
        "migration-rehearsal-and-reconciliation": "data-migration-and-reconciliation",
        "operations": "governance-and-operations",
        "operations-and-reference": "governance-and-operations",
        "power-apps-canvas": "components/canvas-apps",
        "power-automate-cloud-flows": "components/cloud-flows",
        "power-platform-dataflows": "components/dataflows",
        "pro-code-shift": "moving-to-pro-code",
        "pro-code/identity-and-trust": "ai-agents-in-delivery",
        "pro-code/release-and-team-model": "moving-to-pro-code",
        "pro-code/review-and-quality": "ai-agents-in-delivery",
        "pro-code/security-with-ai-agents": "ai-agents-in-delivery",
        "pro-code/skills-and-support": "moving-to-pro-code",
        "pro-code/source-of-truth": "source-control",
        "pro-code/why-pro-code-with-ai-agents": "moving-to-pro-code",
        "quick-answers": "overview",
        "reference": "overview",
        "release-cadence-and-feature-flags": "approvals-and-promotion",
        "repository-structure": "source-control",
        "security-governance": "release-supply-chain",
        "solutions-and-branching": "solutions",
        "test-data-and-quality-gates": "testing-validation",
        "testing-strategy": "testing-validation",
        "tools-and-building-blocks": "your-own-pipelines",
    },
}
LEGACY_EBOOK_FILENAMES = {
    "enterprise-alm-for-power-platform": {
        "power-platform-enterprise-alm-bible.pdf": "enterprise-alm-for-power-platform.pdf",
        "power-platform-enterprise-alm-bible.epub": "enterprise-alm-for-power-platform.epub",
    },
}

SITE_ROOT = Path(__file__).resolve().parents[1]
PROJECT_ORDER = [
    "alm4dataverse",
    "enterprise-alm-for-power-platform",
    "powershell",
    "migration4dataverse",
    "azdo-extensions",
    "alm4dataverse-toolbox",
    "powershell-toolbox",
    "dataverse-analyzers",
    "fake4dataverse",
]
PROJECTS: dict[str, dict[str, Any]] = {
    "alm4dataverse": {
        "id": "alm4dataverse",
        "site_name": "ALM4Dataverse",
        "switcher_title": "ALM4Dataverse",
        "prefix": "",
        "repository": "alm4dataverse/alm4dataverse",
        "docs_path": "docs",
        "tag_pattern": r"^v\d+\.\d+\.\d+(?:\.\d+)?$",
        "has_compatibility": True,
        "logo_path": "logo.png",
        "logo_wordmark": True,
        "seo_title": "ALM4Dataverse documentation - Dataverse ALM with GitHub Actions or Azure DevOps",
        "seo_description": "Source-controlled application lifecycle management for Microsoft Dataverse, using Azure DevOps or GitHub Actions.",
        "seo_operating_system": "Windows, Linux, macOS",
    },
    "enterprise-alm-for-power-platform": {
        "id": "enterprise-alm-for-power-platform",
        "site_name": "Enterprise ALM for Power Platform Guide",
        "switcher_title": "Enterprise ALM for Power Platform Guide",
        "prefix": "enterprise-alm-for-power-platform",
        "repository": "ALM4Dataverse/Enterprise-ALM-for-Power-Platform",
        "docs_path": "docs",
        "tag_pattern": r"^v\d+\.\d+\.\d+$",
        "has_compatibility": False,
        "logo_path": "brand/logo.png",
        "favicon_path": "brand/favicon.svg",
        "social_image_path": "brand/social-card.png",
        "brand_css": "assets/stylesheets/brand-enterprise-alm.css",
        "version_selector": False,
        "stable_version_limit": 1,
        "seo_title": "Enterprise ALM for Power Platform Guide - Using ALM4Dataverse",
        "seo_description": "Enterprise ALM for Power Platform: Using ALM4Dataverse. Principles, environments, builds, delivery, testing, recovery and ALM4Dataverse implementation guidance.",
        "seo_operating_system": "Web",
    },
    "powershell": {
        "id": "powershell",
        "site_name": "Dataverse PowerShell",
        "switcher_title": "Dataverse PowerShell",
        "prefix": "powershell",
        "repository": "alm4dataverse/Rnwood.Dataverse.Data.PowerShell",
        "docs_path": "docs",
        "tag_pattern": r"^(?:v)?\d+\.\d+\.\d+$",
        "has_compatibility": False,
        "logo_path": "logo.png",
        "logo_wordmark": True,
        "favicon_path": "icon_32.png",
        "rename_readmes": True,
        "root_readme_page": None,
        "seo_title": "Dataverse PowerShell documentation - Automate Microsoft Dataverse",
        "seo_description": "A PowerShell module for connecting to Microsoft Dataverse to query and update data, solutions and customizations.",
        "seo_operating_system": "Windows, Linux, macOS",
    },
    "migration4dataverse": {
        "id": "migration4dataverse",
        "site_name": "Migration4Dataverse",
        "switcher_title": "Migration4Dataverse",
        "prefix": "migration4dataverse",
        "repository": "alm4dataverse/Migration4Dataverse",
        "docs_path": "docs",
        "tag_pattern": r"^v\d+\.\d+\.\d+$",
        "has_compatibility": False,
        "logo_path": "assets/logo.png",
        "rename_readmes": True,
        "root_readme_page": "overview.md",
        "seo_title": "Migration4Dataverse documentation - Migrate data to Microsoft Dataverse",
        "seo_description": "A flexible, fast migration engine optimized for Microsoft Dataverse.",
        "seo_operating_system": "Windows, Linux, macOS",
    },
    "azdo-extensions": {
        "id": "azdo-extensions",
        "site_name": "ALM4Dataverse Azure DevOps Extensions",
        "switcher_title": "ALM4Dataverse Azure DevOps Extensions",
        "prefix": "azdo-extensions",
        "repository": "alm4dataverse/ALM4Dataverse-AzDOExtensions",
        "docs_path": "",
        "tag_pattern": r"^v\d+\.\d+\.\d+$",
        "has_compatibility": False,
        "logo_path": "images/extension-icon.png",
        "favicon_path": "images/extension-icon.png",
        "seo_title": "Azure DevOps Extensions for ALM4Dataverse",
        "seo_description": "Azure DevOps tasks for ALM4Dataverse with modern authentication support and Azure SDK integration.",
        "seo_operating_system": "Web",
    },
    "alm4dataverse-toolbox": {
        "id": "alm4dataverse-toolbox",
        "site_name": "ALM4Dataverse Setup and Dashboard",
        "switcher_title": "ALM4Dataverse ToolBox",
        "prefix": "alm4dataverse-toolbox",
        "repository": "alm4dataverse/ALM4Dataverse-ToolboxPlugins",
        "docs_path": "docs",
        "root_readme_source": "README.md",
        "root_readme_target": "guide.md",
        "tag_pattern": r"^v\d+\.\d+\.\d+$",
        "min_version": "1.30.0",
        "has_compatibility": False,
        "logo_path": "docs/images/xrmtoolbox-icon.png",
        "favicon_path": "docs/images/xrmtoolbox-icon.png",
        "seo_title": "ALM4Dataverse Setup and Dashboard - Power Platform ToolBox and XrmToolBox",
        "seo_description": "Set up ALM4Dataverse projects and open their project dashboard inside Power Platform ToolBox or XrmToolBox.",
        "seo_operating_system": "Windows",
    },
    "powershell-toolbox": {
        "id": "powershell-toolbox",
        "site_name": "Dataverse PowerShell ToolBox",
        "switcher_title": "Dataverse PowerShell ToolBox",
        "prefix": "powershell-toolbox",
        "repository": "alm4dataverse/Rnwood.Dataverse.Data.PowerShell-ToolboxPlugins",
        "docs_path": "docs",
        "root_readme_source": "README.md",
        "root_readme_target": "guide.md",
        "tag_pattern": r"^v\d+\.\d+\.\d+$",
        "has_compatibility": False,
        "logo_path": "pptb/powershell-workspace/public/icon/module.svg",
        "seo_title": "Dataverse PowerShell ToolBox documentation - Script Dataverse in ToolBox",
        "seo_description": "Write and run PowerShell scripts against Dataverse inside Power Platform ToolBox or XrmToolBox on Windows.",
        "seo_operating_system": "Windows",
    },
    "dataverse-analyzers": {
        "id": "dataverse-analyzers",
        "site_name": "ALM4Dataverse.DataverseAnalyzers",
        "switcher_title": "ALM4Dataverse.DataverseAnalyzers",
        "prefix": "dataverse-analyzers",
        "repository": "ALM4Dataverse/ALM4Dataverse.DataverseAnalyzers",
        "docs_path": "docs",
        "tag_pattern": r"^v\d+\.\d+\.\d+$",
        "has_compatibility": False,
        "logo_path": "logo.svg",
        "logo_wordmark": True,
        "favicon_path": "icon.svg",
        "seo_title": "ALM4Dataverse.DataverseAnalyzers documentation - Roslyn and ESLint analyzers for Microsoft Dataverse",
        "seo_description": "Roslyn analyzers and an ESLint preset for Microsoft Dataverse plug-ins, workflows and JavaScript, TypeScript, React or .NET client applications.",
        "seo_operating_system": "Windows, Linux, macOS",
    },
    "fake4dataverse": {
        "id": "fake4dataverse",
        "site_name": "Fake4Dataverse",
        "switcher_title": "Fake4Dataverse",
        "prefix": "fake4dataverse",
        "repository": "ALM4Dataverse/Fake4Dataverse",
        "docs_path": "docs",
        "tag_pattern": r"^v\d+\.\d+\.\d+$",
        "has_compatibility": False,
        "logo_path": "logo.png",
        "favicon_path": "logo.svg",
        "seo_title": "Fake4Dataverse documentation - Fake IOrganizationService for Dataverse tests",
        "seo_description": "An in-memory fake IOrganizationService for unit testing Dataverse and Dynamics 365 applications without a live connection.",
        "seo_operating_system": "Windows, Linux, macOS",
    },
}
ALERT_TYPES = {
    "NOTE": "note",
    "TIP": "tip",
    "IMPORTANT": "info",
    "WARNING": "warning",
    "CAUTION": "danger",
}


def run(args: list[str], cwd: Path | None = None, env: dict[str, str] | None = None, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        args,
        cwd=str(cwd) if cwd else None,
        env=env,
        text=True,
        encoding="utf-8",
        errors="replace",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if check and result.returncode != 0:
        raise RuntimeError(
            f"Command failed ({result.returncode}): {' '.join(args)}\n{result.stdout}\n{result.stderr}"
        )
    return result


def read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8-sig") as handle:
        return json.load(handle)


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(value, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def parse_version(value: str) -> tuple[int, ...]:
    parts = value.lstrip("v").split(".")
    numbers: list[int] = []
    for part in parts:
        try:
            numbers.append(int(part))
        except ValueError:
            return ()
    return tuple(numbers)


def resolve_guide_version(version: str, source_root: Path, version_manifest: dict[str, Any]) -> str:
    """Return the concrete guide release version for landing and ebook labels."""
    def tidy(value: object) -> str:
        match = re.fullmatch(r"v?(\d+\.\d+(?:\.\d+)?)", str(value or "").strip())
        return match.group(1) if match else ""

    resolved = tidy(version)
    if resolved:
        return resolved
    version_file = source_root / "VERSION"
    if version_file.is_file():
        resolved = tidy(version_file.read_text(encoding="utf-8").strip())
        if resolved:
            return resolved
    result = run(["git", "-C", str(source_root), "describe", "--tags", "--abbrev=0"], check=False)
    if result.returncode == 0:
        resolved = tidy(result.stdout)
        if resolved:
            return resolved
    resolved = tidy(version_manifest.get("stable"))
    if resolved:
        return resolved
    return version


def normalize_version_slug(project_id: str, tag: str) -> str:
    if project_id == "powershell":
        return "v" + tag.lstrip("v")
    return tag


def discover_stable_tags(project_id: str, source_repo: str) -> list[tuple[tuple[int, ...], str, str]]:
    project = PROJECTS[project_id]
    pattern = re.compile(str(project["tag_pattern"]))
    source_path = Path(source_repo)
    tags: list[str] = []
    if source_path.exists():
        result = run(["git", "-C", str(source_path), "tag", "--list"], check=False)
        if result.returncode == 0:
            tags = [line.strip() for line in result.stdout.splitlines() if line.strip()]
    else:
        result = run(["git", "ls-remote", "--tags", "--refs", source_repo], check=False)
        if result.returncode == 0:
            for line in result.stdout.splitlines():
                match = re.search(r"refs/tags/(.+)$", line.strip())
                if match:
                    tags.append(match.group(1))
    min_version = parse_version(str(project.get("min_version", ""))) if project.get("min_version") else ()
    by_slug: dict[str, str] = {}
    for tag in tags:
        if not pattern.fullmatch(tag):
            continue
        slug = normalize_version_slug(project_id, tag)
        if min_version and parse_version(slug) < min_version:
            continue
        # A repository can carry both vX.Y.Z and X.Y.Z tags for the same release.
        # Prefer the unprefixed release tag when both exist.
        if slug not in by_slug or (by_slug[slug].startswith("v") and not tag.startswith("v")):
            by_slug[slug] = tag
    discovered: list[tuple[tuple[int, ...], str, str]] = []
    for slug, tag in by_slug.items():
        version = parse_version(slug)
        if version:
            discovered.append((version, tag, slug))
    return discovered


def build_versions_manifest(project_id: str, source_repo: str, limit: int) -> dict[str, Any]:
    project = PROJECTS[project_id]
    project_limit = project.get("stable_version_limit")
    if project_limit is not None:
        limit = min(limit, int(project_limit))
    tags = sorted(discover_stable_tags(project_id, source_repo), key=lambda item: item[0], reverse=True)
    recent = tags[: max(0, limit)]
    stable_slug = recent[0][2] if recent else None

    latest_title = "Main (preview)" if stable_slug else "Latest (main)"
    builds: list[dict[str, Any]] = [
        {
            "project": project_id,
            "sourceRepository": project["repository"],
            "version": "latest",
            "title": latest_title,
            "ref": "main",
            "selectorVersion": "latest",
        }
    ]
    selector: list[dict[str, str]] = []
    if stable_slug:
        selector.append({"version": "stable", "title": f"Latest stable ({stable_slug})"})
    selector.append({"version": "latest", "title": latest_title})
    for index, (_, tag, slug) in enumerate(recent):
        selector_version = "stable" if index == 0 else slug
        builds.append(
            {
                "project": project_id,
                "sourceRepository": project["repository"],
                "version": slug,
                "title": slug,
                "ref": tag,
                "selectorVersion": selector_version,
            }
        )
        if index > 0:
            selector.append({"version": slug, "title": slug})
    return {
        "project": project_id,
        "sourceRepository": project["repository"],
        "stable": stable_slug,
        "selector": selector,
        "builds": builds,
    }


def export_compatibility(site_root: Path, catalog_root: Path, output_path: Path) -> Path:
    profiles_script = catalog_root / "setup/common/version-profiles.ps1"
    export_script = site_root / "scripts/Export-DocsVersionProfiles.ps1"
    pwsh = shutil.which("pwsh") or shutil.which("powershell")
    if not pwsh:
        raise RuntimeError("PowerShell is required to export the version profile catalog.")
    run(
        [
            pwsh,
            "-NoLogo",
            "-NoProfile",
            "-File",
            str(export_script),
            "-ProfilesPath",
            str(profiles_script),
            "-OutputPath",
            str(output_path),
        ]
    )
    return output_path


def project_title(profile: dict[str, Any]) -> str:
    if profile.get("floating"):
        return "Latest (main / stable)"
    return str(profile["label"])


def read_version_manifest(manifest_path: str | None) -> dict[str, Any]:
    if not manifest_path:
        return {}
    path = Path(manifest_path)
    if not path.is_file():
        return {}
    loaded = read_json(path)
    return loaded if isinstance(loaded, dict) else {}


def prepare_versions(manifest_path: str | None, fallback_version: str) -> list[dict[str, str]]:
    if manifest_path:
        loaded = read_json(Path(manifest_path))
        if isinstance(loaded, dict):
            if "selector" in loaded:
                loaded = loaded["selector"]
            elif "versions" in loaded:
                loaded = loaded["versions"]
        if isinstance(loaded, list):
            versions = []
            for item in loaded:
                versions.append(
                    {
                        "version": str(item["version"]),
                        "title": str(item.get("title", item["version"])),
                    }
                )
            if versions:
                return versions
    return [{"version": fallback_version, "title": fallback_version}]


def rewrite_links(
    text: str,
    rel_path: str,
    source_root: Path,
    repository: str,
    ref: str,
    staged_docs: Path | None = None,
    project_id: str = "",
) -> str:
    docs_root = (source_root / "docs").resolve()
    source_resolved = source_root.resolve()
    page_dir = (docs_root / rel_path).parent
    link_pattern = re.compile(r"(!?\[[^\]]*\]\()([^)]+)(\))")

    def remote_url(resolved: Path) -> str | None:
        try:
            relative_repo = resolved.relative_to(source_resolved)
        except ValueError:
            return None
        kind = "tree" if resolved.is_dir() else "blob"
        return f"https://github.com/{repository}/{kind}/{ref}/{relative_repo.as_posix()}"

    def staged_relative_link(target_rel: str) -> str:
        current_dir = Path(rel_path).parent
        return os.path.relpath(target_rel, current_dir).replace("\\", "/")

    def project_link_rewrite(decoded_target: str, fragment: str, query: str, has_query: bool, has_fragment: bool) -> str | None:
        if staged_docs is None:
            return None
        normalized = decoded_target.replace("\\", "/")
        if project_id in {"alm4dataverse-toolbox", "powershell-toolbox"}:
            without_prefix = normalized[2:] if normalized.startswith("./") else normalized
            if without_prefix.startswith("docs/"):
                target_rel = without_prefix[len("docs/") :]
                target_path = staged_docs / target_rel
                if target_path.exists():
                    rewritten = staged_relative_link(target_rel)
                    if has_query:
                        rewritten += f"?{query}"
                    if has_fragment:
                        rewritten += f"#{fragment}"
                    return rewritten
        if project_id in {"powershell", "migration4dataverse"}:
            resolved = (page_dir / decoded_target).resolve()
            try:
                rel_docs = resolved.relative_to(docs_root).as_posix()
            except ValueError:
                rel_docs = ""
            if rel_docs:
                if rel_docs == "README.md" and project_id == "migration4dataverse":
                    target_rel = "overview.md"
                elif rel_docs.lower().endswith("readme.md"):
                    parent = Path(rel_docs).parent.as_posix()
                    target_rel = f"{parent}/index.md" if parent != "." else "index.md"
                else:
                    target_rel = ""
                if target_rel and (staged_docs / target_rel).exists():
                    rewritten = staged_relative_link(target_rel)
                    if has_query:
                        rewritten += f"?{query}"
                    if has_fragment:
                        rewritten += f"#{fragment}"
                    return rewritten
        if project_id != "powershell":
            return None
        if rel_path.startswith("cmdlets/") and not normalized.startswith(("../", "/")):
            target_file = staged_docs / "cmdlets" / normalized
            if target_file.exists():
                return normalized
        marker = "Rnwood.Dataverse.Data.PowerShell/docs/"
        if marker in normalized:
            rest = normalized.split(marker, 1)[1].lstrip("/")
            target_rel = f"cmdlets/{rest}" if rest else "cmdlets/"
            if not rest:
                target_rel = "cmdlets/index.md"
            rewritten = staged_relative_link(target_rel)
            if has_query:
                rewritten += f"?{query}"
            if has_fragment:
                rewritten += f"#{fragment}"
            return rewritten
        if rel_path.startswith("cmdlets/") and normalized.startswith("../../docs/"):
            rest = normalized[len("../../docs/") :]
            target_rel = rest or "index.md"
            rewritten = staged_relative_link(target_rel)
            if has_query:
                rewritten += f"?{query}"
            if has_fragment:
                rewritten += f"#{fragment}"
            return rewritten
        if rel_path.startswith("cmdlets/") and normalized.startswith("../../README.md"):
            resolved = (source_resolved / "README.md").resolve()
            url = remote_url(resolved)
            if url:
                if has_query:
                    url += f"?{query}"
                if has_fragment:
                    url += f"#{fragment}"
                return url
        return None

    def replace(match: re.Match[str]) -> str:
        prefix, target, suffix = match.groups()
        stripped = target.strip()
        if not stripped or stripped.startswith(("http://", "https://", "mailto:", "#", "//", "data:")):
            return match.group(0)
        if stripped.startswith("<") and stripped.endswith(">"):
            stripped = stripped[1:-1]
        title = ""
        if " " in stripped:
            candidate, remainder = stripped.split(" ", 1)
            if remainder.strip().startswith('"') or remainder.strip().startswith("'"):
                stripped = candidate
                title = " " + remainder.strip()
        path_part, hash_separator, fragment = stripped.partition("#")
        path_only, query_separator, query = path_part.partition("?")
        if not path_only:
            return match.group(0)
        decoded = unquote(path_only)
        rewritten_project_link = project_link_rewrite(
            decoded,
            fragment,
            query,
            bool(query_separator),
            bool(hash_separator),
        )
        if rewritten_project_link is not None:
            return f"{prefix}{rewritten_project_link}{title}{suffix}"
        resolved = (page_dir / decoded).resolve()
        try:
            docs_target = resolved.relative_to(docs_root).as_posix()
            if resolved.exists() and docs_target not in UNPUBLISHED_PAGES.get(project_id, set()):
                return match.group(0)
        except ValueError:
            pass
        # Some imported documentation trees use repository-root paths without enough
        # parent segments. Try that form before leaving a link untouched.
        if not resolved.exists():
            candidate = (source_resolved / decoded.lstrip("/")).resolve()
            url = remote_url(candidate)
            if url:
                if query_separator:
                    url += f"?{query}"
                if hash_separator:
                    url += f"#{fragment}"
                return f"{prefix}{url}{title}{suffix}"
        url = remote_url(resolved)
        if not url:
            return match.group(0)
        if query_separator:
            url += f"?{query}"
        if hash_separator:
            url += f"#{fragment}"
        return f"{prefix}{url}{title}{suffix}"

    return link_pattern.sub(replace, text)


def transform_markdown(
    text: str,
    rel_path: str,
    source_root: Path,
    repository: str,
    ref: str,
    staged_docs: Path | None = None,
    project_id: str = "",
) -> str:
    lines = text.splitlines()
    output: list[str] = []
    index = 0
    in_fence = False
    fence_marker = ""
    fence_lang = ""
    fence_lines: list[str] = []
    alert_pattern = re.compile(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$")

    while index < len(lines):
        line = lines[index]
        fence_match = re.match(r"^(\s*)(`{3,}|~{3,})(.*)$", line)
        if not in_fence and fence_match:
            in_fence = True
            fence_marker = fence_match.group(2)
            fence_lang = fence_match.group(3).strip().lower()
            fence_lines = [line]
            index += 1
            continue
        if in_fence:
            fence_lines.append(line)
            closing = re.match(r"^\s*" + re.escape(fence_marker[0]) + r"{" + str(len(fence_marker)) + r",}\s*$", line)
            if closing:
                in_fence = False
                original = "\n".join(fence_lines)
                if fence_lang == "mermaid":
                    body = "\n".join(fence_lines[1:-1])
                    output.append('<pre class="mermaid">' + html.escape(body, quote=False) + "</pre>")
                else:
                    output.append(original)
                fence_lines = []
            index += 1
            continue

        alert_match = alert_pattern.match(line)
        if alert_match:
            alert_type = ALERT_TYPES[alert_match.group(1)]
            body_lines: list[str] = []
            index += 1
            while index < len(lines):
                next_line = lines[index]
                quote_match = re.match(r"^>\s?(.*)$", next_line)
                if quote_match:
                    body_lines.append(quote_match.group(1))
                    index += 1
                    continue
                if next_line.strip() == "" and index + 1 < len(lines) and re.match(r"^>\s?", lines[index + 1]):
                    body_lines.append("")
                    index += 1
                    continue
                break
            while body_lines and not body_lines[-1].strip():
                body_lines.pop()
            output.append(f"!!! {alert_type}")
            for body_line in body_lines:
                rewritten_body = rewrite_links(
                    body_line, rel_path, source_root, repository, ref, staged_docs, project_id
                )
                output.append("    " + rewritten_body if rewritten_body else "    ")
            continue

        output.append(
            rewrite_links(line, rel_path, source_root, repository, ref, staged_docs, project_id)
        )
        index += 1

    if in_fence:
        output.append("\n".join(fence_lines))
    return "\n".join(output) + "\n"


def display_label(value: str) -> str:
    return value[:1].upper() + value[1:] if value else value


def capability_ranges(capability: dict[str, Any]) -> list[str]:
    ranges = capability.get("ranges")
    if isinstance(ranges, list) and ranges:
        labels = [str(item.get("label", "")).strip() for item in ranges if isinstance(item, dict)]
        labels = [label for label in labels if label]
        if labels:
            return labels
    first = capability.get("firstSupported")
    return [f"{first}+"] if first else ["Not available"]


def generate_compatibility_page(
    compatibility: dict[str, Any],
    template: str,
    repository: str,
    ref: str,
    profiles_available_in_source: bool,
) -> str:
    profiles = compatibility.get("profiles", [])
    capabilities = compatibility.get("capabilities", [])
    pinned_profiles = sorted(
        [profile for profile in profiles if not profile.get("floating")],
        key=lambda item: parse_version(str(item.get("label", "v0"))),
    )
    visible_capabilities = [capability for capability in capabilities if capability.get("id") != "core"]
    feature_capabilities = sorted(
        [capability for capability in visible_capabilities if not capability.get("core")],
        key=lambda item: (parse_version(str(item.get("firstSupported") or "v99")), item.get("label", "")),
    )
    core_capabilities = sorted(
        [capability for capability in visible_capabilities if capability.get("core")],
        key=lambda item: item.get("label", ""),
    )

    rows: list[str] = []
    for capability in feature_capabilities:
        capability_id = html.escape(str(capability["id"]))
        label = html.escape(display_label(str(capability["label"])))
        range_badges = "".join(
            f'<span class="alm-range-pill">{html.escape(label_text)}</span>'
            for label_text in capability_ranges(capability)
        )
        rows.append(
            f'<tr data-capability="{capability_id}">'
            f'<td class="alm-range-table__name">{label}</td>'
            f'<td class="alm-range-table__versions">{range_badges}</td>'
            f'<td class="alm-range-table__status"><span class="alm-range-status" data-status-for="{capability_id}">&ndash;</span></td>'
            "</tr>"
        )
    content = [
        '<div class="alm-range-table-wrap">',
        '<table class="alm-range-table">',
        '<thead><tr><th scope="col">Feature</th><th scope="col">Available in</th><th scope="col">In this version</th></tr></thead>',
        "<tbody>",
        *rows,
        "</tbody>",
        "</table>",
        "</div>",
    ]
    if core_capabilities:
        core_labels = [display_label(str(item["label"])) for item in core_capabilities]
        core_ranges: list[str] = []
        for capability in core_capabilities:
            for label_text in capability_ranges(capability):
                if label_text not in core_ranges:
                    core_ranges.append(label_text)
        core_range_label = " / ".join(core_ranges) if core_ranges else "all listed versions"
        content.extend(
            [
                '<div class="alm-core-card">',
                '<div class="alm-core-card__head">',
                "<h3>Included in every listed version</h3>",
                f'<span class="alm-range-pill alm-range-pill--core">{html.escape(core_range_label)}</span>',
                "</div>",
                "<p>These features are available in every supported version:</p>",
                '<div class="alm-core-list">',
                *[f'<span class="alm-core-chip">{html.escape(label)}</span>' for label in core_labels],
                "</div>",
                "</div>",
            ]
        )
    profiles_ref = ref if profiles_available_in_source else "main"
    profiles_url = f"https://github.com/{repository}/blob/{profiles_ref}/setup/common/version-profiles.ps1"
    rendered = template.replace("{{COMPATIBILITY_CONTENT}}", "\n".join(content))
    return rendered.replace("{{VERSION_PROFILES_URL}}", profiles_url)


def format_list(items: list[str]) -> str:
    if not items:
        return ""
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} or {items[1]}"
    return ", ".join(items[:-1]) + f" or {items[-1]}"


def page_banner_html(capabilities_for_page: list[str], compatibility: dict[str, Any], relative_prefix: str) -> str:
    capability_by_id = {item["id"]: item for item in compatibility.get("capabilities", [])}
    mapped = [capability_by_id[item] for item in capabilities_for_page if item in capability_by_id]
    non_core = [item for item in mapped if not item.get("core")]
    if not non_core:
        return ""
    highest_first = max((item.get("firstSupported") or "" for item in non_core), key=lambda value: parse_version(value))
    labels = [display_label(str(item["label"])) for item in non_core]
    first_versions = sorted({str(item.get("firstSupported")) for item in non_core if item.get("firstSupported")})
    if not first_versions:
        # Capabilities that only exist in a floating profile have no fixed first
        # release to name yet; skip the banner instead of failing the build.
        return ""
    profiles = compatibility.get("profiles", [])
    pinned = [profile for profile in profiles if not profile.get("floating")]
    if len(non_core) == 1:
        requirement_text = f"Available in {first_versions[0]} and later."
    else:
        requirement_text = f"{format_list(labels)} are available from {format_list(first_versions)}."
    unavailable_profiles = [
        str(profile["label"])
        for profile in pinned
        if not all(item["id"] in profile.get("capabilities", []) for item in non_core)
    ]
    unavailable_text = f" Not available in {format_list(unavailable_profiles)}." if unavailable_profiles else ""
    link_href = f"{relative_prefix}compatibility/"
    return (
        f'<div class="alm-compat-banner" data-capabilities="{html.escape(",".join(str(item["id"]) for item in non_core))}">\n'
        '  <span class="alm-compat-banner__icon" aria-hidden="true">i</span>\n'
        '  <div class="alm-compat-banner__body">\n'
        f'    <div class="alm-compat-banner__title">Requires ALM4Dataverse {html.escape(highest_first)} or later</div>\n'
        f'    <div class="alm-compat-banner__text">{html.escape(requirement_text + unavailable_text)} '
        f'<a href="{link_href}">See version support</a>.</div>\n'
        "  </div>\n"
        "</div>\n"
    )


def inject_banner(text: str, banner: str) -> str:
    if not banner:
        return text
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[: end + 5] + "\n" + banner + "\n" + text[end + 5 :]
    return banner + "\n" + text


def first_heading(path: Path) -> str:
    try:
        with path.open("r", encoding="utf-8-sig") as handle:
            for line in handle:
                if line.startswith("# "):
                    return line[2:].strip()
    except OSError:
        pass
    return path.stem.replace("-", " ").title()


def split_frontmatter(text: str) -> tuple[str, str]:
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", text, re.DOTALL)
    if not match:
        return "", text
    return match.group(1), text[match.end() :]


def strip_markdown_for_description(text: str) -> str:
    code_spans: list[str] = []

    def save_code(match: re.Match[str]) -> str:
        code_spans.append(match.group(1))
        return f"\x00ALMCODE{len(code_spans) - 1}\x00"

    text = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\[[^\]]*\]", r"\1", text)
    text = re.sub(r"<((?:https?://|mailto:)[^>]+)>", r"\1", text)
    text = re.sub(r"`([^`]+)`", save_code, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"__(.+?)__", r"\1", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", text)
    text = re.sub(r"</?[A-Za-z][^>]*>", " ", text)
    text = re.sub(r"\\([\\`*{}\[\]()#+\-.!_>])", r"\1", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    for index, code in enumerate(code_spans):
        text = text.replace(f"\x00ALMCODE{index}\x00", code)
    return re.sub(r"\s+", " ", text).strip()


def truncate_description(text: str, max_length: int = 155) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return ""
    if len(text) > max_length:
        shortened = text[: max_length - 3].rstrip()
        if " " in shortened:
            shortened = shortened.rsplit(" ", 1)[0]
        shortened = shortened.rstrip(" ,;:.-")
        return shortened + "..."
    if re.search(r"[.!?]$", text):
        return text
    return text.rstrip(" ,;:-") + "."


def derive_description(markdown: str, title: str, fallback: str, max_length: int = 155) -> str:
    _, body = split_frontmatter(markdown)
    lines = body.splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0
    html_close_tag = ""
    paragraph: list[str] = []
    for line in lines:
        stripped = line.strip()
        if html_close_tag:
            if f"</{html_close_tag}>" in stripped.lower():
                html_close_tag = ""
            continue
        fence_match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence_match:
            marker = fence_match.group(1)
            if in_fence:
                if stripped.startswith(fence_char * fence_len):
                    in_fence = False
                continue
            if paragraph:
                break
            in_fence = True
            fence_char = marker[0]
            fence_len = len(marker)
            continue
        if in_fence:
            continue
        if stripped.startswith("<"):
            tag_match = re.match(r"^<([A-Za-z][A-Za-z0-9]*)\b", stripped)
            if tag_match:
                tag = tag_match.group(1).lower()
                if f"</{tag}>" not in stripped.lower() and not stripped.endswith("/>"):
                    if paragraph:
                        break
                    html_close_tag = tag
            if paragraph:
                break
            continue
        if not paragraph:
            if not stripped:
                continue
            if stripped.startswith(("#", "!", "|", ">", "{{")):
                continue
            if stripped in {"---", "***", "___"}:
                continue
            if re.match(r"^([-*+]|\d+\.)\s+", stripped):
                continue
            paragraph.append(stripped)
        else:
            if not stripped:
                break
            if stripped.startswith(("#", "|", ">", "```", "~~~", "{{")):
                break
            if re.match(r"^([-*+]|\d+\.)\s+", stripped):
                break
            paragraph.append(stripped)
    candidate = strip_markdown_for_description(" ".join(paragraph))
    clean_title = strip_markdown_for_description(title) or "Documentation"
    if len(candidate) < 25:
        candidate = f"{clean_title}: {candidate or fallback}"
    return truncate_description(candidate, max_length)


def set_frontmatter_description(text: str, description: str) -> str:
    value = json.dumps(description, ensure_ascii=False)
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", text, re.DOTALL)
    if match:
        frontmatter = match.group(1).rstrip("\n")
        rest = text[match.end() :]
        prefix = f"---\n{frontmatter}\ndescription: {value}\n---\n"
        if rest and not rest.startswith("\n"):
            rest = "\n" + rest
        return prefix + rest
    return f"---\ndescription: {value}\n---\n\n{text.lstrip(chr(10))}"


def existing_frontmatter_description(frontmatter: str) -> str:
    match = re.search(r"(?m)^description\s*:\s*(.*?)\s*$", frontmatter)
    if not match:
        return ""
    raw = match.group(1).strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in {'"', "'"}:
        try:
            if raw[0] == '"':
                return str(json.loads(raw))
            return raw[1:-1].replace("''", "'")
        except json.JSONDecodeError:
            return raw[1:-1]
    return raw


def ensure_page_descriptions(staged_docs: Path, site_description: str) -> None:
    used: set[str] = set()
    markdown_files = sorted(staged_docs.rglob("*.md"))
    for path in markdown_files:
        text = path.read_text(encoding="utf-8-sig")
        frontmatter, _ = split_frontmatter(text)
        existing = existing_frontmatter_description(frontmatter)
        if existing:
            used.add(existing)
    for path in markdown_files:
        rel_path = path.relative_to(staged_docs).as_posix()
        text = path.read_text(encoding="utf-8-sig")
        frontmatter, _ = split_frontmatter(text)
        if existing_frontmatter_description(frontmatter):
            continue
        title = first_heading(path)
        description = derive_description(text, title, site_description)
        if description in used:
            description = truncate_description(f"{title}: {description}")
        if description in used:
            description = truncate_description(f"{title} ({rel_path}): {description}")
        used.add(description)
        path.write_text(
            set_frontmatter_description(text, description),
            encoding="utf-8",
            newline="\n",
        )


def nav_builder(staged_docs: Path):
    files = {
        rel
        for path in staged_docs.rglob("*.md")
        for rel in [path.relative_to(staged_docs).as_posix()]
        if rel not in {"index.md", "compatibility.md"} and path.name != "AGENTS.md"
    }
    titles = {rel: first_heading(staged_docs / rel) for rel in files}
    used: set[str] = set()

    def page_link(rel_path: str) -> dict[str, str]:
        if rel_path not in files:
            return {}
        used.add(rel_path)
        return {titles[rel_path]: rel_path}

    def pages(*rel_paths: str) -> list[dict[str, str]]:
        results: list[dict[str, str]] = []
        for rel_path in rel_paths:
            link = page_link(rel_path)
            if link:
                results.append(link)
        return results

    def group(label: str, *items: Any) -> dict[str, Any]:
        children: list[Any] = []
        for item in items:
            if not item:
                continue
            if isinstance(item, list):
                children.extend(entry for entry in item if entry)
            else:
                children.append(item)
        return {label: children} if children else {}

    return files, used, page_link, pages, group


def normalize_main_docs_version(value: str) -> str:
    value = value.strip()
    if not re.fullmatch(r"v?\d+\.\d+\.\d+(?:\.\d+)?", value):
        raise RuntimeError(f"Unsupported targeted documentation version: {value!r}")
    return "v" + value.lstrip("v")


def toolbox_target_version(project_id: str, source_root: Path) -> str:
    if project_id == "alm4dataverse-toolbox":
        pin_path = source_root / "pptb/setup/pinned-release.json"
        if not pin_path.is_file():
            raise RuntimeError(f"Toolbox release pin not found: {pin_path}")
        pin = read_json(pin_path)
        return normalize_main_docs_version(str(pin.get("tag") or pin.get("version") or ""))
    if project_id == "powershell-toolbox":
        build_script = source_root / "scripts/build.ps1"
        if not build_script.is_file():
            raise RuntimeError(f"Toolbox module version source not found: {build_script}")
        match = re.search(
            r"\[string\]\s*\$ModuleVersion\s*=\s*['\"]([^'\"]+)['\"]",
            build_script.read_text(encoding="utf-8-sig"),
        )
        if not match:
            raise RuntimeError(f"Could not read the default ModuleVersion from {build_script}")
        return normalize_main_docs_version(match.group(1))
    return ""


def main_project_docs_base(project_id: str, source_root: Path) -> str:
    target_version = toolbox_target_version(project_id, source_root)
    if project_id == "alm4dataverse-toolbox":
        return f"https://alm4dataverse.github.io/{target_version}"
    if project_id == "powershell-toolbox":
        return f"https://alm4dataverse.github.io/powershell/{target_version}"
    return ""


def related_docs_banner(project_id: str, docs_base: str) -> str:
    target_version = docs_base.rsplit("/", 1)[-1]
    if project_id == "alm4dataverse-toolbox":
        links = (
            f'<a href="{docs_base}/setup/automated-setup/">Setup guide</a>'
            f' &middot; <a href="{docs_base}/setup/automated-setup/#project-dashboard-preview">Project dashboard</a>'
            f' &middot; <a href="{docs_base}/config/alm-config/">Configuration reference</a>'
        )
        label = f"More about setup and the dashboard in the ALM4Dataverse {target_version} documentation:"
    elif project_id == "powershell-toolbox":
        links = (
            f'<a href="{docs_base}/getting-started/quickstart/">Quick start</a>'
            f' &middot; <a href="{docs_base}/core-concepts/querying/">Querying records</a>'
            f' &middot; <a href="{docs_base}/core-concepts/creating-updating/">Creating and updating records</a>'
            f' &middot; <a href="{docs_base}/cmdlets/">Cmdlet reference</a>'
        )
        label = f"More about scripting with the module in the Dataverse PowerShell {target_version} documentation:"
    else:
        return ""
    return (
        '<div class="alm-related-docs">'
        f'<span>{label}</span> '
        f"{links}"
        "</div>\n"
    )


def build_migration4dataverse_nav(staged_docs: Path) -> list[Any]:
    files, used, page_link, pages, group = nav_builder(staged_docs)
    nav: list[Any] = [{"Home": "index.md"}]
    overview = pages("overview.md")
    if overview:
        nav.extend(overview)
    start = group(
        "Start here",
        pages("cli.md", "configuration.md", "upgrade-notes.md"),
    )
    if start:
        nav.append(start)
    concepts = group(
        "Concepts",
        pages(
            "concepts/index.md",
            "concepts/migration-basics.md",
            "concepts/dependencies.md",
            "concepts/batching.md",
            "concepts/recovery-and-replay.md",
            "concepts/connections-and-callbacks.md",
            "concepts/binary-values-and-sidecars.md",
            "concepts/sql-transforms.md",
        ),
    )
    if concepts:
        nav.append(concepts)
    connectors = group(
        "Connectors",
        pages(
            "connectors/file-formats.md",
            "connectors/binary-files.md",
            "connectors/sql-databases.md",
            "connectors/object-storage.md",
            "connectors/http.md",
            "connectors/mongodb.md",
        ),
        group(
            "Sources",
            pages(
                "connectors/sources/index.md",
                "connectors/sources/dataverse.md",
                "connectors/sources/sqlite.md",
                "connectors/sources/duckdb.md",
                "connectors/sources/csv.md",
                "connectors/sources/jsonl.md",
                "connectors/sources/parquet.md",
                "connectors/sources/excel.md",
                "connectors/sources/salesforce.md",
                "connectors/sources/sharepoint.md",
                "connectors/sources/hubspot.md",
                "connectors/sources/zendesk.md",
                "connectors/sources/servicenow.md",
                "connectors/sources/custom.md",
            ),
        ),
        group(
            "Targets",
            pages(
                "connectors/targets/index.md",
                "connectors/targets/dataverse.md",
                "connectors/targets/sqlite.md",
                "connectors/targets/duckdb.md",
                "connectors/targets/csv.md",
                "connectors/targets/jsonl.md",
                "connectors/targets/parquet.md",
                "connectors/targets/sharepoint.md",
                "connectors/targets/custom.md",
            ),
        ),
    )
    if connectors:
        nav.append(connectors)
    powershell_reference = group(
        "PowerShell reference",
        pages(
            "reference.md",
            "cmdlets/index.md",
            "cmdlets/invoke-migration.md",
            "cmdlets/new-migration-file.md",
            "cmdlets/get-migration-run.md",
            "cmdlets/get-migration-component.md",
            "cmdlets/complete-migration-batch.md",
            "cmdlets/set-migration-run-status.md",
            "cmdlets/migration-inspection-and-recovery.md",
            "cmdlets/migration-dashboard.md",
            "cmdlets/migration-database-server.md",
            "cmdlets/clear-migration-target-tuning.md",
            "cmdlets/new-migration-job-store.md",
            "cmdlets/new-migration-binary-value.md",
        ),
    )
    if powershell_reference:
        nav.append(powershell_reference)
    developer = group(
        "Developer",
        pages(
            "dev/index.md",
            "dev/engine-overview.md",
            "dev/architecture.md",
            "dev/dashboard.md",
            "dev/releasing.md",
            "dev/transformations/index.md",
            "dev/transformations/append.md",
            "dev/transformations/filter.md",
            "dev/transformations/merge.md",
            "dev/transformations/sort.md",
            "dev/transformations/transform.md",
        ),
    )
    if developer:
        nav.append(developer)
    leftovers = sorted(rel for rel in files if rel not in used)
    if leftovers:
        nav.append({"More": [{Path(rel).stem.replace("-", " ").title(): rel} for rel in leftovers]})
    return nav


def build_enterprise_alm_nav(staged_docs: Path) -> list[Any]:
    files, used, page_link, pages, group = nav_builder(staged_docs)
    nav: list[Any] = [{"Home": "index.md"}]

    def chapter(label: str, rel_path: str) -> Any:
        if rel_path not in files:
            return {}
        used.add(rel_path)
        return {label: rel_path}

    for opening in (
        chapter("Start here", "overview.md"),
        chapter("The release that went wrong", "release-story.md"),
    ):
        if opening:
            nav.append(opening)
    for section in (
        group(
            "Decide",
            chapter("Principles and ownership", "principles.md"),
            chapter("Environments", "environment-topology.md"),
            chapter("Solutions", "solutions.md"),
            chapter("Solution layers", "solution-layers.md"),
            chapter("Branching and promotion", "branching-and-promotion-models.md"),
            chapter("Source control and reviews", "source-control.md"),
            chapter("Azure DevOps or GitHub", "choosing-azure-devops-or-github.md"),
            chapter("Approaches compared", "approach-comparison.md"),
            chapter("Building your own pipelines", "your-own-pipelines.md"),
            chapter("Many repositories", "scaling-across-repositories.md"),
        ),
        group(
            "Build and prove",
            chapter("Builds and release artefacts", "build-process.md"),
            chapter("Dependencies and the supply chain", "release-supply-chain.md"),
            chapter("Testing", "testing-validation.md"),
            chapter("Tests and analysis for code", "unit-testing-and-static-analysis.md"),
            chapter("Configuration data, assets and hooks", "data-assets-hooks.md"),
            chapter("Data migration", "data-migration-and-reconciliation.md"),
        ),
        group(
            "Release and recover",
            chapter("Settings, connections and secrets", "settings-and-secrets.md"),
            chapter("Identities and access", "deployment-identities.md"),
            chapter("Approvals and promotion", "approvals-and-promotion.md"),
            chapter("Feature flags", "feature-flags.md"),
            chapter("Recovery", "recovery.md"),
            chapter("Governance and operations", "governance-and-operations.md"),
        ),
        group(
            "Component notes",
            chapter("Canvas apps", "components/canvas-apps.md"),
            chapter("Cloud flows", "components/cloud-flows.md"),
            chapter("Code components: plug-ins, controls, web resources and Code Apps", "components/code-components.md"),
            chapter("Copilot Managed Runtime apps", "components/copilot-managed-runtime.md"),
            chapter("Copilot Studio agents", "components/copilot-studio.md"),
            chapter("Custom connectors", "components/custom-connectors.md"),
            chapter("Dataflows", "components/dataflows.md"),
            chapter("Desktop flows", "components/desktop-flows.md"),
            chapter("Power Pages", "components/power-pages.md"),
            chapter("Fabric, Azure and SharePoint", "components/outside-dataverse.md"),
        ),
        group(
            "Working with AI agents",
            chapter("AI agents in delivery", "ai-agents-in-delivery.md"),
            chapter("Moving a team to pro-code", "moving-to-pro-code.md"),
        ),
        group(
            "Look something up",
            chapter("Anti-patterns", "anti-patterns.md"),
            chapter("Glossary", "glossary.md"),
        ),
    ):
        if section:
            nav.append(section)
    leftovers = sorted(rel for rel in files if rel not in used)
    if leftovers:
        nav.append({"More": [{Path(rel).stem.replace("-", " ").title(): rel} for rel in leftovers]})
    return nav


def build_alm4dataverse_toolbox_nav(staged_docs: Path) -> list[Any]:
    files, used, page_link, pages, group = nav_builder(staged_docs)
    nav: list[Any] = [{"Home": "index.md"}]
    if "guide.md" in files:
        nav.append({"User guide": "guide.md"})
        used.add("guide.md")
    if "power-platform-toolbox-sideload.md" in files:
        nav.append({"Sideload in Power Platform ToolBox": "power-platform-toolbox-sideload.md"})
        used.add("power-platform-toolbox-sideload.md")
    guides = group(
        "For maintainers",
        pages(
            "launcher-integration.md",
            "development.md",
            "releasing.md",
        ),
    )
    if guides:
        nav.append(guides)
    leftovers = sorted(rel for rel in files if rel not in used)
    if leftovers:
        nav.append({"More": [{Path(rel).stem.replace("-", " ").title(): rel} for rel in leftovers]})
    return nav


def build_powershell_toolbox_nav(staged_docs: Path) -> list[Any]:
    files, used, page_link, pages, group = nav_builder(staged_docs)
    nav: list[Any] = [{"Home": "index.md"}]
    if "guide.md" in files:
        nav.append({"User guide": "guide.md"})
        used.add("guide.md")
    guides = group(
        "For maintainers",
        pages(
            "development.md",
            "screenshots.md",
        ),
    )
    if guides:
        nav.append(guides)
    leftovers = sorted(rel for rel in files if rel not in used)
    if leftovers:
        nav.append({"More": [{Path(rel).stem.replace("-", " ").title(): rel} for rel in leftovers]})
    return nav


def build_azdo_extensions_nav(staged_docs: Path) -> list[Any]:
    files, used, page_link, pages, group = nav_builder(staged_docs)
    nav: list[Any] = [{"Home": "index.md"}]
    if "guide.md" in files:
        nav.append({"Extension guide": "guide.md"})
        used.add("guide.md")
    if "marketplace-overview.md" in files:
        nav.append({"Marketplace overview": "marketplace-overview.md"})
        used.add("marketplace-overview.md")
    leftovers = sorted(rel for rel in files if rel not in used)
    if leftovers:
        nav.append({"More": [{Path(rel).stem.replace("-", " ").title(): rel} for rel in leftovers]})
    return nav


def build_dataverse_analyzers_nav(staged_docs: Path) -> list[Any]:
    files = {
        path.relative_to(staged_docs).as_posix()
        for path in staged_docs.rglob("*.md")
        if path.name != "AGENTS.md"
    }
    used: set[str] = set()
    nav: list[Any] = [{"Home": "index.md"}]

    def link(label: str, rel_path: str) -> dict[str, str] | None:
        if rel_path not in files:
            return None
        used.add(rel_path)
        return {label: rel_path}

    def section(label: str, entries: list[Any]) -> list[Any]:
        return {label: [entry for entry in entries if entry]}

    rule_files = (
        "rules/dv0001.md",
        "rules/dv0002.md",
        "rules/dv0003.md",
        "rules/dv0004.md",
        "rules/dv0005.md",
        "rules/dv0006.md",
        "rules/dv0007.md",
        "rules/dv0008.md",
        "rules/dv0009.md",
        "rules/dv0010.md",
        "rules/dv0011.md",
        "rules/dv0012.md",
        "rules/dv0013.md",
        "rules/dv0014.md",
        "rules/dv0015.md",
        "rules/dv0101.md",
        "rules/dv0102.md",
        "rules/dv0103.md",
        "rules/dv0104.md",
        "rules/dv0105.md",
        "rules/dv0106.md",
        "rules/dv0107.md",
        "rules/dv0108.md",
        "rules/dv0109.md",
        "rules/dv0110.md",
        "rules/dv0111.md",
        "rules/dv0112.md",
        "rules/dv0113.md",
        "rules/dv0114.md",
        "rules/dv0115.md",
        "rules/dv0116.md",
        "rules/dv0117.md",
        "rules/dv0118.md",
        "rules/dv0119.md",
        "rules/dv0120.md",
    )

    rule_sections: list[Any] = []
    rule_index = link("All Roslyn rules", "rules/index.md")
    if rule_index:
        rule_sections.append(rule_index)
    for label, rel_paths in (
        ("Client and query rules", rule_files[:15]),
        ("Plug-in and workflow rules", rule_files[15:]),
    ):
        entries = [
            link(first_heading(staged_docs / rel_path), rel_path)
            for rel_path in rel_paths
            if rel_path in files
        ]
        if any(entries):
            rule_sections.append(section(label, entries))

    dotnet_entries = [
        link("Getting started", "getting-started.md"),
        link("Configuration", "configuration.md"),
    ]
    if rule_sections:
        dotnet_entries.append({"Rules": rule_sections})
    if any(dotnet_entries):
        nav.append(section(".NET analyzers (Roslyn)", dotnet_entries))

    javascript_entries = [
        link("Getting started", "javascript.md"),
        link("Rules and options", "javascript-rules.md"),
    ]
    if any(javascript_entries):
        nav.append(section("JavaScript and TypeScript (ESLint)", javascript_entries))

    leftovers = sorted(rel for rel in files if rel not in used and rel != "index.md")
    if leftovers:
        nav.append({"More": [{first_heading(staged_docs / rel): rel} for rel in leftovers]})
    return nav


def build_fake4dataverse_nav(staged_docs: Path) -> list[Any]:
    files, used, page_link, pages, group = nav_builder(staged_docs)
    nav: list[Any] = [{"Home": "index.md"}]
    guides = group(
        "Guides",
        pages(
            "guides/getting-started.md",
            "guides/querying.md",
            "guides/pipeline-plugin-testing.md",
            "guides/metadata-validation.md",
            "guides/security-access-control.md",
            "guides/calculated-rollup-fields.md",
            "guides/currency-exchange-rates.md",
            "guides/binary-file-operations.md",
            "guides/solution-aware-entities.md",
            "guides/concurrency-transactions.md",
            "guides/assertion-adapters.md",
            "guides/performance-indexing.md",
            "guides/cookbook.md",
            "guides/migration-from-fakexrmeasy.md",
        ),
    )
    if guides:
        nav.append(guides)
    reference = group(
        "Reference",
        pages(
            "reference/configuration.md",
            "reference/api-reference.md",
            "reference/condition-operators.md",
            "reference/request-handlers.md",
            "reference/comparison.md",
            "reference/performance.md",
        ),
    )
    if reference:
        nav.append(reference)
    leftovers = sorted(rel for rel in files if rel not in used)
    if leftovers:
        nav.append({"More": [{first_heading(staged_docs / rel): rel} for rel in leftovers]})
    return nav


def build_alm4dataverse_nav(staged_docs: Path) -> list[Any]:
    files, used, page_link, pages, group = nav_builder(staged_docs)
    nav: list[Any] = [{"Home": "index.md"}]
    nav.extend(pages("start-here.md"))
    if "setup-walkthrough.md" in files:
        nav.append({"Setup walkthrough": "setup-walkthrough.md"})
        used.add("setup-walkthrough.md")
    getting_started = group(
        "Getting started",
        pages("getting-started/quickstart-github.md", "getting-started/quickstart-azdo.md"),
        group(
            "Concepts",
            pages(
                "concepts/application-repository.md",
                "concepts/glossary.md",
                "concepts/responsibilities.md",
                "concepts/versioning-and-pinning.md",
                "concepts/static-analysis.md",
                "usage/preview-features.md",
            ),
        ),
    )
    if getting_started:
        nav.append(getting_started)
    if (staged_docs / "compatibility.md").exists():
        nav.append({"Version support": "compatibility.md"})
    setup = group(
        "Setup",
        group(
            "Setup options",
            pages(
                "setup/automated-setup.md",
                "setup/console-setup.md",
                "setup/alternative-launch-options.md",
                "setup/apply-committed-config.md",
                "setup/shared-repository-updates.md",
            ),
        ),
        group(
            "GitHub Actions",
            pages("setup/github-setup.md", "setup/github-manual-setup.md", "setup/github-variables.md"),
        ),
        group(
            "Azure DevOps",
            pages(
                "setup/azdo-automated-setup.md",
                "setup/azdo-manual-setup.md",
                "setup/azdo-organisation-requirements.md",
            ),
        ),
        group(
            "Authentication and platforms",
            pages("setup/authentication-options.md", "setup/platform-limitations.md", "setup/provider-limitations.md"),
        ),
        group(
            "Solutions and data",
            pages(
                "setup/solutions-and-solution-checker.md",
                "setup/component-mappings.md",
                "setup/data-configuration.md",
                "setup/d365-apps.md",
                "setup/classic-power-pages.md",
                "setup/cmr.md",
                "setup/fabric.md",
                "setup/sharepoint-pnp.md",
            ),
        ),
        group(
            "Delivery and runtime",
            pages(
                "setup/assets-and-hooks.md",
                "setup/deployment-ordering.md",
                "setup/static-analysis.md",
                "setup/infrastructure-modules.md",
                "setup/dataverse-requirement.md",
                "setup/dataverse-runtime-values.md",
                "setup/environment-value-sources.md",
                "setup/configuration-settings.md",
                "setup/deployment-assurance.md",
                "setup/playwright-tests.md",
                "setup/security-assignments.md",
                "setup/runtime-dependencies.md",
                "setup/build-export-tuning.md",
                "setup/advanced-settings.md",
            ),
        ),
    )
    if setup:
        nav.append(setup)
    usage = group(
        "Usage",
        group(
            "Core workflow",
            pages(
                "usage/exporting-changes.md",
                "usage/building-releases.md",
                "usage/quality-and-validation.md",
                "usage/deploying.md",
                "usage/environment-analysis.md",
                "usage/importing-changes.md",
                "usage/branching-strategies.md",
            ),
        ),
        group(
            "Features",
            pages(
                "usage/adding-dataverse-components.md",
                "usage/adding-azure-resources.md",
                "usage/versioning-configuration-data.md",
                "usage/environment-value-sources.md",
                "usage/writing-hooks.md",
                "usage/adding-ui-tests.md",
                "usage/deployment-assurance.md",
                "usage/managed-identities.md",
                "usage/security-assignments.md",
                "usage/copilot-managed-runtime-apps.md",
                "usage/powerbi-fabric.md",
                "usage/sharepoint-pnp-templates.md",
                "setup/project-dashboard.md",
            ),
        ),
        group("Upgrading", pages("usage/updating.md", "usage/upgrade-notes.md")),
    )
    if usage:
        nav.append(usage)
    cli = group(
        "CLI",
        pages("cli/overview.md", "cli/agents.md"),
        group(
            "Session and setup",
            pages(
                "cli/setup.md",
                "cli/version.md",
                "cli/help.md",
                "cli/schema.md",
                "cli/completion.md",
                "cli/target.md",
                "cli/context.md",
                "cli/auth.md",
                "cli/doctor.md",
            ),
        ),
        group(
            "Repository",
            pages("cli/repo.md", "cli/scaffold.md", "cli/provider.md", "cli/shared.md", "cli/publication.md", "cli/cloud.md"),
        ),
        group(
            "Configuration",
            pages(
                "cli/branch.md",
                "cli/environment.md",
                "cli/dataverse-requirement.md",
                "cli/identity.md",
                "cli/value.md",
                "cli/value-source.md",
                "cli/solution.md",
                "cli/solution-check.md",
                "cli/static-analysis.md",
                "cli/warning.md",
                "cli/d365-app.md",
                "cli/classic-pages.md",
                "cli/cmr.md",
                "cli/data.md",
                "cli/asset.md",
                "cli/hook.md",
                "cli/sharepoint.md",
                "cli/fabric.md",
                "cli/infrastructure-module.md",
                "cli/setting.md",
                "cli/runner.md",
                "cli/tuning.md",
                "cli/runtime.md",
                "cli/deployment.md",
                "cli/deployment-order.md",
                "cli/config.md",
                "cli/assurance.md",
                "cli/workaround.md",
            ),
        ),
        group("Lifecycle", pages("cli/change-set.md", "cli/plan.md", "cli/apply.md", "cli/result.md")),
        group(
            "Operations",
            pages(
                "cli/generate.md",
                "cli/export.md",
                "cli/build.md",
                "cli/compare.md",
                "cli/playwright.md",
                "cli/deploy.md",
                "cli/run.md",
                "cli/approval.md",
                "cli/dashboard.md",
            ),
        ),
    )
    if cli:
        nav.append(cli)
    reference = group(
        "Reference",
        group(
            "Configuration warnings",
            pages("config/configuration-warnings.md"),
            pages(*sorted(path for path in files if path.startswith("config/warnings/"))),
        ),
        pages(
            "config/alm-config.md",
            "config/pipelines.md",
            "config/git-tags.md",
            "config/github-secrets.md",
            "config/azdo-environment-service-connection.md",
            "config/azdo-environment-variable-group.md",
            "config/example-hooks/data-import-export.md",
            "config/example-hooks/deployment-smoke-test.md",
            "setup/platform-pricing-and-limits.md",
        ),
    )
    if reference:
        nav.append(reference)
    help_group = group("Help", pages("faqs.md", "usage/troubleshooting.md"))
    if help_group:
        nav.append(help_group)
    maintainers = group(
        "Maintainers",
        pages("maintainers.md"),
        group(
            "Development",
            pages(
                "development/powershell.md",
                "development/setup-e2e.md",
                "setup/launcher-integration.md",
            ),
        ),
    )
    if maintainers:
        nav.append(maintainers)
    leftovers = sorted(rel for rel in files if rel not in used)
    if leftovers:
        print(
            f"WARNING: {len(leftovers)} ALM4Dataverse documentation page(s) are not listed in "
            f"navigation and will appear under 'More': {', '.join(leftovers)}",
            file=sys.stderr,
        )
        nav.append({"More": [{first_heading(staged_docs / rel): rel} for rel in leftovers]})
    return nav


def cmdlet_synopsis(path: Path) -> str:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    for index, line in enumerate(lines):
        if line.strip().upper() == "## SYNOPSIS":
            for next_line in lines[index + 1 :]:
                stripped = next_line.strip()
                if stripped and not stripped.startswith("#"):
                    return stripped.replace("|", "\\|")
    return ""


def generate_cmdlet_index(cmdlet_dir: Path) -> None:
    files = sorted(
        path for path in cmdlet_dir.glob("*.md") if path.name != "index.md"
    )
    groups: dict[str, list[Path]] = {}
    for path in files:
        noun = path.stem.split("-", 1)[1] if "-" in path.stem else path.stem
        groups.setdefault(noun, []).append(path)
    lines = [
        "# Cmdlet reference",
        "",
        "Reference documentation for the cmdlets in `Rnwood.Dataverse.Data.PowerShell`.",
        "Choose a cmdlet from the navigation or browse the groups below.",
        "",
    ]
    for noun in sorted(groups, key=str.lower):
        lines.append(f"## {noun}")
        lines.append("")
        for path in sorted(groups[noun], key=lambda item: item.stem.lower()):
            title = path.stem
            synopsis = cmdlet_synopsis(path)
            suffix = f" - {synopsis}" if synopsis else ""
            lines.append(f"- [`{title}`]({path.name}){suffix}")
        lines.append("")
    (cmdlet_dir / "index.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def build_powershell_nav(staged_docs: Path) -> list[Any]:
    files, used, page_link, pages, group = nav_builder(staged_docs)
    nav: list[Any] = [{"Home": "index.md"}]
    getting_started = group(
        "Getting started",
        pages(
            "getting-started/index.md",
            "getting-started/installation.md",
            "getting-started/quickstart.md",
            "getting-started/authentication.md",
            "getting-started/module-compatibility.md",
        ),
    )
    if getting_started:
        nav.append(getting_started)
    core_concepts = group(
        "Core concepts",
        pages(
            "core-concepts/index.md",
            "core-concepts/connections.md",
            "core-concepts/querying.md",
            "core-concepts/creating-updating.md",
            "core-concepts/deleting.md",
            "core-concepts/file-attachments.md",
            "core-concepts/web-resources.md",
            "core-concepts/metadata.md",
            "core-concepts/table-icons.md",
            "core-concepts/organization-settings.md",
            "core-concepts/form-management.md",
            "core-concepts/view-management.md",
            "core-concepts/canvas-app-management.md",
            "core-concepts/app-module-management.md",
            "core-concepts/app-module-component-management.md",
            "core-concepts/solution-management.md",
            "core-concepts/solution-component-management.md",
            "core-concepts/dependency-management.md",
            "core-concepts/plugin-management.md",
            "core-concepts/record-access-management.md",
            "core-concepts/environment-variables-connection-references.md",
            "core-concepts/error-handling.md",
            "core-concepts/dataverse-sdk-assembly-isolation.md",
        ),
    )
    if core_concepts:
        nav.append(core_concepts)
    use_cases = group(
        "Use cases",
        pages(
            "use-cases/index.md",
            "use-cases/ci-cd-pipelines.md",
            "use-cases/data-export.md",
            "use-cases/data-import.md",
            "use-cases/mass-updates.md",
            "use-cases/source-control.md",
        ),
    )
    if use_cases:
        nav.append(use_cases)
    advanced = group(
        "Advanced",
        pages("advanced/index.md", "advanced/parallelization.md"),
    )
    if advanced:
        nav.append(advanced)

    cmdlet_files = sorted(
        rel
        for rel in files
        if rel.startswith("cmdlets/") and rel != "cmdlets/index.md"
    )
    if cmdlet_files or "cmdlets/index.md" in files:
        noun_groups: dict[str, list[str]] = {}
        for rel in cmdlet_files:
            filename = Path(rel).name
            stem = Path(filename).stem
            noun = stem.split("-", 1)[1] if "-" in stem else stem
            noun_groups.setdefault(noun, []).append(rel)
        cmdlet_group = group(
            "Cmdlet reference",
            pages("cmdlets/index.md"),
            *[
                group(noun, pages(*sorted(noun_groups[noun], key=str.lower)))
                for noun in sorted(noun_groups, key=str.lower)
            ],
        )
        if cmdlet_group:
            nav.append(cmdlet_group)

    reference = group("Reference", pages("Metadata-CRUD-Examples.md"))
    if reference:
        nav.append(reference)
    leftovers = sorted(rel for rel in files if rel not in used)
    if leftovers:
        nav.append({"More": [{first_heading(staged_docs / rel): rel} for rel in leftovers]})
    return nav


def site_root_relative(project: dict[str, Any]) -> str:
    depth = 1 + (len(str(project["prefix"]).split("/")) if project.get("prefix") else 0)
    return "/".join([".."] * depth)


def build_site(args: argparse.Namespace) -> None:
    project_id = args.project
    project = PROJECTS[project_id]
    site_root = Path(args.site_root).resolve() if args.site_root else SITE_ROOT
    source_root = Path(args.source_root).resolve()
    catalog_root = Path(args.catalog_root).resolve() if args.catalog_root else source_root
    output_dir = Path(args.output_dir).resolve()
    version = args.version
    ref = args.ref or ("main" if version == "latest" else version)
    repository = args.repository or str(project["repository"])
    prefix = str(project["prefix"])
    project_base = f"{prefix}/" if prefix else ""
    site_url = args.site_url or f"https://alm4dataverse.github.io/{project_base}{version}/"
    project_dir = site_root / "projects" / project_id
    project_docs_path = str(project["docs_path"])

    temp_dir = Path(tempfile.mkdtemp(prefix="alm4docs-"))
    try:
        compatibility: dict[str, Any] | None = None
        compatibility_map: dict[str, list[str]] = {}
        if project["has_compatibility"]:
            compatibility_output = Path(args.compatibility_json) if args.compatibility_json else temp_dir / "compatibility.json"
            if not args.compatibility_json:
                export_compatibility(site_root, catalog_root, compatibility_output)
            compatibility = read_json(compatibility_output)
            compatibility_map = read_json(project_dir / "compatibility-map.json").get("pages", {})

        version_manifest = read_version_manifest(args.versions_file or None)
        guide_version = (
            resolve_guide_version(version, source_root, version_manifest)
            if project_id == "enterprise-alm-for-power-platform"
            else ""
        )
        main_docs_base = main_project_docs_base(project_id, source_root)
        main_docs_version = main_docs_base.rsplit("/", 1)[-1] if main_docs_base else ""
        template_index = (
            (project_dir / "templates/index.md")
            .read_text(encoding="utf-8")
            .replace("{{MAIN_DOCS_BASE}}", main_docs_base)
            .replace("{{MAIN_DOCS_VERSION}}", main_docs_version)
            .replace("{{GUIDE_VERSION}}", guide_version)
        )
        template_compatibility = (
            (project_dir / "templates/compatibility.md").read_text(encoding="utf-8")
            if project["has_compatibility"]
            else ""
        )

        staged_docs = temp_dir / "docs"
        if project_docs_path:
            shutil.copytree(source_root / project_docs_path, staged_docs)
        else:
            staged_docs.mkdir(parents=True, exist_ok=True)
            if project_id == "azdo-extensions":
                for source_name, target_name in (
                    ("README.md", "guide.md"),
                    ("overview.md", "marketplace-overview.md"),
                ):
                    source_file = source_root / source_name
                    if source_file.is_file():
                        shutil.copy2(source_file, staged_docs / target_name)
                images_source = source_root / "images"
                if images_source.is_dir():
                    shutil.copytree(images_source, staged_docs / "images")

        if project.get("rename_readmes"):
            root_readme = staged_docs / "README.md"
            if root_readme.exists():
                root_page = project.get("root_readme_page")
                if root_page:
                    root_readme.rename(staged_docs / str(root_page))
                else:
                    root_readme.unlink()
            for readme in list(staged_docs.rglob("README.md")):
                readme.rename(readme.with_name("index.md"))
            for readme in list(staged_docs.rglob("readme.md")):
                readme.rename(readme.with_name("index.md"))

        if project.get("root_readme_source"):
            root_readme_source = source_root / str(project["root_readme_source"])
            if root_readme_source.is_file():
                shutil.copy2(root_readme_source, staged_docs / str(project["root_readme_target"]))

        if project_id == "powershell":
            cmdlet_source = source_root / "Rnwood.Dataverse.Data.PowerShell" / "docs"
            if cmdlet_source.is_dir():
                cmdlet_dir = staged_docs / "cmdlets"
                shutil.copytree(cmdlet_source, cmdlet_dir)
                placeholder = cmdlet_dir / "Rnwood.Dataverse.Data.PowerShell.md"
                if placeholder.exists():
                    placeholder.unlink()
                generate_cmdlet_index(cmdlet_dir)

        for unpublished in UNPUBLISHED_PAGES.get(project_id, set()):
            (staged_docs / unpublished).unlink(missing_ok=True)

        walkthrough_template = project_dir / "templates/setup-walkthrough.md"
        if project_id == "alm4dataverse" and walkthrough_template.is_file():
            walkthrough_page = staged_docs / "setup-walkthrough.md"
            if not walkthrough_page.exists():
                shutil.copy2(walkthrough_template, walkthrough_page)

        assets_dir = staged_docs / "assets"
        shutil.copytree(site_root / "theme/assets", assets_dir, dirs_exist_ok=True)
        (assets_dir / "images").mkdir(parents=True, exist_ok=True)
        logo_name = "assets/images/logo.png"
        logo_source = source_root / str(project.get("logo_path", "logo.png"))
        if logo_source.exists():
            logo_extension = logo_source.suffix.lower() or ".png"
            logo_name = f"assets/images/logo{logo_extension}"
            shutil.copy2(logo_source, assets_dir / "images" / f"logo{logo_extension}")
        favicon_name = "assets/images/favicon.svg"
        favicon_source = source_root / str(project.get("favicon_path", ""))
        if project.get("favicon_path") and favicon_source.exists():
            favicon_extension = favicon_source.suffix.lower() or ".png"
            favicon_name = f"assets/images/favicon{favicon_extension}"
            shutil.copy2(favicon_source, assets_dir / "images" / f"favicon{favicon_extension}")
        social_image_name = ""
        social_image_source = source_root / str(project.get("social_image_path", ""))
        if project.get("social_image_path") and social_image_source.exists():
            social_image_extension = social_image_source.suffix.lower() or ".png"
            social_image_name = f"assets/images/social-card{social_image_extension}"
            shutil.copy2(social_image_source, assets_dir / "images" / f"social-card{social_image_extension}")
        if compatibility is not None:
            shutil.copy2(temp_dir / "compatibility.json", assets_dir / "compatibility.json")

        (staged_docs / "index.md").write_text(template_index, encoding="utf-8", newline="\n")
        if compatibility is not None:
            (staged_docs / "compatibility.md").write_text(
                generate_compatibility_page(
                    compatibility,
                    template_compatibility,
                    repository,
                    ref,
                    (source_root / "setup/common/version-profiles.ps1").is_file(),
                ),
                encoding="utf-8",
                newline="\n",
            )

        for markdown_path in sorted(staged_docs.rglob("*.md")):
            rel_path = markdown_path.relative_to(staged_docs).as_posix()
            if rel_path in {"index.md", "compatibility.md"}:
                continue
            original = markdown_path.read_text(encoding="utf-8-sig")
            transformed = transform_markdown(
                original,
                rel_path,
                source_root,
                repository,
                ref,
                staged_docs,
                project_id,
            )
            if compatibility is not None:
                page_capabilities = list(compatibility_map.get(rel_path, []))
                depth = len(Path(rel_path).parts) - 1
                # Every page except an index is served from its own folder, one level deeper.
                if Path(rel_path).name != "index.md":
                    depth += 1
                banner = page_banner_html(page_capabilities, compatibility, "../" * depth)
                transformed = inject_banner(transformed, banner)
            maintainer_pages = {"development.md", "releasing.md", "launcher-integration.md", "screenshots.md"}
            if main_docs_base and rel_path not in maintainer_pages:
                transformed = inject_banner(
                    transformed, related_docs_banner(project_id, main_docs_base)
                )
            markdown_path.write_text(transformed, encoding="utf-8", newline="\n")

        ensure_page_descriptions(staged_docs, str(project["seo_description"]))

        nav_builders = {
            "alm4dataverse": build_alm4dataverse_nav,
            "enterprise-alm-for-power-platform": build_enterprise_alm_nav,
            "powershell": build_powershell_nav,
            "migration4dataverse": build_migration4dataverse_nav,
            "azdo-extensions": build_azdo_extensions_nav,
            "alm4dataverse-toolbox": build_alm4dataverse_toolbox_nav,
            "powershell-toolbox": build_powershell_toolbox_nav,
            "dataverse-analyzers": build_dataverse_analyzers_nav,
            "fake4dataverse": build_fake4dataverse_nav,
        }
        nav = nav_builders[project_id](staged_docs)
        versions = prepare_versions(args.versions_file or None, version)
        public_versions = [{"version": item["version"], "title": item["title"]} for item in versions]
        selector_version = args.selector_version or version
        newer_stable = None
        stable_version = str(version_manifest.get("stable") or "")
        indexable_version = stable_version or "latest"
        seo_indexable = version == indexable_version
        if (
            stable_version
            and selector_version not in {"stable", "latest"}
            and version not in {"stable", "latest"}
            and stable_version != version
            and parse_version(stable_version) > parse_version(version)
        ):
            stable_build = next(
                (
                    item
                    for item in version_manifest.get("builds", [])
                    if str(item.get("version")) == stable_version
                ),
                {},
            )
            stable_tag = str(stable_build.get("ref") or stable_version)
            newer_stable = {
                "version": stable_version,
                "release_url": f"https://github.com/{repository}/releases/tag/{stable_tag}",
            }
        public_profiles = (
            [
                {"id": str(profile["id"]), "title": project_title(profile)}
                for profile in compatibility.get("profiles", [])
            ]
            if compatibility is not None
            else []
        )
        public_projects = []
        for pid in PROJECT_ORDER:
            project_config = PROJECTS[pid]
            stable_path = "/".join(filter(None, [str(project_config["prefix"]), "stable"])) + "/"
            public_projects.append(
                {
                    "id": pid,
                    "title": str(project_config["switcher_title"]),
                    "stable_path": stable_path,
                }
            )

        import yaml

        config = yaml.safe_load((site_root / "mkdocs.yml").read_text(encoding="utf-8"))
        config["site_name"] = str(project["site_name"])
        config["site_description"] = str(project["seo_description"])
        config["site_dir"] = str(output_dir)
        config["docs_dir"] = str(staged_docs)
        config["site_url"] = site_url.rstrip("/") + "/"
        config["repo_url"] = f"https://github.com/{repository}"
        config["repo_name"] = repository
        config["edit_uri"] = f"edit/{ref}/{project_docs_path}/"
        config["nav"] = nav
        config["theme"]["custom_dir"] = str(site_root / "overrides")
        config["theme"]["logo"] = logo_name
        config["theme"]["favicon"] = favicon_name
        if project.get("brand_css"):
            extra_css = list(config.get("extra_css") or [])
            if str(project["brand_css"]) not in extra_css:
                extra_css.append(str(project["brand_css"]))
            config["extra_css"] = extra_css
        social_image_url = DEFAULT_SOCIAL_IMAGE_URL
        if social_image_name:
            social_image_url = f"{site_url.rstrip('/')}/{social_image_name}"
        elif Path(logo_name).suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
            social_image_url = f"{site_url.rstrip('/')}/{logo_name}"
        config["extra"] = {
            "current_version": selector_version,
            "viewed_version": version,
            "newer_stable": newer_stable,
            "project_title": str(project["switcher_title"]),
            "versions": public_versions if project.get("version_selector", True) else [],
            "show_version_selector": bool(project.get("version_selector", True)),
            "profiles": public_profiles,
            "projects": public_projects,
            "current_project": project_id,
            "logo_wordmark": bool(project.get("logo_wordmark", False)),
            "site_root_relative": site_root_relative(project),
            "home_title": str(project["seo_title"]),
            "seo_operating_system": str(project["seo_operating_system"]),
            "seo_indexable": seo_indexable,
            "social_image_url": social_image_url,
            "google_site_verification": os.environ.get("GOOGLE_SITE_VERIFICATION", "").strip(),
            "bing_site_verification": os.environ.get("BING_SITE_VERIFICATION", "").strip(),
        }
        config_path = temp_dir / "mkdocs.yml"
        config_path.write_text(
            yaml.safe_dump(config, sort_keys=False, allow_unicode=True),
            encoding="utf-8",
            newline="\n",
        )

        if output_dir.exists():
            shutil.rmtree(output_dir)
        output_dir.parent.mkdir(parents=True, exist_ok=True)
        env = os.environ.copy()
        env["PYTHONUTF8"] = "1"
        result = run(
            [sys.executable, "-m", "mkdocs", "build", "--clean", "-f", str(config_path), "-d", str(output_dir)],
            cwd=temp_dir,
            env=env,
            check=False,
        )
        warnings = [line for line in (result.stdout + "\n" + result.stderr).splitlines() if "WARNING" in line or "ERROR" in line]
        for warning in warnings:
            print(warning, file=sys.stderr)
        if result.returncode != 0:
            raise RuntimeError("MkDocs build failed.\n" + result.stdout + "\n" + result.stderr)
        # Each version build gets its own MkDocs sitemap. The assembled site publishes one
        # canonical root sitemap that only lists the indexable documentation version.
        for sitemap_name in ("sitemap.xml", "sitemap.xml.gz"):
            sitemap_path = output_dir / sitemap_name
            if sitemap_path.exists():
                sitemap_path.unlink()
        if project_id == "enterprise-alm-for-power-platform":
            from enterprise_alm_ebook import build_enterprise_alm_ebooks

            build_enterprise_alm_ebooks(
                output_dir=output_dir,
                nav=nav,
                site_url=site_url,
                version=version,
                ref=ref,
                guide_version=guide_version,
            )
        print(
            f"Built {project_id} documentation '{version}' into {output_dir} "
            f"({len(nav)} navigation sections, {len(warnings)} warnings)."
        )
        if args.keep_work_dir:
            print(f"Staging workspace kept at {temp_dir}")
    finally:
        if not args.keep_work_dir:
            shutil.rmtree(temp_dir, ignore_errors=True)


def site_page_url(site_url: str, relative_path: Path | str) -> str:
    base = site_url.rstrip("/") + "/"
    relative = str(relative_path).replace("\\", "/").strip("/")
    if not relative or relative == ".":
        return base
    return f"{base}{relative}/"


def redirect_html(
    target: str,
    canonical: str,
    title: str = "ALM4Dataverse documentation",
    variant: str = "utility",
) -> str:
    display_title = title[:-len(" documentation")] if title.endswith(" documentation") else title
    escaped_target = html.escape(target, quote=True)
    escaped_title = html.escape(title)
    escaped_display = html.escape(display_title)
    escaped_canonical = html.escape(canonical, quote=True)
    notebook_class = " alm-redirect--notebook" if variant == "notebook" else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escaped_title}</title>
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={escaped_target}">
<link rel="canonical" href="{escaped_canonical}">
<style>
:root {{
  color-scheme: light dark;
  --rd-bg: #f6f8f7;
  --rd-card: #ffffff;
  --rd-ink: #101828;
  --rd-muted: #667085;
  --rd-line: #e4e7ec;
  --rd-accent: #0f766e;
  --rd-accent-soft: #ecfdf5;
  --rd-accent-border: #bce8d7;
  --rd-button-bg: #0f766e;
  --rd-button-fg: #ffffff;
}}
@media (prefers-color-scheme: dark) {{
  :root {{
    --rd-bg: #0b1220;
    --rd-card: #111827;
    --rd-ink: #e5e7eb;
    --rd-muted: #94a3b8;
    --rd-line: rgba(229, 231, 235, .14);
    --rd-accent: #2dd4bf;
    --rd-accent-soft: rgba(45, 212, 191, .12);
    --rd-accent-border: rgba(45, 212, 191, .35);
    --rd-button-bg: #0f766e;
    --rd-button-fg: #ffffff;
  }}
}}
* {{ box-sizing: border-box; }}
body {{
  display: grid;
  place-items: center;
  min-height: 100vh;
  margin: 0;
  padding: 24px;
  background: radial-gradient(circle at top, var(--rd-card) 0, var(--rd-bg) 58%);
  color: var(--rd-ink);
  font: 16px/1.5 "Segoe UI", system-ui, -apple-system, Arial, sans-serif;
}}
.alm-redirect__card {{
  width: min(540px, 100%);
  padding: 34px 34px 30px;
  border: 1px solid var(--rd-line);
  border-radius: 14px;
  background: var(--rd-card);
  box-shadow: 0 18px 50px rgba(16, 24, 40, .10);
}}
.alm-redirect__eyebrow {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin: 0 0 16px;
  padding: 4px 10px;
  border: 1px solid var(--rd-accent-border);
  border-radius: 999px;
  background: var(--rd-accent-soft);
  color: var(--rd-accent);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: .05em;
  text-transform: uppercase;
}}
.alm-redirect__eyebrow::before {{
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: currentColor;
  content: "";
}}
.alm-redirect__card h1 {{
  margin: 0 0 10px;
  font-size: clamp(26px, 4vw, 34px);
  line-height: 1.1;
  letter-spacing: -.035em;
}}
.alm-redirect__lead {{
  margin: 0 0 22px;
  color: var(--rd-muted);
  font-size: 15px;
}}
.alm-redirect__button {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 15px;
  border-radius: 7px;
  background: var(--rd-button-bg);
  color: var(--rd-button-fg);
  font-size: 14px;
  font-weight: 700;
  text-decoration: none;
  transition: filter 125ms;
}}
.alm-redirect__button:hover {{ filter: brightness(.92); }}
.alm-redirect__note {{
  margin: 16px 0 0;
  color: var(--rd-muted);
  font-size: 12px;
}}
.alm-redirect--notebook {{
  color-scheme: light;
  background: #e4dcc6;
  color: #1c2f54;
}}
.alm-redirect--notebook .alm-redirect__card {{
  position: relative;
  border: 1px solid #b9b098;
  border-radius: 2px;
  background: #fbf8ea;
  box-shadow: 0 16px 40px rgba(28, 47, 84, .18);
  padding: 34px 34px 30px 60px;
}}
.alm-redirect--notebook .alm-redirect__card::before {{
  position: absolute;
  top: 0;
  bottom: 0;
  left: 30px;
  width: 1.5px;
  background: #c8493c;
  content: "";
}}
.alm-redirect--notebook .alm-redirect__eyebrow {{
  border-color: #cbb55a;
  border-radius: 1px;
  background: #f0d95a;
  color: #4d421a;
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-size: 10px;
}}
.alm-redirect--notebook .alm-redirect__card h1 {{
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-weight: 700;
  color: #1c2f54;
}}
.alm-redirect--notebook .alm-redirect__lead {{ color: #364563; }}
.alm-redirect--notebook .alm-redirect__button {{
  border: 1.5px solid #1c2f54;
  border-radius: 0;
  background: #1c2f54;
  box-shadow: 3px 3px 0 #f0d95a;
  color: #fbf8ea;
  font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
  font-size: 12px;
  letter-spacing: .03em;
}}
.alm-redirect--notebook .alm-redirect__note {{ color: #5f6776; }}
</style>
</head>
<body class="alm-redirect{notebook_class}">
<main class="alm-redirect__card" role="status" aria-live="polite">
  <p class="alm-redirect__eyebrow">Redirecting</p>
  <h1>{escaped_display}</h1>
  <p class="alm-redirect__lead">Taking you to the current documentation.</p>
  <a class="alm-redirect__button" href="{escaped_target}">Continue to documentation <span aria-hidden="true">&rarr;</span></a>
  <p class="alm-redirect__note">If nothing happens automatically, use the button above.</p>
</main>
<script>window.location.replace({json.dumps(target)});</script>
</body>
</html>
"""


def not_found_html(site_url: str) -> str:
    project_links: list[str] = []
    for project_id in PROJECT_ORDER:
        project = PROJECTS[project_id]
        prefix = str(project["prefix"])
        href = site_page_url(site_url, prefix)
        project_links.append(
            "      <li>"
            f'<a href="{html.escape(href)}">{html.escape(str(project["site_name"]))}</a>'
            f'<p>{html.escape(str(project["seo_description"]))}</p>'
            "</li>"
        )
    return (
        "<!doctype html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        "<title>Page not found - ALM4Dataverse documentation</title>\n"
        '<meta name="robots" content="noindex, follow">\n'
        "<style>\n"
        ":root{color-scheme:light dark;--bg:#f6f8f7;--card:#fff;--text:#101828;--muted:#667085;--link:#0f766e;--border:#e4e7ec}\n"
        "@media(prefers-color-scheme:dark){:root{--bg:#0b1220;--card:#111827;--text:#e5e7eb;--muted:#94a3b8;--link:#5eead4;--border:rgba(229,231,235,.14)}}\n"
        "*{box-sizing:border-box}body{margin:0;background:radial-gradient(circle at top,var(--card) 0,var(--bg) 58%);color:var(--text);font:16px/1.6 'Segoe UI',system-ui,-apple-system,Arial,sans-serif}\n"
        "main{max-width:760px;margin:0 auto;padding:56px 20px}h1{margin:0 0 12px;font-size:clamp(1.8rem,4vw,2.2rem);line-height:1.1;letter-spacing:-.035em}p{margin:0 0 16px;color:var(--muted)}\n"
        "ul{list-style:none;margin:28px 0 0;padding:0;display:grid;gap:12px}li{background:var(--card);border:1px solid var(--border);border-radius:8px;padding:16px 18px;box-shadow:0 6px 18px rgba(16,24,40,.05)}\n"
        "a{color:var(--link);font-weight:700;text-decoration:none}a:hover{text-decoration:underline}li p{margin:6px 0 0;font-size:14px}\n"
        "</style>\n"
        "</head>\n<body>\n<main>\n"
        "<h1>Page not found</h1>\n"
        "<p>The page you requested could not be found. Choose a documentation project below.</p>\n"
        "<ul>\n"
        + "\n".join(project_links)
        + "\n</ul>\n</main>\n</body>\n</html>\n"
    )


HOME_MAIN_ID = "alm4dataverse"
HOME_GUIDE_ID = "enterprise-alm-for-power-platform"
HOME_PROJECT_COPY: dict[str, dict[str, str]] = {
    "powershell": {
        "title": "Dataverse PowerShell",
        "icon": "alm-i-terminal",
        "description": "Connect to Dataverse from PowerShell to query and update records, manage solutions and metadata, and automate those tasks in scripts and pipelines.",
    },
    "migration4dataverse": {
        "title": "Migration4Dataverse",
        "icon": "alm-i-transfer",
        "badge": "Early preview",
        "description": "Move data into Dataverse from SQL, files or cloud storage, described in a readable .m4d file — repeatable, batched runs with failed-row recovery.",
    },
    "azdo-extensions": {
        "title": "ALM4Dataverse Azure DevOps Extensions",
        "icon": "alm-i-cloud",
        "description": "Lets Azure DevOps pipelines sign in to Power Platform environments with workload identity or managed identity — and hands the connection details to later tasks. No client secrets.",
    },
    "alm4dataverse-toolbox": {
        "title": "ALM4Dataverse ToolBox",
        "icon": "alm-i-window",
        "description": "Inside Power Platform ToolBox or XrmToolBox: run the setup wizard for an app repository — previewing every change first — then open its dashboard to approve and track deployments.",
    },
    "powershell-toolbox": {
        "title": "Dataverse PowerShell ToolBox",
        "icon": "alm-i-code",
        "description": "Inside ToolBox: write and run Dataverse PowerShell scripts — ad-hoc queries, data fixes and automation — against the environment ToolBox is connected to, with completion and help built in.",
    },
    "dataverse-analyzers": {
        "title": "ALM4Dataverse.DataverseAnalyzers",
        "icon": "alm-i-shield-check",
        "description": "Build-time analysis of plug-in, workflow and ServiceClient code — all-column queries, undisposed clients, hard-coded secrets and URLs — flagged in your IDE and CI before review.",
    },
    "fake4dataverse": {
        "title": "Fake4Dataverse",
        "icon": "alm-i-grid",
        "description": "Unit-test .NET code against a fake Dataverse held in memory: plug-in pipeline steps, QueryExpression and FetchXML queries, security roles — fast, offline, no live tenant.",
    },
}


def _home_project_href(output_dir: Path, prefix: str) -> str:
    prefix_dir = output_dir / prefix if prefix else output_dir
    base = f"./{prefix}/" if prefix else "./"
    if (prefix_dir / "stable").exists():
        return f"{base}stable/"
    if (prefix_dir / "latest").exists():
        return f"{base}latest/"
    return base


def _home_features_html(output_dir: Path, manifests: dict[str, Any]) -> str:
    """Feature cards for the main project and the guide, shown above the other tools."""
    cards: list[str] = []
    if HOME_MAIN_ID in manifests:
        base = _home_project_href(output_dir, str(PROJECTS[HOME_MAIN_ID]["prefix"]))
        starts = "".join(
            f'          <a class="alm-root-btn alm-root-btn--{style}" href="{html.escape(base + page, quote=True)}">{label}</a>\n'
            for style, page, label in (
                ("light", "getting-started/quickstart-github/", "Start with GitHub Actions"),
                ("light", "getting-started/quickstart-azdo/", "Start with Azure DevOps"),
            )
            if (output_dir / base / page).exists()
        )
        cards.append(
            f"""      <article class="alm-root-feature alm-root-feature--main">
        <span class="alm-root-feature__label">The main project</span>
        <h2><a href="{html.escape(base, quote=True)}">ALM4Dataverse</a></h2>
        <p>Release Dataverse apps from Git. Makers keep working in their development environment, and ALM4Dataverse takes each change through to production.</p>
        <ol class="alm-root-steps">
          <li><strong>Export</strong> maker changes to Git for review</li>
          <li><strong>Build</strong> one numbered package</li>
          <li><strong>Deploy</strong> that same package to test, then production</li>
        </ol>
        <div class="alm-root-feature__actions">
{starts}          <a class="alm-root-textlink" href="{html.escape(base, quote=True)}">Read the docs <span aria-hidden="true">&rarr;</span></a>
        </div>
      </article>
"""
        )
    if HOME_GUIDE_ID in manifests:
        prefix = str(PROJECTS[HOME_GUIDE_ID]["prefix"])
        if (output_dir / prefix).exists():
            href = html.escape(_home_project_href(output_dir, prefix), quote=True)
            cards.append(
                f"""      <article class="alm-root-feature alm-root-feature--guide">
        <span class="alm-root-feature__label">The guide</span>
        <h2><a href="{href}">Enterprise ALM for Power Platform Guide</a></h2>
        <p>How to decide on environments, solutions, branching, testing, approvals and recovery, and what goes wrong when you don't. Read it online, or as a PDF or EPUB.</p>
        <div class="alm-root-feature__actions">
          <a class="alm-root-btn alm-root-btn--light" href="{href}">Read the guide <span aria-hidden="true">&rarr;</span></a>
        </div>
      </article>
"""
            )
    if not cards:
        return ""
    return '    <section class="alm-root-features" aria-label="Start here">\n' + "".join(cards) + "    </section>\n"


def home_page_html(output_dir: Path, manifests: dict[str, Any], site_url: str) -> str:
    canonical = site_page_url(site_url, "")
    description = (
        "Open-source tools for Microsoft Dataverse: source-controlled ALM, automation "
        "and testing for Power Platform and Dynamics 365."
    )
    title = "ALM4Dataverse documentation"
    items: list[str] = []
    for project_id in PROJECT_ORDER:
        if project_id in (HOME_MAIN_ID, HOME_GUIDE_ID) or project_id not in manifests:
            continue
        copy = HOME_PROJECT_COPY.get(project_id)
        if not copy:
            continue
        prefix = str(PROJECTS[project_id]["prefix"])
        prefix_dir = output_dir / prefix if prefix else output_dir
        if not prefix_dir.exists():
            continue
        badge = (
            f' <span class="alm-root-badge">{html.escape(copy["badge"])}</span>'
            if copy.get("badge")
            else ""
        )
        href = html.escape(_home_project_href(output_dir, prefix), quote=True)
        items.append(
            f'      <a class="alm-root-proj" href="{href}">\n'
            f'        <span class="alm-icon-tile {html.escape(copy["icon"], quote=True)}" aria-hidden="true"></span>\n'
            f'        <span class="alm-root-proj__text"><strong>{html.escape(copy["title"])}{badge}</strong>'
            f'<small>{html.escape(copy["description"])}</small></span>\n'
            f'        <span class="alm-root-proj__arr" aria-hidden="true">&rarr;</span>\n'
            f"      </a>"
        )
    features_html = _home_features_html(output_dir, manifests)
    structured_data = json.dumps(
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebSite",
                    "@id": "https://alm4dataverse.github.io/#website",
                    "name": "ALM4Dataverse documentation",
                    "url": canonical,
                    "description": description,
                    "inLanguage": "en",
                    "publisher": {"@id": "https://alm4dataverse.github.io/#organization"},
                },
                {
                    "@type": "Organization",
                    "@id": "https://alm4dataverse.github.io/#organization",
                    "name": "ALM4Dataverse",
                    "url": canonical,
                },
            ],
        },
        indent=2,
    )
    items_html = "\n".join(items)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<link rel="canonical" href="{html.escape(canonical, quote=True)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ALM4Dataverse">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(description, quote=True)}">
<meta property="og:url" content="{html.escape(canonical, quote=True)}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{html.escape(title, quote=True)}">
<meta name="twitter:description" content="{html.escape(description, quote=True)}">
<link rel="icon" href="./assets/images/alm4dataverse-mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="./assets/stylesheets/brand.css">
<script type="application/ld+json">
{structured_data}
</script>
</head>
<body class="alm-root-page">
<header class="alm-root-header">
  <div class="alm-root-wrap">
    <a class="alm-root-brand" href="./"><img src="./assets/images/alm4dataverse-mark.svg" alt="" width="57" height="30">ALM4Dataverse</a>
  </div>
</header>
<main class="alm-root-hero">
  <div class="alm-root-wrap">
    <div class="alm-root-hero-top">
      <div class="alm-root-hero-copy">
        <span class="alm-root-eyebrow"><span aria-hidden="true"></span>Open-source tools for Microsoft Dataverse</span>
        <h1>Ship Dataverse software with <span class="alm-root-accent">confidence</span>.</h1>
        <p class="alm-root-lead">Start with ALM4Dataverse to put your releases under control, or read the guide first to decide how you want to work.</p>
      </div>
    </div>
{features_html}    <section class="alm-root-projects" aria-label="More tools">
      <h2>More tools</h2>
      <p class="alm-root-projects__sub">Use these alongside ALM4Dataverse or on their own. Each has its own documentation.</p>
      <div class="alm-root-projgrid">
{items_html}
      </div>
    </section>
  </div>
</main>
<footer class="alm-root-footer">
  <div class="alm-root-wrap">ALM4Dataverse — open-source tools for Microsoft Dataverse.</div>
</footer>
</body>
</html>
"""


def write_home_page(output_dir: Path, manifests: dict[str, Any], site_url: str) -> None:
    styles_dir = output_dir / "assets" / "stylesheets"
    images_dir = output_dir / "assets" / "images"
    styles_dir.mkdir(parents=True, exist_ok=True)
    images_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SITE_ROOT / "theme" / "assets" / "stylesheets" / "brand.css", styles_dir / "brand.css")
    mark = SITE_ROOT / "theme" / "assets" / "images" / "alm4dataverse-mark.svg"
    if mark.exists():
        shutil.copy2(mark, images_dir / "alm4dataverse-mark.svg")
    (output_dir / "index.html").write_text(
        home_page_html(output_dir, manifests, site_url), encoding="utf-8", newline="\n"
    )


def write_root_seo_files(output_dir: Path, manifests: dict[str, Any], site_url: str) -> int:
    base = site_url.rstrip("/") + "/"
    urls: list[str] = [base]
    for project_id in PROJECT_ORDER:
        manifest = manifests.get(project_id)
        if not manifest:
            continue
        project = PROJECTS[project_id]
        prefix = str(project["prefix"])
        prefix_dir = output_dir / prefix if prefix else output_dir
        indexed_version = str(manifest.get("stable") or "latest")
        indexed_dir = prefix_dir / indexed_version
        if not indexed_dir.exists():
            continue
        for index_file in sorted(indexed_dir.rglob("index.html")):
            urls.append(site_page_url(site_url, index_file.parent.relative_to(output_dir)))
    (output_dir / "robots.txt").write_text(
        "User-agent: *\n"
        "Allow: /\n"
        "\n"
        f"Sitemap: {base}sitemap.xml\n",
        encoding="utf-8",
        newline="\n",
    )
    lastmod = date.today().isoformat()
    sitemap_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url in urls:
        sitemap_lines.extend(
            [
                "  <url>",
                f"    <loc>{html.escape(url, quote=False)}</loc>",
                f"    <lastmod>{lastmod}</lastmod>",
                "  </url>",
            ]
        )
    sitemap_lines.append("</urlset>")
    (output_dir / "sitemap.xml").write_text(
        "\n".join(sitemap_lines) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    (output_dir / "404.html").write_text(not_found_html(base), encoding="utf-8", newline="\n")
    return len(urls)


def assemble_site(args: argparse.Namespace) -> None:
    versions_dir = Path(args.versions_dir).resolve()
    manifests_dir = Path(args.manifests_dir).resolve()
    output_dir = Path(args.output_dir).resolve()
    site_url = str(getattr(args, "site_url", "") or DEFAULT_SITE_URL)
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    copied: list[str] = []
    manifests: dict[str, Any] = {}
    project_versions: dict[str, Any] = {}
    for project_id in PROJECT_ORDER:
        project = PROJECTS[project_id]
        manifest_path = manifests_dir / f"{project_id}.json"
        if not manifest_path.exists():
            if args.allow_missing:
                continue
            raise RuntimeError(f"Documentation manifest not found: {manifest_path}")
        manifest = read_json(manifest_path)
        manifests[project_id] = manifest
        prefix = str(project["prefix"])
        prefix_dir = output_dir / prefix if prefix else output_dir
        prefix_dir.mkdir(parents=True, exist_ok=True)
        project_source_dir = versions_dir / project_id

        for item in manifest.get("builds", []):
            version = str(item["version"])
            source = project_source_dir / version
            if not source.exists():
                if args.allow_missing:
                    continue
                raise RuntimeError(f"Built documentation directory not found: {source}")
            destination = prefix_dir / version
            if not destination.exists():
                shutil.copytree(source, destination)
            copied.append(f"{prefix}{version}")
        stable_version = manifest.get("stable")
        if stable_version:
            stable_source = project_source_dir / str(stable_version)
            if not stable_source.exists():
                if not args.allow_missing:
                    raise RuntimeError(f"Built stable documentation directory not found: {stable_source}")
            elif not (prefix_dir / "stable").exists():
                shutil.copytree(stable_source, prefix_dir / "stable")
                copied.append(f"{prefix}stable")
        project_versions[project_id] = {
            "stable": stable_version,
            "versions": manifest.get("selector", []),
        }

    if not copied:
        raise RuntimeError("No built documentation versions were found.")

    write_json(output_dir / "versions.json", {"projects": project_versions})
    (output_dir / ".nojekyll").write_text("", encoding="utf-8")

    write_home_page(output_dir, manifests, site_url)

    unversioned = 0
    for project_id in PROJECT_ORDER:
        project = PROJECTS[project_id]
        prefix = str(project["prefix"])
        prefix_dir = output_dir / prefix if prefix else output_dir
        fallback_dir = prefix_dir / "stable"
        if not fallback_dir.exists():
            fallback_dir = prefix_dir / "latest"
        if not fallback_dir.exists():
            continue
        for stable_index in sorted(fallback_dir.rglob("index.html")):
            relative = stable_index.relative_to(fallback_dir)
            destination = prefix_dir / relative
            if destination.exists():
                continue
            target_path = (fallback_dir / relative).parent
            relative_url = os.path.relpath(target_path, destination.parent).replace("\\", "/") + "/"
            canonical = site_page_url(site_url, target_path.relative_to(output_dir))
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(
                redirect_html(
                    relative_url,
                    canonical,
                    title=str(project["site_name"]) + " documentation",
                    variant="notebook" if project_id == "enterprise-alm-for-power-platform" else "utility",
                ),
                encoding="utf-8",
                newline="\n",
            )
            unversioned += 1

    stable_aliases = 0
    for project_id in PROJECT_ORDER:
        project_info = project_versions.get(project_id)
        if not project_info or project_info.get("stable"):
            continue
        project = PROJECTS[project_id]
        prefix = str(project["prefix"])
        prefix_dir = output_dir / prefix if prefix else output_dir
        fallback_dir = prefix_dir / "latest"
        if not fallback_dir.exists():
            continue
        for latest_index in sorted(fallback_dir.rglob("index.html")):
            relative = latest_index.relative_to(fallback_dir)
            destination = prefix_dir / "stable" / relative
            if destination.exists():
                continue
            target_path = (fallback_dir / relative).parent
            relative_url = os.path.relpath(target_path, destination.parent).replace("\\", "/") + "/"
            canonical = site_page_url(site_url, target_path.relative_to(output_dir))
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(
                redirect_html(
                    relative_url,
                    canonical,
                    title=str(project["site_name"]) + " documentation",
                    variant="notebook" if project_id == "enterprise-alm-for-power-platform" else "utility",
                ),
                encoding="utf-8",
                newline="\n",
            )
            stable_aliases += 1

    legacy_redirects = 0

    def write_legacy_page_redirect(
        destination_dir: Path,
        target_dir: Path,
        title: str,
        variant: str,
    ) -> None:
        destination = destination_dir / "index.html"
        if destination.exists() or not target_dir.exists():
            return
        destination.parent.mkdir(parents=True, exist_ok=True)
        relative_url = os.path.relpath(target_dir, destination.parent).replace("\\", "/") + "/"
        canonical = site_page_url(site_url, target_dir.relative_to(output_dir))
        destination.write_text(
            redirect_html(relative_url, canonical, title=title, variant=variant),
            encoding="utf-8",
            newline="\n",
        )
        nonlocal legacy_redirects
        legacy_redirects += 1

    for legacy_prefix, project_id in LEGACY_PROJECT_PREFIXES.items():
        if project_id not in manifests:
            continue
        project = PROJECTS[project_id]
        prefix = str(project["prefix"])
        prefix_dir = output_dir / prefix
        legacy_dir = output_dir / legacy_prefix
        title = str(project["site_name"]) + " documentation"
        variant = "notebook" if project_id == "enterprise-alm-for-power-platform" else "utility"
        for version in ("stable", "latest"):
            source_version_dir = prefix_dir / version
            if not source_version_dir.exists():
                continue
            for source_index in sorted(source_version_dir.rglob("index.html")):
                relative = source_index.relative_to(source_version_dir)
                target_dir = prefix_dir / version / relative.parent
                write_legacy_page_redirect(legacy_dir / version / relative.parent, target_dir, title, variant)
                if version == "stable":
                    write_legacy_page_redirect(legacy_dir / relative.parent, target_dir, title, variant)
        for old_name, new_name in LEGACY_EBOOK_FILENAMES.get(project_id, {}).items():
            for version in ("stable", "latest"):
                target_file = prefix_dir / version / "ebook" / new_name
                if not target_file.exists():
                    continue
                for destination_dir in (
                    legacy_dir / version / "ebook",
                    legacy_dir / "ebook" if version == "stable" else None,
                ):
                    if destination_dir is None:
                        continue
                    destination = destination_dir / old_name
                    if destination.exists():
                        continue
                    destination_dir.mkdir(parents=True, exist_ok=True)
                    relative_url = os.path.relpath(target_file, destination_dir).replace("\\", "/")
                    canonical = site_url.rstrip("/") + "/" + target_file.relative_to(output_dir).as_posix()
                    destination.write_text(
                        redirect_html(relative_url, canonical, title=title, variant=variant),
                        encoding="utf-8",
                        newline="\n",
                    )
                    legacy_redirects += 1
    for project_id, page_redirects in LEGACY_PAGE_REDIRECTS.items():
        if project_id not in manifests:
            continue
        project = PROJECTS[project_id]
        prefix = str(project["prefix"])
        prefix_dir = output_dir / prefix
        title = str(project["site_name"]) + " documentation"
        variant = "notebook" if project_id == "enterprise-alm-for-power-platform" else "utility"
        legacy_prefixes = [
            legacy_prefix
            for legacy_prefix, legacy_project_id in LEGACY_PROJECT_PREFIXES.items()
            if legacy_project_id == project_id
        ]
        for old_path, new_path in page_redirects.items():
            for version in ("stable", "latest"):
                target_dir = prefix_dir / version / new_path
                if target_dir.exists():
                    write_legacy_page_redirect(prefix_dir / version / old_path, target_dir, title, variant)
                    for legacy_prefix in legacy_prefixes:
                        write_legacy_page_redirect(
                            output_dir / legacy_prefix / version / old_path, target_dir, title, variant
                        )
            stable_target = prefix_dir / "stable" / new_path
            if stable_target.exists():
                write_legacy_page_redirect(prefix_dir / old_path, stable_target, title, variant)
                for legacy_prefix in legacy_prefixes:
                    write_legacy_page_redirect(output_dir / legacy_prefix / old_path, stable_target, title, variant)
    if legacy_redirects:
        print(f"Generated {legacy_redirects} legacy project redirects.")
    sitemap_urls = write_root_seo_files(output_dir, manifests, site_url)
    print(
        f"Assembled {len(copied)} documentation versions into {output_dir} "
        f"(root landing page, {unversioned} unversioned fallback pages, "
        f"{stable_aliases} stable fallback aliases, {sitemap_urls} canonical sitemap URLs)."
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    versions_parser = subparsers.add_parser("versions", help="List recent stable documentation versions as JSON.")
    versions_parser.add_argument("--project", choices=PROJECT_ORDER, required=True)
    versions_parser.add_argument("--source-repo", required=True, help="Git URL or local checkout of the documentation source repository.")
    versions_parser.add_argument("--limit", type=int, default=10)
    versions_parser.add_argument("--output")

    build_parser = subparsers.add_parser("build", help="Build one project documentation version.")
    build_parser.add_argument("--project", choices=PROJECT_ORDER, required=True)
    build_parser.add_argument("--source-root", required=True)
    build_parser.add_argument("--catalog-root", default="")
    build_parser.add_argument("--site-root", default=str(SITE_ROOT))
    build_parser.add_argument("--output-dir", required=True)
    build_parser.add_argument("--version", default="latest")
    build_parser.add_argument("--selector-version", default="")
    build_parser.add_argument("--ref", default="")
    build_parser.add_argument("--repository", default="")
    build_parser.add_argument("--site-url", default="")
    build_parser.add_argument("--versions-file", default="")
    build_parser.add_argument("--compatibility-json", default="")
    build_parser.add_argument("--keep-work-dir", action="store_true")

    assemble_parser = subparsers.add_parser("assemble", help="Assemble built project versions into one Pages site.")
    assemble_parser.add_argument("--versions-dir", required=True)
    assemble_parser.add_argument("--manifests-dir", required=True)
    assemble_parser.add_argument("--output-dir", required=True)
    assemble_parser.add_argument("--site-url", default=DEFAULT_SITE_URL)
    assemble_parser.add_argument("--allow-missing", action="store_true")

    args = parser.parse_args(argv)
    if args.command == "versions":
        manifest = build_versions_manifest(args.project, args.source_repo, args.limit)
        if args.output:
            write_json(Path(args.output), manifest)
        else:
            print(json.dumps(manifest))
        return 0
    if args.command == "build":
        build_site(args)
        return 0
    if args.command == "assemble":
        assemble_site(args)
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())

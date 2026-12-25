---
hide:
  - navigation
  - toc
  - path
title: ALM4Dataverse
description: Source-controlled application lifecycle management for Microsoft Dataverse, using Azure DevOps or GitHub Actions.
---

<div class="alm-home">
  <section class="alm-hero">
    <div class="alm-hero__inner">
      <div class="alm-hero__copy">
        <div class="alm-hero__eyebrow">Source-controlled ALM for Microsoft Dataverse</div>
        <h1>Build once. Promote with <span class="alm-hero__accent">confidence</span>.</h1>
        <p class="alm-hero__lead">
          Export maker changes, build a numbered deployment package, and promote that same
          package through test and production on GitHub Actions or Azure DevOps.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="getting-started/quickstart-github/"><span class="alm-glyph alm-i-github" aria-hidden="true"></span>GitHub Actions quickstart</a>
          <a class="alm-btn alm-btn--ghost" href="getting-started/quickstart-azdo/"><span class="alm-glyph alm-i-azdo" aria-hidden="true"></span>Azure DevOps quickstart</a>
        </div>
        <p class="alm-hero__faq">
          <a href="faqs/#should-i-use-azure-devops-or-github">Compare GitHub and Azure DevOps</a>
          or <a href="start-here/">find the page for your task</a>.
        </p>
        <div class="alm-hero__meta">
          <span>Guided setup</span>
          <span>Pinned dependencies</span>
          <span>Deployment validation</span>
          <span>Environment approvals</span>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="usage/troubleshooting/">
              <span class="alm-glyph alm-i-play alm-start-card__icon" aria-hidden="true"></span>
              <strong>Investigate a failed run</strong>
              <span>Check what changed before you retry an import or deployment.</span>
            </a>
          </li>
          <li>
            <a href="setup/automated-setup/">
              <span class="alm-glyph alm-i-sparkles alm-start-card__icon" aria-hidden="true"></span>
              <strong>Run guided setup</strong>
              <span>Choose settings, preview changes, and generate your workflows or pipelines.</span>
            </a>
          </li>
          <li>
            <a href="compatibility/">
              <span class="alm-glyph alm-i-shield-check alm-start-card__icon" aria-hidden="true"></span>
              <strong>Check version support</strong>
              <span>See which ALM4Dataverse versions support a feature.</span>
            </a>
          </li>
          <li>
            <a href="config/alm-config/">
              <span class="alm-glyph alm-i-search alm-start-card__icon" aria-hidden="true"></span>
              <strong>Look up a setting</strong>
              <span>Read the reference for application and deployment settings.</span>
            </a>
          </li>
        </ul>
      </aside>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>How ALM4Dataverse works</h2>
        <p>Guided setup generates your workflows or pipelines. Use an integration branch for maker exports if changes need review before they reach the release branch.</p>
      </div>
      <div class="alm-steps">
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-upload" aria-hidden="true"></span>EXPORT</span>
          <p>Copy solutions and configuration data from your development environment into source control.</p>
          <a href="usage/exporting-changes/">Exporting changes &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-package" aria-hidden="true"></span>BUILD</span>
          <p>Create one numbered deployment package with a dependency lock and optional checks.</p>
          <a href="usage/building-releases/">Building releases &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-send" aria-hidden="true"></span>DEPLOY</span>
          <p>Deploy that same package to your test and production environments.</p>
          <a href="usage/deploying/">Deploying &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-download" aria-hidden="true"></span>IMPORT</span>
          <p>Synchronize development from source with unmanaged solutions. Save outstanding maker changes first.</p>
          <a href="usage/importing-changes/">Importing changes &rarr;</a>
        </article>
      </div>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>What you can configure</h2>
        <p>Common capabilities you can set up during guided setup for your workflows and pipelines.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="usage/adding-dataverse-components/">
          <span class="alm-icon-tile alm-i-layers" aria-hidden="true"></span>
          <strong>Solutions and components</strong>
          <span>Solutions in dependency order, plug-ins, Code Apps, web resources and classic Power Pages sites.</span>
        </a>
        <a class="alm-link-card" href="usage/versioning-configuration-data/">
          <span class="alm-icon-tile alm-i-database" aria-hidden="true"></span>
          <strong>Configuration data</strong>
          <span>Export and deploy Dataverse records, with optional FetchXML queries.</span>
        </a>
        <a class="alm-link-card" href="usage/adding-azure-resources/">
          <span class="alm-icon-tile alm-i-cloud" aria-hidden="true"></span>
          <strong>Azure resources</strong>
          <span>Validate Bicep or Terraform modules and check what happens if a later step fails.</span>
        </a>
        <a class="alm-link-card" href="usage/writing-hooks/">
          <span class="alm-icon-tile alm-i-zap" aria-hidden="true"></span>
          <strong>Hooks</strong>
          <span>Run your own PowerShell at export, build and deployment stages.</span>
        </a>
        <a class="alm-link-card" href="usage/managed-identities/">
          <span class="alm-icon-tile alm-i-id-card" aria-hidden="true"></span>
          <strong>Managed identities</strong>
          <span>Deploy plug-in managed identities without storing credentials.</span>
        </a>
        <a class="alm-link-card" href="usage/building-releases/">
          <span class="alm-icon-tile alm-i-shield-check" aria-hidden="true"></span>
          <strong>Release checks</strong>
          <span>Check the package and rehearse an upgrade in a validation environment.</span>
        </a>
      </div>
    </div>
  </section>

  <!-- if concepts/principles.md -->
  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Plan how you'll work</h2>
        <p>Decide these before production depends on them. Not sure ALM4Dataverse fits? <a href="concepts/why-alm4dataverse/">Compare it with the alternatives</a>, including when to choose one of them.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="concepts/environments/">
          <span class="alm-icon-tile alm-i-layers" aria-hidden="true"></span>
          <strong>Environments</strong>
          <span>How many you need, what each is for and when to isolate development.</span>
        </a>
        <a class="alm-link-card" href="concepts/solutions/">
          <span class="alm-icon-tile alm-i-package" aria-hidden="true"></span>
          <strong>Solutions</strong>
          <span>Where to split them, and what an upgrade deletes.</span>
        </a>
        <a class="alm-link-card" href="concepts/source-control/">
          <span class="alm-icon-tile alm-i-branch" aria-hidden="true"></span>
          <strong>Source control</strong>
          <span>What belongs in Git, and how to protect the path to production.</span>
        </a>
        <a class="alm-link-card" href="concepts/testing/">
          <span class="alm-icon-tile alm-i-shield-check" aria-hidden="true"></span>
          <strong>Testing</strong>
          <span>What each check proves, and what still needs a person.</span>
        </a>
        <a class="alm-link-card" href="concepts/approvals-and-releases/">
          <span class="alm-icon-tile alm-i-send" aria-hidden="true"></span>
          <strong>Approvals</strong>
          <span>Who decides, how often you release, and how to release later.</span>
        </a>
        <a class="alm-link-card" href="concepts/recovery-and-operations/">
          <span class="alm-icon-tile alm-i-refresh" aria-hidden="true"></span>
          <strong>Recovery</strong>
          <span>When to retry, fix forward or restore.</span>
        </a>
      </div>
    </div>
  </section>
  <!-- endif -->

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Choose your platform</h2>
        <p>Both platforms share the same setup flow, release process and deployment automation.</p>
      </div>
      <div class="alm-platform-grid">
        <article class="alm-platform">
          <h3><span class="alm-glyph alm-i-branch" aria-hidden="true"></span>GitHub Actions</h3>
          <p>Use environment reviewers where your plan supports them. Manual promotion records stage order, not independent approval.</p>
          <div class="alm-platform__links">
            <a class="alm-btn alm-btn--dark" href="getting-started/quickstart-github/">GitHub Actions quickstart</a>
            <a class="alm-link-arrow" href="setup/github-manual-setup/">Manual setup</a>
          </div>
        </article>
        <article class="alm-platform">
          <h3><span class="alm-glyph alm-i-cloud" aria-hidden="true"></span>Azure DevOps</h3>
          <p>Guided setup creates Azure Pipelines with service connections, environments and variable groups.</p>
          <div class="alm-platform__links">
            <a class="alm-btn alm-btn--dark" href="getting-started/quickstart-azdo/">Azure DevOps quickstart</a>
            <a class="alm-link-arrow" href="setup/azdo-manual-setup/">Manual setup</a>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner alm-showcase">
      <div class="alm-showcase__copy">
        <h2>Set up your workflows or pipelines automatically</h2>
        <p>Guided setup walks through the choices for GitHub Actions or Azure DevOps, previews the files it will create or update, and generates the workflows or pipelines your application needs. Run <code>.\setup-github.ps1 -Console</code> or <code>.\setup-azdo.ps1 -Console</code> to use the terminal menu instead.</p>
        <ul class="alm-checklist">
          <li>Some creation prompts take effect immediately. Check what has already been applied before you cancel.</li>
          <li>Works with new and existing repositories</li>
          <li>Re-run setup when your application or release process changes</li>
        </ul>
        <a class="alm-link-arrow" href="setup/automated-setup/">Read the setup guide &rarr;</a>
      </div>
      <div class="alm-shot-frame">
        <img src="setup/screenshots/github-menu-existing-repository.png" alt="GitHub Actions setup menu with configuration sections and actions to preview and apply changes" loading="lazy">
      </div>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner alm-showcase">
      <div class="alm-showcase__copy">
        <h2>Project dashboard</h2>
        <p><strong>PREVIEW.</strong> Check the underlying runs: results may be incomplete or incorrect. Running <code>.\setup-github.ps1 -Dashboard</code> or <code>.\setup-azdo.ps1 -Dashboard</code> directly gives a read-only view. Open the dashboard from guided setup to take action.</p>
        <ul class="alm-checklist">
          <li>Review pending approvals and start read-only COMPARE runs (PREVIEW)</li>
          <li>Promote a selected build. Redeploying an older build does not undo data changes.</li>
          <li>Open branch and environment editors directly from the dashboard</li>
        </ul>
        <a class="alm-link-arrow" href="setup/automated-setup/#project-dashboard-preview">Read about the project dashboard &rarr;</a>
      </div>
      <div class="alm-shot-frame alm-shot-frame--natural">
        <img src="setup/screenshots/github-dashboard.png" alt="Preview project dashboard showing branch lanes, recent commits, environments, jobs, deployments, approvals and release actions" loading="lazy">
      </div>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Reference</h2>
        <p>Detailed reference pages for day-to-day work and customization.</p>
      </div>
      <div class="alm-doc-links">
        <a class="alm-doc-link" href="usage/updating/">
          <span class="alm-icon-tile alm-i-refresh" aria-hidden="true"></span>
          <strong>Updating</strong>
          <span>Shared-code updates, forks, re-running setup and credentials.</span>
        </a>
        <a class="alm-doc-link" href="config/alm-config/">
          <span class="alm-icon-tile alm-i-sliders" aria-hidden="true"></span>
          <strong>Configuration reference</strong>
          <span>Settings for builds, deployments and shared workflows.</span>
        </a>
        <a class="alm-doc-link" href="cli/overview/">
          <span class="alm-icon-tile alm-i-terminal" aria-hidden="true"></span>
          <strong>alm4d CLI</strong>
          <span>Commands, plans, change sets and day-to-day operations.</span>
        </a>
        <a class="alm-doc-link" href="faqs/">
          <span class="alm-icon-tile alm-i-help" aria-hidden="true"></span>
          <strong>FAQs</strong>
          <span>Platform choices, responsibilities and common questions.</span>
        </a>
      </div>
      <p class="alm-help-line">Questions or problems? Read the <a href="faqs/">FAQs</a>, check <a href="usage/troubleshooting/">troubleshooting</a>, or open an issue on <a href="https://github.com/ALM4Dataverse/ALM4Dataverse" target="_blank" rel="noopener">GitHub</a>.</p>
    </div>
  </section>
</div>

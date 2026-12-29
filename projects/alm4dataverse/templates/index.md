---
hide:
  - navigation
  - toc
  - path
title: ALM4Dataverse
description: Source-controlled application lifecycle management for Microsoft Dataverse, using Azure DevOps, GitHub Actions or GitLab CI.
---

<div class="alm-home">
  <section class="alm-hero">
    <div class="alm-hero__inner">
      <div class="alm-hero__copy">
        <div class="alm-hero__eyebrow">Source-controlled ALM for Microsoft Dataverse</div>
        <h1>Build once. Promote with <span class="alm-hero__accent">confidence</span>.</h1>
        <p class="alm-hero__lead">
          Save your Power Platform changes in Git, turn them into one numbered package, and send
          that same package to test and then production. Guided setup creates the automation for you.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="getting-started/quickstart-github/"><span class="alm-glyph alm-i-github" aria-hidden="true"></span>GitHub Actions quickstart</a>
          <a class="alm-btn alm-btn--ghost" href="getting-started/quickstart-azdo/"><span class="alm-glyph alm-i-azdo" aria-hidden="true"></span>Azure DevOps quickstart</a>
<!-- if getting-started/quickstart-gitlab.md -->
          <a class="alm-btn alm-btn--ghost" href="getting-started/quickstart-gitlab/"><span class="alm-glyph alm-i-gitlab" aria-hidden="true"></span>GitLab CI quickstart</a>
<!-- endif -->
        </div>
        <p class="alm-hero__faq">
          <a href="setup/platform-limitations/">Compare your platform options</a>
          if you haven't chosen.
        </p>
        <div class="alm-hero__meta">
          <span>Free and open source</span>
          <span>No pipelines to write</span>
          <span>Works from XrmToolBox</span>
          <span>No Managed Environments needed</span>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="setup-walkthrough/">
              <span class="alm-glyph alm-i-play alm-start-card__icon" aria-hidden="true"></span>
              <strong>See it working</strong>
              <span>Watch setup and a deployment in one minute.</span>
            </a>
          </li>
          <!-- if concepts/why-alm4dataverse.md -->
          <li>
            <a href="concepts/why-alm4dataverse/">
              <span class="alm-glyph alm-i-search alm-start-card__icon" aria-hidden="true"></span>
              <strong>Decide if it fits</strong>
              <span>Compare it with Power Platform Pipelines and with building your own.</span>
            </a>
          </li>
          <!-- endif -->
          <!-- if getting-started/prepare.md -->
          <li>
            <a href="getting-started/prepare/">
              <span class="alm-glyph alm-i-sparkles alm-start-card__icon" aria-hidden="true"></span>
              <strong>Set up your first app</strong>
              <span>Check what you need, then follow an illustrated quickstart.</span>
            </a>
          </li>
          <!-- endif -->
          <!-- if concepts/how-your-team-works.md -->
          <li>
            <a href="concepts/how-your-team-works/">
              <span class="alm-glyph alm-i-branch alm-start-card__icon" aria-hidden="true"></span>
              <strong>Learn what changes for your team</strong>
              <span>See a normal week, who does what and why.</span>
            </a>
          </li>
          <!-- endif -->
        </ul>
      </aside>
    </div>
  </section>

  <section class="alm-section alm-section--returning">
    <div class="alm-section__inner">
      <p class="alm-help-line"><strong>Already using it?</strong> <a href="usage/troubleshooting/">Fix a failed run</a> &middot; <a href="config/alm-config/#find-a-setting">Find a setting</a> &middot; <a href="usage/deploying/">Deploy a build</a> &middot; <a href="usage/updating/">Update ALM4Dataverse</a> &middot; <a href="cli/overview/">Use the command line</a></p>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>How it works</h2>
        <p>Makers keep building in Power Apps, Power Automate and Copilot Studio. These four jobs do the rest, and you run them from your repository's automation or the dashboard (preview).</p>
      </div>
      <div class="alm-steps">
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-upload" aria-hidden="true"></span>EXPORT</span>
          <p>Copies your solutions and chosen data from development into Git, so every change is recorded and can be reviewed.</p>
          <a href="usage/exporting-changes/">Exporting changes &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-package" aria-hidden="true"></span>BUILD</span>
          <p>Makes one numbered package from what's in Git, and runs the checks you turn on.</p>
          <a href="usage/building-releases/">Building releases &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-send" aria-hidden="true"></span>DEPLOY</span>
          <p>Installs that exact package in test, then production, with each environment's own connections and settings.</p>
          <a href="usage/deploying/">Deploying &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-download" aria-hidden="true"></span>IMPORT</span>
          <p>Brings development up to date with Git, for example after two people's work is combined.</p>
          <a href="usage/importing-changes/">Importing changes &rarr;</a>
        </article>
      </div>
    </div>
  </section>

  <!-- if concepts/how-your-team-works.md -->
  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Which route suits you?</h2>
        <p>ALM4Dataverse isn't always the answer. <a href="concepts/why-alm4dataverse/">Read the full comparison</a>, including when not to use it.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="concepts/why-alm4dataverse/#when-something-simpler-is-enough">
          <span class="alm-icon-tile alm-i-play" aria-hidden="true"></span>
          <strong>Power Platform Pipelines</strong>
          <span>Best when each release is one solution, makers deploy it themselves, and your targets can be Managed Environments.</span>
        </a>
        <a class="alm-link-card" href="concepts/why-alm4dataverse/#what-alm4dataverse-adds">
          <span class="alm-icon-tile alm-i-package" aria-hidden="true"></span>
          <strong>ALM4Dataverse</strong>
          <span>Best when solutions, code, data and scripts must release together, or changes need review before they're built.</span>
        </a>
        <a class="alm-link-card" href="concepts/why-alm4dataverse/#what-building-your-own-costs">
          <span class="alm-icon-tile alm-i-code" aria-hidden="true"></span>
          <strong>Your own pipelines</strong>
          <span>Best when you need something neither route can do, and you have people to maintain it for years.</span>
        </a>
      </div>
    </div>
  </section>
  <!-- endif -->

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>What a release can carry</h2>
        <p>Start with your solutions and add the rest when you need it. <a href="usage/adding-dataverse-components/">See everything you can include</a>.</p>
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
        <p>Decide these before production depends on them. Each page gives you a default and says when to choose differently.</p>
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
        <p>Each platform uses the same setup flow, release process and deployment automation.</p>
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
<!-- if getting-started/quickstart-gitlab.md -->
        <article class="alm-platform">
          <h3><span class="alm-glyph alm-i-gitlab" aria-hidden="true"></span>GitLab CI</h3>
          <p>Guided setup creates GitLab CI pipelines with project variables, protected environments and approval gates.</p>
          <div class="alm-platform__links">
            <a class="alm-btn alm-btn--dark" href="getting-started/quickstart-gitlab/">GitLab CI quickstart</a>
            <a class="alm-link-arrow" href="setup/gitlab-manual-setup/">Manual setup</a>
          </div>
        </article>
<!-- endif -->
      </div>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner alm-showcase">
      <div class="alm-showcase__copy">
        <h2>Set up your workflows or pipelines automatically</h2>
        <p>Guided setup walks through the choices for your platform, previews the files it will create or update, and generates the workflows or pipelines your application needs. Run <code>.\setup-github.ps1 -Console</code> or <code>.\setup-azdo.ps1 -Console</code>
<!-- if getting-started/quickstart-gitlab.md -->
        or <code>.\setup-gitlab.ps1 -Console</code>
<!-- endif -->
        to use the terminal menu instead.</p>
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
        <p><strong>PREVIEW.</strong> Check the underlying runs: results may be incomplete or incorrect. Running setup with <code>-Dashboard</code> directly gives a read-only view. Open the dashboard from guided setup to take action.</p>
        <ul class="alm-checklist">
          <li>Review pending approvals and start read-only COMPARE runs (PREVIEW)</li>
          <li>Promote a selected build. Redeploying an older build does not undo data changes.</li>
          <li>Open branch and environment editors directly from the dashboard</li>
        </ul>
        <a class="alm-link-arrow" href="setup/project-dashboard/">Read about the project dashboard &rarr;</a>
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

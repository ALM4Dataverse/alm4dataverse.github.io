---
hide:
  - navigation
  - toc
  - path
title: ALM4Dataverse Setup and Dashboard
description: Set up ALM4Dataverse projects and open their project dashboard inside Power Platform ToolBox or XrmToolBox.
---

<div class="alm-home">
  <section class="alm-hero">
    <div class="alm-hero__inner">
      <div class="alm-hero__copy">
        <div class="alm-hero__eyebrow">Desktop tool for Power Platform ToolBox and XrmToolBox</div>
        <h1>ALM4Dataverse Setup and Dashboard</h1>
        <p class="alm-hero__lead">
          Install ALM4Dataverse Setup and Dashboard from the XrmToolBox Tool Library, or sideload
          it in Power Platform ToolBox Desktop while the marketplace listing is waiting for
          approval. Run the setup wizard for a Dataverse application repository, review changes
          before applying them, and open the project dashboard.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="guide/">User guide</a>
          <a class="alm-btn alm-btn--ghost" href="#screenshots">See screenshots</a>
        </div>
        <div class="alm-hero__meta">
          <span>Guided setup</span>
          <span>Preview changes</span>
          <span>Setup results</span>
          <span>Project dashboard</span>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="guide/#install">
              <span class="alm-glyph alm-i-download alm-start-card__icon" aria-hidden="true"></span>
              <strong>Install the tool</strong>
              <span>Use XrmToolBox on Windows, or sideload the tool in Power Platform ToolBox Desktop.</span>
            </a>
          </li>
          <li>
            <a href="guide/#review-changes-before-applying">
              <span class="alm-glyph alm-i-eye alm-start-card__icon" aria-hidden="true"></span>
              <strong>Review changes before applying</strong>
              <span>See what setup will change and confirm the affected environments.</span>
            </a>
          </li>
          <li>
            <a href="guide/#setup-results">
              <span class="alm-glyph alm-i-list-check alm-start-card__icon" aria-hidden="true"></span>
              <strong>Understand the results</strong>
              <span>See what completed, failed or still needs attention.</span>
            </a>
          </li>
          <li>
            <a href="#screenshots">
              <span class="alm-glyph alm-i-image alm-start-card__icon" aria-hidden="true"></span>
              <strong>Browse screenshots</strong>
              <span>Setup, preview, confirmation and dashboard examples.</span>
            </a>
          </li>
        </ul>
      </aside>
    </div>
  </section>

  <section class="alm-section alm-section--tinted" id="screenshots">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Screenshots</h2>
        <p>Setup and dashboard screens from Power Platform ToolBox Desktop and XrmToolBox.</p>
      </div>
      <div class="alm-shot-grid">
        <figure class="alm-shot-card">
          <img src="images/setup-launcher.png" alt="ALM4Dataverse Setup and Dashboard main page with the selected ALM4Dataverse version" loading="lazy">
          <figcaption>ALM4Dataverse Setup and Dashboard main page</figcaption>
        </figure>
        <figure class="alm-shot-card">
          <img src="images/xrmtoolbox-tools-list.png" alt="ALM4Dataverse Setup and Dashboard in the XrmToolBox tools list" loading="lazy">
          <figcaption>Open the tool from the XrmToolBox tools list</figcaption>
        </figure>
        <figure class="alm-shot-card">
          <img src="images/xrmtoolbox-launcher.png" alt="XrmToolBox launcher with a demo repository selected" loading="lazy">
          <figcaption>Choose a repository in the XrmToolBox launcher</figcaption>
        </figure>
        <figure class="alm-shot-card">
          <img src="images/setup-wizard-in-ppbt.png" alt="The ALM4Dataverse setup wizard embedded in Power Platform ToolBox" loading="lazy">
          <figcaption>Run the setup wizard inside Power Platform ToolBox</figcaption>
        </figure>
        <figure class="alm-shot-card">
          <img src="images/xrmtoolbox-wizard.png" alt="The ALM4Dataverse setup wizard embedded in XrmToolBox" loading="lazy">
          <figcaption>Run the setup wizard inside XrmToolBox</figcaption>
        </figure>
        <!-- if images/setup-create-shared-repository.png -->
        <figure class="alm-shot-card">
          <img src="images/setup-create-shared-repository.png" alt="Form for creating a shared ALM4Dataverse repository without setting up an application" loading="lazy">
          <figcaption>Create a shared repository on its own</figcaption>
        </figure>
        <!-- endif -->
        <!-- if images/setup-update-shared-repository.png -->
        <figure class="alm-shot-card">
          <img src="images/setup-update-shared-repository.png" alt="Form for updating a shared ALM4Dataverse repository to a newer release" loading="lazy">
          <figcaption>Update a shared repository to a newer release</figcaption>
        </figure>
        <!-- endif -->
        <figure class="alm-shot-card">
          <img src="images/project-dashboard-preview.png" alt="ALM4Dataverse project dashboard preview showing branch lanes, environments, deployments and approvals" loading="lazy">
          <figcaption>Open the project dashboard for a configured repository</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>What you can do</h2>
        <p>Set up your application repository and review its progress from one tool.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="guide/#install">
          <span class="alm-icon-tile alm-i-window" aria-hidden="true"></span>
          <strong>Use XrmToolBox on Windows</strong>
          <span>Install ALM4Dataverse Setup and Dashboard from the XrmToolBox Tool Library.</span>
        </a>
        <a class="alm-link-card" href="power-platform-toolbox-sideload/">
          <span class="alm-icon-tile alm-i-monitor" aria-hidden="true"></span>
          <strong>Sideload in Power Platform ToolBox Desktop</strong>
          <span>Coming soon to the marketplace; sideload it while the listing waits for approval.</span>
        </a>
        <!-- if images/setup-create-shared-repository.png -->
        <a class="alm-link-card" href="guide/#shared-repository-only">
          <span class="alm-icon-tile alm-i-layout" aria-hidden="true"></span>
          <strong>Manage a shared repository</strong>
          <span>Create your organization's own ALM4Dataverse copy, or update it to a newer release.</span>
        </a>
        <!-- endif -->
        <a class="alm-link-card" href="guide/#review-changes-before-applying">
          <span class="alm-icon-tile alm-i-eye" aria-hidden="true"></span>
          <strong>Preview changes first</strong>
          <span>Review planned changes before anything is applied.</span>
        </a>
        <a class="alm-link-card" href="guide/#confirm-and-apply">
          <span class="alm-icon-tile alm-i-check-circle" aria-hidden="true"></span>
          <strong>Confirm and apply</strong>
          <span>Confirm the repository, environments and planned actions.</span>
        </a>
        <a class="alm-link-card" href="guide/#setup-results">
          <span class="alm-icon-tile alm-i-list-check" aria-hidden="true"></span>
          <strong>Check the results</strong>
          <span>See completed, failed, skipped and unconfirmed actions.</span>
        </a>
        <a class="alm-link-card" href="#screenshots">
          <span class="alm-icon-tile alm-i-image" aria-hidden="true"></span>
          <strong>View the screenshots</strong>
          <span>See setup and dashboard examples from both apps.</span>
        </a>
      </div>
      <p class="alm-help-line">
        Read the <a href="guide/">user guide</a> for installation, setup and troubleshooting.
      </p>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>More about setup and the dashboard</h2>
        <p>Details in the ALM4Dataverse {{MAIN_DOCS_VERSION}} documentation.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="{{MAIN_DOCS_BASE}}/setup/automated-setup/">
          <span class="alm-icon-tile alm-i-book" aria-hidden="true"></span>
          <strong>Setup guide</strong>
          <span>How guided setup works for GitHub Actions and Azure DevOps.</span>
        </a>
        <a class="alm-link-card" href="{{MAIN_DOCS_BASE}}/setup/automated-setup/#project-dashboard-preview">
          <span class="alm-icon-tile alm-i-layout" aria-hidden="true"></span>
          <strong>Project dashboard</strong>
          <span>What the dashboard shows and how to use it.</span>
        </a>
        <a class="alm-link-card" href="{{MAIN_DOCS_BASE}}/config/alm-config/">
          <span class="alm-icon-tile alm-i-sliders" aria-hidden="true"></span>
          <strong>Configuration reference</strong>
          <span>Every setup and deployment setting.</span>
        </a>
      </div>
    </div>
  </section>
</div>

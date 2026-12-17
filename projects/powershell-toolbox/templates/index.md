---
hide:
  - navigation
  - toc
  - path
title: Dataverse PowerShell Scripting Workspace
description: Write and run PowerShell scripts against Dataverse inside Power Platform ToolBox or XrmToolBox on Windows.
---

<div class="alm-home">
  <section class="alm-hero">
    <div class="alm-hero__inner">
      <div class="alm-hero__copy">
        <div class="alm-hero__eyebrow">PowerShell workspace for Power Platform ToolBox</div>
        <h1>Dataverse PowerShell Scripting Workspace</h1>
        <p class="alm-hero__lead">
          Write and run PowerShell scripts against Dataverse inside Power Platform ToolBox.
          The workspace gives you a console, a script editor with cmdlet completion, built-in
          cmdlet help and a script gallery, using the Dataverse environment selected in ToolBox.
          It is also available as an XrmToolBox plugin on Windows.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="guide/">User guide</a>
          <a class="alm-btn alm-btn--ghost" href="#screenshots">See screenshots</a>
        </div>
        <div class="alm-hero__meta">
          <span>Console and script editor</span>
          <span>Cmdlet completion</span>
          <span>Script gallery</span>
          <span>Confirmation controls</span>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="guide/">
              <span class="alm-glyph alm-i-book alm-start-card__icon" aria-hidden="true"></span>
              <strong>Open the user guide</strong>
              <span>Get started with the workspace and its main features.</span>
            </a>
          </li>
          <li>
            <a href="guide/#connections">
              <span class="alm-glyph alm-i-plug alm-start-card__icon" aria-hidden="true"></span>
              <strong>Work with connections</strong>
              <span>Use the environment selected in Power Platform ToolBox.</span>
            </a>
          </li>
          <li>
            <a href="guide/#safety">
              <span class="alm-glyph alm-i-shield-check alm-start-card__icon" aria-hidden="true"></span>
              <strong>Control confirmations</strong>
              <span>Choose when changing Dataverse data needs confirmation.</span>
            </a>
          </li>
          <li>
            <a href="guide/#requirements">
              <span class="alm-glyph alm-i-check-square alm-start-card__icon" aria-hidden="true"></span>
              <strong>Check what you need</strong>
              <span>Power Platform ToolBox Desktop 1.2.8 or later, .NET 10, PowerShell 7 and a Dataverse connection.</span>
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
        <p>The workspace, completion, script gallery and XrmToolBox view.</p>
      </div>
      <div class="alm-shot-grid">
        <figure class="alm-shot-card">
          <img src="images/screens/pptb-workspace.png" alt="Dataverse PowerShell Scripting Workspace open in Power Platform ToolBox" loading="lazy">
          <figcaption>Workspace open in Power Platform ToolBox</figcaption>
        </figure>
        <figure class="alm-shot-card">
          <img src="images/screens/pptb-completion.png" alt="PowerShell console showing cmdlet completion suggestions" loading="lazy">
          <figcaption>Cmdlet completion in the console</figcaption>
        </figure>
        <figure class="alm-shot-card">
          <img src="images/screens/pptb-gallery.png" alt="Script gallery with search, tags and script cards" loading="lazy">
          <figcaption>Browse and share scripts in the gallery</figcaption>
        </figure>
        <figure class="alm-shot-card">
          <img src="images/screens/xrmtoolbox-connected.png" alt="Workspace connected to a Dataverse environment in XrmToolBox" loading="lazy">
          <figcaption>Connected workspace in XrmToolBox</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>What you can do</h2>
        <p>Script Dataverse from inside Power Platform ToolBox.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="guide/">
          <span class="alm-icon-tile alm-i-terminal" aria-hidden="true"></span>
          <strong>Run scripts in a console</strong>
          <span>Work in multiple console tabs with cmdlet completion.</span>
        </a>
        <a class="alm-link-card" href="guide/">
          <span class="alm-icon-tile alm-i-code" aria-hidden="true"></span>
          <strong>Write and run scripts</strong>
          <span>Edit scripts with completion, then run them in a fresh console.</span>
        </a>
        <a class="alm-link-card" href="guide/">
          <span class="alm-icon-tile alm-i-search" aria-hidden="true"></span>
          <strong>Look up cmdlet help</strong>
          <span>See syntax, parameters and examples for the selected cmdlet.</span>
        </a>
        <a class="alm-link-card" href="guide/#script-gallery">
          <span class="alm-icon-tile alm-i-grid" aria-hidden="true"></span>
          <strong>Use the script gallery</strong>
          <span>Search, load, share, vote on and comment on community scripts.</span>
        </a>
        <a class="alm-link-card" href="guide/#safety">
          <span class="alm-icon-tile alm-i-shield" aria-hidden="true"></span>
          <strong>Choose confirmation levels</strong>
          <span>Decide when changing Dataverse data needs confirmation.</span>
        </a>
        <a class="alm-link-card" href="#screenshots">
          <span class="alm-icon-tile alm-i-image" aria-hidden="true"></span>
          <strong>View the screenshots</strong>
          <span>See the workspace, console, gallery and XrmToolBox view.</span>
        </a>
      </div>
      <p class="alm-help-line">
        Read the <a href="guide/">user guide</a> for connections, safety controls and requirements.
      </p>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>More about scripting</h2>
        <p>Guidance and cmdlet details in the Dataverse PowerShell {{MAIN_DOCS_VERSION}} documentation.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="{{MAIN_DOCS_BASE}}/getting-started/quickstart/">
          <span class="alm-icon-tile alm-i-play" aria-hidden="true"></span>
          <strong>Quick start</strong>
          <span>Connect and run your first Dataverse queries and updates.</span>
        </a>
        <a class="alm-link-card" href="{{MAIN_DOCS_BASE}}/getting-started/authentication/">
          <span class="alm-icon-tile alm-i-key" aria-hidden="true"></span>
          <strong>Authentication</strong>
          <span>Choose how scripts sign in to Dataverse.</span>
        </a>
        <a class="alm-link-card" href="{{MAIN_DOCS_BASE}}/core-concepts/querying/">
          <span class="alm-icon-tile alm-i-search" aria-hidden="true"></span>
          <strong>Querying records</strong>
          <span>Filter, page, sort and query Dataverse records.</span>
        </a>
        <a class="alm-link-card" href="{{MAIN_DOCS_BASE}}/core-concepts/creating-updating/">
          <span class="alm-icon-tile alm-i-edit" aria-hidden="true"></span>
          <strong>Creating and updating records</strong>
          <span>Create, update and upsert records.</span>
        </a>
        <a class="alm-link-card" href="{{MAIN_DOCS_BASE}}/core-concepts/error-handling/">
          <span class="alm-icon-tile alm-i-alert" aria-hidden="true"></span>
          <strong>Error handling and batches</strong>
          <span>Retry, batching and error handling guidance.</span>
        </a>
        <a class="alm-link-card" href="{{MAIN_DOCS_BASE}}/cmdlets/">
          <span class="alm-icon-tile alm-i-terminal" aria-hidden="true"></span>
          <strong>Cmdlet reference</strong>
          <span>Syntax, parameters and examples for every cmdlet.</span>
        </a>
      </div>
    </div>
  </section>
</div>

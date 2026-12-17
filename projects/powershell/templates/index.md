---
hide:
  - navigation
  - toc
  - path
title: Rnwood.Dataverse.Data.PowerShell
description: A PowerShell module for connecting to Microsoft Dataverse to query and update data, solutions and customizations.
---

<div class="alm-home">
  <section class="alm-hero">
    <div class="alm-hero__inner">
      <div class="alm-hero__copy">
        <div class="alm-hero__eyebrow">PowerShell module for Microsoft Dataverse</div>
        <h1 class="alm-hero__title--long">Rnwood.Dataverse.Data.PowerShell</h1>
        <p class="alm-hero__lead">
          A PowerShell module for connecting to Microsoft Dataverse to query and update
          records, solutions, metadata, forms, apps and customizations. It supports
          Windows PowerShell 5.1 and PowerShell 7 on Windows, Linux and macOS.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="getting-started/installation/">Install the module</a>
          <a class="alm-btn alm-btn--ghost" href="getting-started/quickstart/">Quick start guide</a>
        </div>
        <div class="alm-hero__meta">
          <span>Windows PowerShell 5.1</span>
          <span>PowerShell 7</span>
          <span>Windows, Linux and macOS</span>
          <span>Records, solutions and metadata</span>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="getting-started/installation/">
              <span class="alm-glyph alm-i-download alm-start-card__icon" aria-hidden="true"></span>
              <strong>Install the module</strong>
              <span>Install and update <code>Rnwood.Dataverse.Data.PowerShell</code>.</span>
            </a>
          </li>
          <li>
            <a href="getting-started/quickstart/">
              <span class="alm-glyph alm-i-plug alm-start-card__icon" aria-hidden="true"></span>
              <strong>Connect and query records</strong>
              <span>Create a connection and run your first queries and updates.</span>
            </a>
          </li>
          <li>
            <a href="getting-started/authentication/">
              <span class="alm-glyph alm-i-key alm-start-card__icon" aria-hidden="true"></span>
              <strong>Choose an authentication method</strong>
              <span>Interactive, service principal, managed identity and more.</span>
            </a>
          </li>
          <li>
            <a href="getting-started/module-compatibility/">
              <span class="alm-glyph alm-i-terminal alm-start-card__icon" aria-hidden="true"></span>
              <strong>Check PowerShell support</strong>
              <span>Supported PowerShell versions and companion module guidance.</span>
            </a>
          </li>
          <li>
            <a href="cmdlets/">
              <span class="alm-glyph alm-i-search alm-start-card__icon" aria-hidden="true"></span>
              <strong>Find a cmdlet</strong>
              <span>Reference documentation for all module cmdlets.</span>
            </a>
          </li>
        </ul>
      </aside>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>What you can do</h2>
        <p>Common tasks covered by the module documentation.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="core-concepts/querying/">
          <span class="alm-icon-tile alm-i-search" aria-hidden="true"></span>
          <strong>Query records</strong>
          <span>Filter, page, sort, join tables and run SQL queries.</span>
        </a>
        <a class="alm-link-card" href="core-concepts/creating-updating/">
          <span class="alm-icon-tile alm-i-edit" aria-hidden="true"></span>
          <strong>Create and update records</strong>
          <span>Create, update and upsert records with file input and type conversion.</span>
        </a>
        <a class="alm-link-card" href="core-concepts/solution-management/">
          <span class="alm-icon-tile alm-i-package" aria-hidden="true"></span>
          <strong>Manage solutions</strong>
          <span>Import, export and work with solution components.</span>
        </a>
        <a class="alm-link-card" href="core-concepts/metadata/">
          <span class="alm-icon-tile alm-i-table" aria-hidden="true"></span>
          <strong>Work with metadata</strong>
          <span>Read and manage entities, attributes, relationships and option sets.</span>
        </a>
        <a class="alm-link-card" href="use-cases/data-export/">
          <span class="alm-icon-tile alm-i-transfer" aria-hidden="true"></span>
          <strong>Export and import data</strong>
          <span>Move data between Dataverse and JSON, CSV, XML or XLSX files.</span>
        </a>
        <a class="alm-link-card" href="use-cases/ci-cd-pipelines/">
          <span class="alm-icon-tile alm-i-branch" aria-hidden="true"></span>
          <strong>Use in CI/CD pipelines</strong>
          <span>Automate Dataverse operations in deployment pipelines.</span>
        </a>
        <a class="alm-link-card" href="cmdlets/">
          <span class="alm-icon-tile alm-i-terminal" aria-hidden="true"></span>
          <strong>Cmdlet reference</strong>
          <span>Browse all cmdlets, syntax, parameters and examples.</span>
        </a>
      </div>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Use cases</h2>
        <p>Practical walkthroughs for common Dataverse data tasks.</p>
      </div>
      <div class="alm-doc-links">
        <a class="alm-doc-link" href="use-cases/data-export/">
          <span class="alm-icon-tile alm-i-upload" aria-hidden="true"></span>
          <strong>Data export</strong>
          <span>Export Dataverse data to files.</span>
        </a>
        <a class="alm-doc-link" href="use-cases/data-import/">
          <span class="alm-icon-tile alm-i-download" aria-hidden="true"></span>
          <strong>Data import</strong>
          <span>Import data from JSON, CSV, XML or XLSX files.</span>
        </a>
        <a class="alm-doc-link" href="use-cases/mass-updates/">
          <span class="alm-icon-tile alm-i-layers" aria-hidden="true"></span>
          <strong>Mass updates</strong>
          <span>Update large numbers of records efficiently.</span>
        </a>
        <a class="alm-doc-link" href="use-cases/source-control/">
          <span class="alm-icon-tile alm-i-branch" aria-hidden="true"></span>
          <strong>Source control</strong>
          <span>Manage Dataverse data in source control.</span>
        </a>
      </div>
      <p class="alm-help-line">
        Use the <strong>Docs</strong> selector in the header to read the documentation for
        another release. More module documentation lives in the
        <a href="https://github.com/ALM4Dataverse/Rnwood.Dataverse.Data.PowerShell" target="_blank" rel="noopener">GitHub repository</a>.
      </p>
    </div>
  </section>
</div>

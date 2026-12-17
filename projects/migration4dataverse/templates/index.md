---
hide:
  - navigation
  - toc
  - path
title: Migration4Dataverse
description: A flexible, fast migration engine optimized for Microsoft Dataverse.
---

<div class="alm-home">
  <section class="alm-hero">
    <div class="alm-hero__inner">
      <div class="alm-hero__copy">
        <div class="alm-hero__eyebrow">Data migration engine for Microsoft Dataverse</div>
        <h1>Migration4Dataverse</h1>
        <p class="alm-hero__lead">
          A flexible, fast migration engine optimized for Microsoft Dataverse. Describe a
          migration in a readable <code>.m4d</code> file and run it with the self-contained
          <code>m4d</code> CLI. Connectors cover Dataverse, local files (CSV, JSON Lines,
          Parquet and Excel), SQL databases, cloud object storage, HTTP/OData, business
          systems and custom PowerShell callbacks.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="cli/">Standalone CLI guide</a>
          <a class="alm-btn alm-btn--ghost" href="concepts/migration-basics/">Migration basics</a>
        </div>
        <div class="alm-hero__meta">
          <span>Readable <code>.m4d</code> files</span>
          <span>Sources and targets</span>
          <span>SQL and custom transforms</span>
          <span>Batching and recovery</span>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="cli/">
              <span class="alm-glyph alm-i-terminal alm-start-card__icon" aria-hidden="true"></span>
              <strong>Run a migration with the CLI</strong>
              <span>Download the CLI, define a <code>.m4d</code> file and run it.</span>
            </a>
          </li>
          <li>
            <a href="concepts/migration-basics/">
              <span class="alm-glyph alm-i-book alm-start-card__icon" aria-hidden="true"></span>
              <strong>Understand the basics</strong>
              <span>Sources, transforms, filters, targets and connections.</span>
            </a>
          </li>
          <li>
            <a href="configuration/">
              <span class="alm-glyph alm-i-sliders alm-start-card__icon" aria-hidden="true"></span>
              <strong>Configure migration steps</strong>
              <span>Step types, storage connectors, file formats and callbacks.</span>
            </a>
          </li>
          <li>
            <a href="connectors/sources/">
              <span class="alm-glyph alm-i-plug alm-start-card__icon" aria-hidden="true"></span>
              <strong>Choose connectors</strong>
              <span>Source and target connectors and supported file formats.</span>
            </a>
          </li>
          <li>
            <a href="cmdlets/migration-dashboard/">
              <span class="alm-glyph alm-i-activity alm-start-card__icon" aria-hidden="true"></span>
              <strong>Monitor and recover a run</strong>
              <span>Follow progress in the local dashboard, inspect failed rows and queue recovery.</span>
            </a>
          </li>
        </ul>
      </aside>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-callout alm-callout--warning">
        <strong>Early preview.</strong> Migration4Dataverse is an early proof of concept, not
        a production-ready migration product. Review the examples and test them against a
        non-production environment before using them with real data.
      </div>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>See it in action</h2>
        <p>Follow a running migration in the dependency graph and inspect captured rows in the local dashboard.</p>
      </div>
      <div class="alm-shot-grid">
        <figure class="alm-shot-card">
          <img src="assets/dashboard-graph-selected.png" alt="Running migration graph with selected step and captured row details" loading="lazy">
          <figcaption>Follow a running migration in the dependency graph</figcaption>
        </figure>
        <figure class="alm-shot-card">
          <img src="assets/dashboard-table-view.png" alt="Running migration table with per-step status, row counts, batches and throughput" loading="lazy">
          <figcaption>Monitor step progress, batches and throughput</figcaption>
        </figure>
      </div>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Explore the documentation</h2>
        <p>Guides for running migrations, choosing connectors and extending the engine.</p>
      </div>
      <div class="alm-doc-links">
        <a class="alm-doc-link" href="concepts/">
          <span class="alm-icon-tile alm-i-bulb" aria-hidden="true"></span>
          <strong>Concepts</strong>
          <span>Migration basics, dependencies, batching and recovery.</span>
        </a>
        <a class="alm-doc-link" href="connectors/sources/">
          <span class="alm-icon-tile alm-i-plug" aria-hidden="true"></span>
          <strong>Connectors</strong>
          <span>Dataverse, files, SQL databases, cloud storage and more.</span>
        </a>
        <a class="alm-doc-link" href="reference/">
          <span class="alm-icon-tile alm-i-code" aria-hidden="true"></span>
          <strong>Advanced PowerShell reference</strong>
          <span>Cmdlets, functions and callback contracts for interactive and custom workflows.</span>
        </a>
      </div>
      <p class="alm-help-line">
        Read the full documentation map in the <a href="overview/">documentation overview</a>,
        or use the <strong>Docs</strong> selector in the header for another release.
      </p>
    </div>
  </section>
</div>

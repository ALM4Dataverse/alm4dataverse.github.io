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
        <div class="alm-hero__brand">
          <img src="assets/images/logo.png" alt="Migration4Dataverse">
        </div>
        <h1>Migration4Dataverse</h1>
        <p class="alm-hero__lead">
          A flexible, fast migration engine optimized for Microsoft Dataverse. Describe a
          migration in a readable <code>.m4d</code> file and run it with the self-contained
          <code>m4d</code> CLI. Connectors cover Dataverse, local files, databases, cloud
          storage, HTTP and other business systems.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="cli/">Standalone CLI guide</a>
          <a class="alm-btn alm-btn--ghost" href="concepts/migration-basics/">Migration basics</a>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="cli/">
              <strong>Run a migration with the CLI</strong>
              <span>Download the CLI, define a <code>.m4d</code> file and run it.</span>
            </a>
          </li>
          <li>
            <a href="concepts/migration-basics/">
              <strong>Understand the basics</strong>
              <span>Sources, transforms, filters, targets and connections.</span>
            </a>
          </li>
          <li>
            <a href="configuration/">
              <strong>Configure migration steps</strong>
              <span>Step types, storage connectors, file formats and callbacks.</span>
            </a>
          </li>
          <li>
            <a href="connectors/sources/">
              <strong>Choose connectors</strong>
              <span>Source and target connectors and supported file formats.</span>
            </a>
          </li>
          <li>
            <a href="reference/">
              <strong>PowerShell reference</strong>
              <span>Cmdlets, functions and advanced migration options.</span>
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
          <strong>Concepts</strong>
          <span>Migration basics, dependencies, batching and recovery.</span>
        </a>
        <a class="alm-doc-link" href="connectors/sources/">
          <strong>Connectors</strong>
          <span>Dataverse, files, SQL databases, cloud storage and more.</span>
        </a>
        <a class="alm-doc-link" href="reference/">
          <strong>PowerShell reference</strong>
          <span>Cmdlets and functions for interactive and custom workflows.</span>
        </a>
        <a class="alm-doc-link" href="dev/">
          <strong>Developer guide</strong>
          <span>Engine architecture, transformations and release process.</span>
        </a>
      </div>
      <p class="alm-help-line">
        Read the full documentation map in the <a href="overview/">documentation overview</a>,
        or use the <strong>Docs</strong> selector in the header for another release.
      </p>
    </div>
  </section>
</div>

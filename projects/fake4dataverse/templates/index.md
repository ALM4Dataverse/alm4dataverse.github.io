---
hide:
  - navigation
  - toc
  - path
title: Fake4Dataverse
description: An in-memory fake IOrganizationService for unit testing Dataverse and Dynamics 365 applications without a live connection.
---

<div class="alm-home">
  <section class="alm-hero">
    <div class="alm-hero__inner">
      <div class="alm-hero__copy">
        <div class="alm-hero__eyebrow">In-memory fake Dataverse service for .NET tests</div>
        <h1>Fake4Dataverse</h1>
        <p class="alm-hero__lead">
          Test Dataverse and Dynamics 365 applications against an in-memory fake
          <code>IOrganizationService</code> and <code>IOrganizationServiceAsync2</code>. Create, query,
          update and delete records, run plug-ins through a pipeline, and assert what your code
          did — with no live Dataverse connection.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="guides/getting-started/">Get started</a>
          <a class="alm-btn alm-btn--ghost" href="reference/api-reference/">API reference</a>
        </div>
        <div class="alm-hero__meta">
          <span>QueryExpression and FetchXML</span>
          <span>Plug-in pipeline testing</span>
          <span>Metadata and security roles</span>
          <span>.NET Framework and modern .NET</span>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="guides/getting-started/">
              <span class="alm-glyph alm-i-download alm-start-card__icon" aria-hidden="true"></span>
              <strong>Install the package</strong>
              <span>Add <code>Fake4Dataverse</code> from NuGet and create your first fake environment.</span>
            </a>
          </li>
          <li>
            <a href="guides/pipeline-plugin-testing/">
              <span class="alm-glyph alm-i-plug alm-start-card__icon" aria-hidden="true"></span>
              <strong>Test a real plug-in</strong>
              <span>Run plug-ins through pre- and post-operation pipeline steps.</span>
            </a>
          </li>
          <li>
            <a href="guides/querying/">
              <span class="alm-glyph alm-i-search alm-start-card__icon" aria-hidden="true"></span>
              <strong>Query like Dataverse</strong>
              <span>Filter, join, page and aggregate with QueryExpression and FetchXML.</span>
            </a>
          </li>
          <li>
            <a href="guides/security-access-control/">
              <span class="alm-glyph alm-i-shield-check alm-start-card__icon" aria-hidden="true"></span>
              <strong>Model security roles</strong>
              <span>Enforce privileges and record sharing in your tests.</span>
            </a>
          </li>
          <li>
            <a href="reference/api-reference/">
              <span class="alm-glyph alm-i-book alm-start-card__icon" aria-hidden="true"></span>
              <strong>Browse the API reference</strong>
              <span>Every environment, service and options type.</span>
            </a>
          </li>
        </ul>
      </aside>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>What you can test</h2>
        <p>The Dataverse behaviours most unit tests need, modelled in memory.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="guides/querying/">
          <span class="alm-icon-tile alm-i-search" aria-hidden="true"></span>
          <strong>Queries and joins</strong>
          <span>Conditions, ordering, paging, linked entities, FetchXML aggregation and QueryExpression/FetchXML conversion.</span>
        </a>
        <a class="alm-link-card" href="guides/pipeline-plugin-testing/">
          <span class="alm-icon-tile alm-i-plug" aria-hidden="true"></span>
          <strong>Plug-ins and pipeline hooks</strong>
          <span>Register pre-validation, pre-operation and post-operation steps and run real plug-in code against the fake.</span>
        </a>
        <a class="alm-link-card" href="guides/metadata-validation/">
          <span class="alm-icon-tile alm-i-table" aria-hidden="true"></span>
          <strong>Metadata validation</strong>
          <span>Register entity metadata — or export it from a real environment with the CLI tool — and validate create and update calls.</span>
        </a>
        <a class="alm-link-card" href="guides/concurrency-transactions/">
          <span class="alm-icon-tile alm-i-layers" aria-hidden="true"></span>
          <strong>Transactions and concurrency</strong>
          <span>Optimistic concurrency checks and atomic transactions with copy-on-write rollback.</span>
        </a>
      </div>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>How it works</h2>
        <p>Create one environment, hand its service to your code, and assert on the results.</p>
      </div>
      <div class="alm-steps">
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-download" aria-hidden="true"></span>INSTALL</span>
          <p>Reference the <code>Fake4Dataverse</code> NuGet package in your test project.</p>
          <a href="guides/getting-started/">Install and create an environment &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-plug" aria-hidden="true"></span>EXERCISE</span>
          <p>Seed records, register metadata or pipeline steps, and call your production code with the fake service.</p>
          <a href="guides/cookbook/">See common patterns &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-check-square" aria-hidden="true"></span>ASSERT</span>
          <p>Check retrieved records, or use the operation log and assertion adapters for your favourite test framework.</p>
          <a href="guides/assertion-adapters/">Set up assertions &rarr;</a>
        </article>
      </div>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Popular guides</h2>
        <p>Focused pages for the features test suites reach for most.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="guides/calculated-rollup-fields/">
          <span class="alm-icon-tile alm-i-list-check" aria-hidden="true"></span>
          <strong>Calculated and rollup fields</strong>
          <span>Field definitions are evaluated on retrieve, like Dataverse.</span>
        </a>
        <a class="alm-link-card" href="guides/currency-exchange-rates/">
          <span class="alm-icon-tile alm-i-transfer" aria-hidden="true"></span>
          <strong>Currency and exchange rates</strong>
          <span>Base-currency amounts are computed automatically from configured rates.</span>
        </a>
        <a class="alm-link-card" href="guides/binary-file-operations/">
          <span class="alm-icon-tile alm-i-upload" aria-hidden="true"></span>
          <strong>Files and images</strong>
          <span>Store binary attributes and use the block upload/download requests.</span>
        </a>
        <a class="alm-link-card" href="guides/migration-from-fakexrmeasy/">
          <span class="alm-icon-tile alm-i-branch" aria-hidden="true"></span>
          <strong>Coming from FakeXrmEasy</strong>
          <span>Map your existing tests onto the Fake4Dataverse API.</span>
        </a>
      </div>
      <p class="alm-help-line">
        Use the <strong>Docs</strong> selector in the header to read another release. More
        documentation lives in the
        <a href="https://github.com/ALM4Dataverse/Fake4Dataverse" target="_blank" rel="noopener">GitHub repository</a>.
      </p>
    </div>
  </section>
</div>

---
hide:
  - navigation
  - toc
  - path
title: ALM4Dataverse.DataverseAnalyzers
description: Roslyn analyzers and an ESLint preset for Microsoft Dataverse plug-ins, workflows, JavaScript, TypeScript, React and .NET client applications.
---

<div class="alm-home">
  <section class="alm-hero">
    <div class="alm-hero__inner">
      <div class="alm-hero__copy">
        <div class="alm-hero__eyebrow">Roslyn and ESLint analyzers for Microsoft Dataverse</div>
        <h1>ALM4Dataverse.DataverseAnalyzers</h1>
        <p class="alm-hero__lead">
          Catch performance, reliability, security and maintainability problems in Dataverse
          code while you type or build. Roslyn analyzers cover plug-in, workflow and .NET client
          code, and the matching ESLint preset covers JavaScript, TypeScript and React projects.
          Neither package injects configuration into your repository.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="getting-started/">Get started</a>
          <a class="alm-btn alm-btn--ghost" href="rules/">Rule reference</a>
        </div>
        <div class="alm-hero__meta">
          <span>Plug-ins and workflows</span>
          <span>.NET clients</span>
          <span>JavaScript and TypeScript</span>
          <span>SDK-style and legacy projects</span>
          <span>No injected configuration</span>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="getting-started/">
              <span class="alm-glyph alm-i-download alm-start-card__icon" aria-hidden="true"></span>
              <strong>Install the .NET analyzer</strong>
              <span>Add the NuGet package to SDK-style or legacy .NET Framework projects.</span>
            </a>
          </li>
          <li>
            <a href="javascript/">
              <span class="alm-glyph alm-i-terminal alm-start-card__icon" aria-hidden="true"></span>
              <strong>Lint JavaScript and TypeScript</strong>
              <span>Add the ESLint preset for Dataverse web resources and Power Apps code.</span>
            </a>
          </li>
          <li>
            <a href="rules/">
              <span class="alm-glyph alm-i-book alm-start-card__icon" aria-hidden="true"></span>
              <strong>Browse every rule</strong>
              <span>See what each rule detects, why it matters and how to fix it.</span>
            </a>
          </li>
          <li>
            <a href="rules/#plug-in-and-workflow-rules">
              <span class="alm-glyph alm-i-plug alm-start-card__icon" aria-hidden="true"></span>
              <strong>Review plug-in rules</strong>
              <span>Find unsafe design, sandbox violations and registration problems.</span>
            </a>
          </li>
          <li>
            <a href="configuration/">
              <span class="alm-glyph alm-i-shield-check alm-start-card__icon" aria-hidden="true"></span>
              <strong>Configure severities</strong>
              <span>Use <code>.editorconfig</code>, categories and justified suppressions.</span>
            </a>
          </li>
        </ul>
      </aside>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>What the analyzers check</h2>
        <p>Roslyn rules for Dataverse server-side extensions and .NET clients, plus an ESLint preset for JavaScript and TypeScript.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="rules/#client-and-query-rules">
          <span class="alm-icon-tile alm-i-search" aria-hidden="true"></span>
          <strong>Queries and .NET clients</strong>
          <span>Spot all-column queries, legacy <code>CrmServiceClient</code>, hard-coded secrets and URLs, undisposed <code>ServiceClient</code> instances, unpublished metadata requests and hard-coded column names.</span>
        </a>
        <a class="alm-link-card" href="rules/#plug-in-and-workflow-rules">
          <span class="alm-icon-tile alm-i-plug" aria-hidden="true"></span>
          <strong>Plug-ins and workflows</strong>
          <span>Catch stateful plug-in classes, unsupported parallel or batch work, file I/O, console output, unsafe exceptions, recursive execution, external HTTP settings and registration problems.</span>
        </a>
        <a class="alm-link-card" href="rules/">
          <span class="alm-icon-tile alm-i-book" aria-hidden="true"></span>
          <strong>Sources for every rule</strong>
          <span>Each rule page explains the problem, shows examples, describes fixes and links to Microsoft documentation and community blogs and videos.</span>
        </a>
        <a class="alm-link-card" href="javascript/">
          <span class="alm-icon-tile alm-i-terminal" aria-hidden="true"></span>
          <strong>JavaScript and TypeScript</strong>
          <span>Compose ESLint, typescript-eslint, React Hooks, Power Apps checker rules and FetchXML/OData query construction rules in one preset.</span>
        </a>
        <a class="alm-link-card" href="configuration/">
          <span class="alm-icon-tile alm-i-shield-check" aria-hidden="true"></span>
          <strong>Configurable per project</strong>
          <span>Set Roslyn severities in <code>.editorconfig</code>, configure ESLint overrides and justify reviewed exceptions.</span>
        </a>
      </div>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>How it fits your build</h2>
        <p>Install once, keep the diagnostics visible in your IDE and CI, and configure only the rules your project needs.</p>
      </div>
      <div class="alm-steps">
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-download" aria-hidden="true"></span>INSTALL</span>
          <p>Reference the <code>ALM4Dataverse.DataverseAnalyzers</code> NuGet package or the <code>@alm4dataverse/dataverse-analyzers</code> ESLint preset.</p>
          <a href="getting-started/">Install and verify &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-eye" aria-hidden="true"></span>REVIEW</span>
          <p>See diagnostics in the editor and build output, with help links that open the explanation for each rule.</p>
          <a href="rules/">Open the rule reference &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-check-square" aria-hidden="true"></span>CONFIGURE</span>
          <p>Choose severities per rule or category and document any justified suppressions in source.</p>
          <a href="configuration/">Configure rules &rarr;</a>
        </article>
      </div>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Start with these rules</h2>
        <p>High-impact rules that commonly catch defects in Dataverse code.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="rules/dv0001/">
          <span class="alm-icon-tile alm-i-search" aria-hidden="true"></span>
          <strong>DV0001: Avoid retrieving all columns</strong>
          <span>Request only the columns your plug-in or client needs.</span>
        </a>
        <a class="alm-link-card" href="rules/dv0003/">
          <span class="alm-icon-tile alm-i-lock" aria-hidden="true"></span>
          <strong>DV0003: Avoid secrets in connection strings</strong>
          <span>Keep client secrets, passwords and tokens out of source.</span>
        </a>
        <a class="alm-link-card" href="rules/dv0005/">
          <span class="alm-icon-tile alm-i-check-square" aria-hidden="true"></span>
          <strong>DV0005: Dispose ServiceClient instances</strong>
          <span>Manage <code>ServiceClient</code> lifetime with <code>using</code> or a factory.</span>
        </a>
        <a class="alm-link-card" href="rules/dv0101/">
          <span class="alm-icon-tile alm-i-plug" aria-hidden="true"></span>
          <strong>DV0101: IPlugin implementations must be stateless</strong>
          <span>Keep request state local to each plugin execution.</span>
        </a>
        <a class="alm-link-card" href="rules/dv0110/">
          <span class="alm-icon-tile alm-i-list-check" aria-hidden="true"></span>
          <strong>DV0110: Update plugin registrations need filtering attributes</strong>
          <span>Stop update steps from running on every column change.</span>
        </a>
        <a class="alm-link-card" href="rules/dv0112/">
          <span class="alm-icon-tile alm-i-alert" aria-hidden="true"></span>
          <strong>DV0112: Avoid blocking async calls in plugins and workflows</strong>
          <span>Understand the synchronous pipeline and safe external-call pattern.</span>
        </a>
      </div>
      <p class="alm-help-line">
        Read the <a href="rules/">full rule reference</a> for every diagnostic and its sources.
      </p>
    </div>
  </section>
</div>

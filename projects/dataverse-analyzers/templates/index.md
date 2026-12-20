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
          Two focused packages, one Dataverse quality baseline. Use the Roslyn analyzers during
          C# compilation for plug-ins, workflow activities and .NET integrations, or apply the
          ESLint flat config to JavaScript, TypeScript, React and Power Apps code for client-side
          checks and safe FetchXML or OData query construction. Both packages are opt-in and
          leave repository files untouched.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="getting-started/">C# and .NET analyzers</a>
          <a class="alm-btn alm-btn--ghost" href="javascript/">JavaScript and TypeScript</a>
        </div>
        <div class="alm-hero__meta">
          <span>Roslyn rules</span>
          <span>ESLint preset</span>
          <span>Plug-ins and workflows</span>
          <span>Web resources and Power Apps</span>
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
              <strong>Install the ESLint preset</strong>
              <span>Add the npm package to Dataverse JavaScript, TypeScript or React projects.</span>
            </a>
          </li>
          <li>
            <a href="rules/">
              <span class="alm-glyph alm-i-book alm-start-card__icon" aria-hidden="true"></span>
              <strong>Browse Roslyn rules</strong>
              <span>See what each C# diagnostic detects, why it matters and how to fix it.</span>
            </a>
          </li>
          <li>
            <a href="javascript-rules/">
              <span class="alm-glyph alm-i-list-check alm-start-card__icon" aria-hidden="true"></span>
              <strong>Review JavaScript rules</strong>
              <span>Check query safety, N+1 loops, column selection, form null guards and hard-coded GUIDs.</span>
            </a>
          </li>
          <li>
            <a href="configuration/">
              <span class="alm-glyph alm-i-shield-check alm-start-card__icon" aria-hidden="true"></span>
              <strong>Configure Roslyn rules</strong>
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
        <h2>A package for each Dataverse codebase</h2>
        <p>Roslyn analyzers for C# and .NET, plus an ESLint preset for JavaScript, TypeScript and React.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="getting-started/">
          <span class="alm-icon-tile alm-i-download" aria-hidden="true"></span>
          <strong>.NET analyzers</strong>
          <span>Install <code>ALM4Dataverse.DataverseAnalyzers</code> for plug-ins, workflows and .NET client applications.</span>
        </a>
        <a class="alm-link-card" href="javascript/">
          <span class="alm-icon-tile alm-i-terminal" aria-hidden="true"></span>
          <strong>ESLint preset</strong>
          <span>Install <code>@alm4dataverse/dataverse-analyzers</code> to compose ESLint, TypeScript, React Hooks and Power Apps checker rules.</span>
        </a>
        <a class="alm-link-card" href="rules/#client-and-query-rules">
          <span class="alm-icon-tile alm-i-search" aria-hidden="true"></span>
          <strong>Queries and .NET clients</strong>
          <span>Spot all-column queries, loop N+1 calls, leading wildcards, dynamic query strings, hard-coded GUIDs, legacy clients and paging mistakes.</span>
        </a>
        <a class="alm-link-card" href="rules/#plug-in-and-workflow-rules">
          <span class="alm-icon-tile alm-i-plug" aria-hidden="true"></span>
          <strong>Plug-ins and workflows</strong>
          <span>Catch stateful classes, unsupported parallel or batch work, registration and image problems, swallowed exceptions, missing tracing, self-updates and SYSTEM context.</span>
        </a>
        <a class="alm-link-card" href="javascript-rules/">
          <span class="alm-icon-tile alm-i-list-check" aria-hidden="true"></span>
          <strong>Dataverse client rules</strong>
          <span>Flag FetchXML/OData injection, query loops, missing <code>$select</code>, leading wildcards, unguarded form context access and hard-coded GUIDs.</span>
        </a>
        <a class="alm-link-card" href="configuration/">
          <span class="alm-icon-tile alm-i-shield-check" aria-hidden="true"></span>
          <strong>Configuration</strong>
          <span>Set Roslyn severities in <code>.editorconfig</code>, configure ESLint overrides and justify reviewed exceptions.</span>
        </a>
      </div>
      <p class="alm-help-line">
        <strong>Side note:</strong> Both packages are standalone and work without ALM4Dataverse.
        When <code>staticAnalysis.enforce = $true</code> is enabled, ALM4Dataverse automatically
        enforces that these analyzers are used by detected projects in an ALM4Dataverse-managed
        repository. <a href="https://alm4dataverse.github.io/stable/setup/static-analysis/">Read about static analysis in ALM4Dataverse</a>.
      </p>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>How it fits your build</h2>
        <p>Install the package for your codebase, review findings in the editor and CI, and configure only the rules your project needs.</p>
      </div>
      <div class="alm-steps">
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-download" aria-hidden="true"></span>INSTALL</span>
          <p>Reference the <code>ALM4Dataverse.DataverseAnalyzers</code> NuGet package or the <code>@alm4dataverse/dataverse-analyzers</code> npm preset.</p>
          <a href="getting-started/">Install .NET analyzers &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-eye" aria-hidden="true"></span>REVIEW</span>
          <p>See Roslyn diagnostics in the build and IDE, and ESLint findings from <code>npm run lint</code> or your editor.</p>
          <a href="rules/">Open the Roslyn rules &rarr;</a>
        </article>
        <article class="alm-step">
          <span class="alm-step__name"><span class="alm-glyph alm-i-check-square" aria-hidden="true"></span>CONFIGURE</span>
          <p>Choose rule severities, set ESLint overrides and document any justified suppressions in source.</p>
          <a href="configuration/">Configure Roslyn rules &rarr;</a>
        </article>
      </div>
    </div>
  </section>

  <section class="alm-section alm-section--tinted">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>Start with these checks</h2>
        <p>High-impact rules that commonly catch defects in Dataverse code.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="rules/dv0008/">
          <span class="alm-icon-tile alm-i-search" aria-hidden="true"></span>
          <strong>DV0008: Avoid Dataverse queries inside loops</strong>
          <span>Replace N+1 round trips with one query and in-memory lookups.</span>
        </a>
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
        <a class="alm-link-card" href="rules/dv0101/">
          <span class="alm-icon-tile alm-i-plug" aria-hidden="true"></span>
          <strong>DV0101: IPlugin implementations must be stateless</strong>
          <span>Keep request state local to each plugin execution.</span>
        </a>
        <a class="alm-link-card" href="rules/dv0112/">
          <span class="alm-icon-tile alm-i-alert" aria-hidden="true"></span>
          <strong>DV0112: Avoid blocking async calls in plugins and workflows</strong>
          <span>Understand the synchronous pipeline and safe external-call pattern.</span>
        </a>
        <a class="alm-link-card" href="javascript-rules/#no-unsafe-fetchxml">
          <span class="alm-icon-tile alm-i-terminal" aria-hidden="true"></span>
          <strong>no-unsafe-fetchxml</strong>
          <span>Escape dynamic values interpolated into FetchXML strings.</span>
        </a>
        <a class="alm-link-card" href="javascript-rules/#require-query-select">
          <span class="alm-icon-tile alm-i-terminal" aria-hidden="true"></span>
          <strong>require-query-select</strong>
          <span>Require <code>$select</code> or explicit FetchXML attributes in retrieve calls.</span>
        </a>
        <a class="alm-link-card" href="javascript-rules/#require-form-context-guard">
          <span class="alm-icon-tile alm-i-terminal" aria-hidden="true"></span>
          <strong>require-form-context-guard</strong>
          <span>Guard nullable <code>getAttribute</code> and <code>getControl</code> results.</span>
        </a>
      </div>
      <p class="alm-help-line">
        Read the <a href="rules/">full Roslyn rule reference</a> or the <a href="javascript-rules/">JavaScript rule reference</a>.
      </p>
    </div>
  </section>
</div>

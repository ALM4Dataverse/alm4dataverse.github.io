---
hide:
  - navigation
  - toc
  - path
title: Enterprise ALM for Power Platform Guide
description: "Enterprise ALM for Power Platform: Using ALM4Dataverse. A practical enterprise application lifecycle management reference for Power Platform, Dynamics 365 and Copilot apps on Dataverse."
---

<div class="book-home">
  <section class="book-hero">
    <div class="book-hero__inner">
      <div class="book-hero__copy">
        <div class="book-kicker">
          <span>Enterprise ALM for Power Platform</span>
          <span>Version {{GUIDE_VERSION}} · 2026</span>
        </div>
        <h1><span>Enterprise ALM</span><span>for Power Platform</span></h1>
        <p class="book-subtitle">Using ALM4Dataverse</p>
        <p class="book-lead">
          This guide is about getting Power Platform applications into production safely
          and keeping them there. It covers the choices and controls that matter for
          Power Apps, Dynamics 365 and Copilot apps on Dataverse: where code lives, how
          releases are built and tested, how environments and data are handled, and how
          changes reach production with clear approvals and evidence. It recommends
          ALM4Dataverse and says why, then sets out where a custom GitHub Actions workflow
          or Azure DevOps pipeline fits and what it costs to own.
        </p>
        <div class="book-actions">
          <a class="book-btn book-btn--primary" href="overview/">Read the guide <span aria-hidden="true">→</span></a>
          <a class="book-btn book-btn--quiet" href="approach-comparison/">Why ALM4Dataverse</a>
        </div>
      </div>
      <div class="book-hero__flow" aria-hidden="true">
        <div class="book-flow__label">Systems blueprint / release flow</div>
        <svg viewBox="0 0 460 220" role="presentation" focusable="false">
          <defs>
            <marker id="hero-arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
              <path d="M0 0 L8 4 L0 8 z" fill="#6f93a8"/>
            </marker>
          </defs>
          <line x1="46" y1="96" x2="148" y2="96" stroke="#6f93a8" stroke-width="2" marker-end="url(#hero-arrow)"/>
          <line x1="210" y1="96" x2="276" y2="96" stroke="#6f93a8" stroke-width="2" marker-end="url(#hero-arrow)"/>
          <line x1="336" y1="96" x2="394" y2="96" stroke="#6f93a8" stroke-width="2" marker-end="url(#hero-arrow)"/>
          <circle cx="30" cy="96" r="15" fill="#0d7668" stroke="#a7d9d0" stroke-width="2"/>
          <rect x="166" y="74" width="44" height="44" rx="6" fill="#18314f" stroke="#6f93a8" stroke-width="2"/>
          <polygon points="306,66 336,96 306,126 276,96" fill="#22374d" stroke="#e3c18a" stroke-width="2"/>
          <rect x="398" y="74" width="44" height="44" rx="6" fill="#0d7668" stroke="#a7d9d0" stroke-width="2"/>
          <g font-family="Consolas, 'Courier New', monospace" font-size="9.5" font-weight="700" fill="#a8b8c8" text-anchor="middle" letter-spacing="0.8">
            <text x="30" y="136">PLAN</text>
            <text x="188" y="136">BUILD</text>
            <text x="306" y="136">PROMOTE</text>
            <text x="420" y="136">OPERATE</text>
          </g>
          <line x1="16" y1="168" x2="444" y2="168" stroke="#3a526c" stroke-width="1"/>
          <text x="16" y="190" font-family="Consolas, 'Courier New', monospace" font-size="9" fill="#8fa3b5" letter-spacing="0.6">REVIEWED SOURCE · IMMUTABLE BUILD · APPROVAL EVIDENCE</text>
        </svg>
      </div>
    </div>
  </section>

  <div class="book-body">
    <section class="book-section">
      <div class="book-section__head">
        <span class="book-eyebrow">Start here</span>
        <h2>One route, implemented end to end</h2>
      </div>
      <div class="book-start">
        <a class="book-start__item" href="overview/">
          <span class="book-num">01</span>
          <strong>Guide overview</strong>
          <span>Where to start for the problem you have, and a list of every page.</span>
        </a>
        <a class="book-start__item" href="release-story/">
          <span class="book-num">02</span>
          <strong>The release that went wrong</strong>
          <span>A five-minute story about a flow that ran twice. The rest of the guide keeps coming back to it.</span>
        </a>
        <a class="book-start__item" href="approach-comparison/">
          <span class="book-num">03</span>
          <strong>Why ALM4Dataverse</strong>
          <span>Where ALM4Dataverse fits and what a custom Azure DevOps or GitHub Actions route costs to own.</span>
        </a>
      </div>
    </section>

    <section class="book-section">
      <div class="book-section__head">
        <span class="book-eyebrow">The guide</span>
        <h2>One release, from decision to recovery</h2>
      </div>
      <div class="book-parts">
        <article class="book-part">
          <div class="book-part__num">01</div>
          <div>
            <h3><a href="principles/">Decide</a></h3>
            <p>Settle these before you touch any tooling: who owns what, how many environments you need, where solution boundaries go, how changes branch, and whether you should build the pipelines yourself.</p>
            <p class="book-part__links"><a href="environment-topology/">Environments</a><a href="solutions/">Solutions</a><a href="source-control/">Source control</a><a href="choosing-azure-devops-or-github/">Azure DevOps or GitHub</a><a href="approach-comparison/">Approaches compared</a><a href="your-own-pipelines/">Building your own</a></p>
          </div>
        </article>
        <article class="book-part">
          <div class="book-part__num">02</div>
          <div>
            <h3><a href="build-process/">Build and prove</a></h3>
            <p>Make one numbered package, know exactly what went into it, and find out whether it works before users do.</p>
            <p class="book-part__links"><a href="release-supply-chain/">Supply chain</a><a href="testing-validation/">Testing</a><a href="unit-testing-and-static-analysis/">Tests for code</a><a href="data-assets-hooks/">Configuration data</a><a href="data-migration-and-reconciliation/">Data migration</a></p>
          </div>
        </article>
        <article class="book-part">
          <div class="book-part__num">03</div>
          <div>
            <h3><a href="settings-and-secrets/">Release and recover</a></h3>
            <p>Give each target its own settings, get a meaningful approval, and know what you can and can't undo when a deployment fails.</p>
            <p class="book-part__links"><a href="deployment-identities/">Identities</a><a href="approvals-and-promotion/">Approvals</a><a href="feature-flags/">Feature flags</a><a href="recovery/">Recovery</a><a href="governance-and-operations/">Operations</a></p>
          </div>
        </article>
        <article class="book-part">
          <div class="book-part__num">04</div>
          <div>
            <h3><a href="components/cloud-flows/">Component notes</a></h3>
            <p>Short pages that cover only what each component changes about a release.</p>
            <p class="book-part__links"><a href="components/canvas-apps/">Canvas apps</a><a href="components/code-components/">Code components</a><a href="components/copilot-studio/">Copilot Studio</a><a href="components/power-pages/">Power Pages</a><a href="components/dataflows/">Dataflows</a><a href="components/outside-dataverse/">Fabric, Azure and SharePoint</a></p>
          </div>
        </article>
        <article class="book-part">
          <div class="book-part__num">05</div>
          <div>
            <h3><a href="ai-agents-in-delivery/">Working with AI agents</a></h3>
            <p>What an agent should be allowed to touch, how to review what it generates, and how a low-code team takes on code it has to support.</p>
            <p class="book-part__links"><a href="moving-to-pro-code/">Moving a team to pro-code</a></p>
          </div>
        </article>
        <article class="book-part">
          <div class="book-part__num">06</div>
          <div>
            <h3><a href="anti-patterns/">Look something up</a></h3>
            <p>Ten habits that cause trouble, how to spot them, and the terms that mean different things in Dataverse, Azure DevOps and GitHub.</p>
            <p class="book-part__links"><a href="glossary/">Glossary</a></p>
          </div>
        </article>
      </div>
    </section>

    <section class="book-download">
      <div>
        <span class="book-eyebrow">Download</span>
        <h2>Read offline</h2>
        <p>The PDF keeps the typeset guide layout for desktop reading or printing; the EPUB reflows for e-readers, phones and tablets. Both contain every page and diagram.</p>
      </div>
      <div class="book-actions">
        <a class="book-btn book-btn--primary" href="ebook/enterprise-alm-for-power-platform.pdf">Download PDF</a>
        <a class="book-btn book-btn--outline" href="ebook/enterprise-alm-for-power-platform.epub">Download EPUB</a>
      </div>
    </section>

    <section class="book-notes">
      <div>
        <span class="book-eyebrow">Perspective</span>
        <p>This guide is written by the <a href="https://alm4dataverse.github.io/">author of ALM4Dataverse</a> and uses ALM4Dataverse as the primary enterprise implementation route. It says so plainly. Custom Azure DevOps pipelines and custom GitHub Actions workflows are covered as an alternative, with the work needed to own that route, and ALM4Dataverse's own responsibilities and limits are called out where they matter.</p>
      </div>
      <div>
        <span class="book-eyebrow">How to read it</span>
        <p>Read the release story first, then the chapters that match your problem. Each chapter gives the general techniques and trade-offs, then links to the matching task in the ALM4Dataverse documentation under <strong>Configuring in ALM4Dataverse</strong>, with any limit that could change your decision. If you'd rather build it yourself, <a href="your-own-pipelines/">one chapter</a> covers what that takes.</p>
      </div>
      <div>
        <span class="book-eyebrow">Scope boundary</span>
        <p>Power Platform Pipelines is enough for one solution in one tenant with managed targets and no data or code to coordinate. This guide is for releases that have outgrown it: several solutions, configuration data, compiled code, or evidence that one reviewed build reached production. Manual export and import leaves the choice of source, file and settings to whoever runs it. Read the <a href="approach-comparison/">comparison of approaches</a> for the detail.</p>
      </div>
    </section>

    <div class="book-foot">
      <span>Enterprise ALM for Power Platform</span>
      <span>Using ALM4Dataverse · Version {{GUIDE_VERSION}}</span>
    </div>
  </div>
</div>

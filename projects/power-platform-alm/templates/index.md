---
hide:
  - navigation
  - toc
  - path
title: Power Platform ALM Guide
description: "A neutral field guide to Power Platform ALM for Power Apps and Dynamics 365: principles, environments, source control, delivery, testing, approvals and recovery."
---

<div class="ppalm-home">
  <section class="ppalm-hero">
    <div class="ppalm-hero__inner">
      <div class="ppalm-hero__copy">
        <p class="ppalm-eyebrow">Field guide · Edition 1.0</p>
        <h1><span class="ppalm-hero__line">Power Platform</span> <span class="ppalm-hero__line"><em>ALM</em> Guide</span></h1>
        <p class="ppalm-lead">
          A working manual for application lifecycle management on Power Apps and
          Dynamics 365. Start with principles, compare the real delivery models, then
          build, test, release and recover with evidence.
        </p>
        <div class="ppalm-actions">
          <a class="ppalm-btn ppalm-btn--primary" href="overview/">Read the guide map</a>
          <a class="ppalm-btn ppalm-btn--ghost" href="approaches/">Compare approaches</a>
        </div>
      </div>
      <aside class="ppalm-cover" aria-label="Guide contents">
        <div class="ppalm-cover__head">
          <span>Contents</span>
          <span>Vol. 01</span>
        </div>
        <p class="ppalm-cover__title">The whole delivery lifecycle</p>
        <ol class="ppalm-cover__list">
          <li><span class="ppalm-cover__num">01</span> Foundations, principles and decisions</li>
          <li><span class="ppalm-cover__num">02</span> Environments, solutions and branching</li>
          <li><span class="ppalm-cover__num">03</span> Source control and repository shape</li>
          <li><span class="ppalm-cover__num">04</span> Delivery approaches compared</li>
          <li><span class="ppalm-cover__num">05</span> Build, configure, validate, release</li>
          <li><span class="ppalm-cover__num">06</span> Security, governance and operations</li>
        </ol>
        <div class="ppalm-cover__meta">
          <span>12 guides</span>
          <span>25+ diagrams</span>
          <span>Official references</span>
        </div>
      </aside>
    </div>
  </section>

  <div class="ppalm-ticker" aria-label="Guide scope">
    <span>Principles first</span>
    <span>Approaches compared</span>
    <span>Build · Configure · Validate · Release</span>
    <span>Recovery by design</span>
    <span>References for custom pipelines</span>
  </div>

  <section class="ppalm-section">
    <div class="ppalm-section__inner">
      <div class="ppalm-section__header">
        <p class="ppalm-kicker">§01 / The guide</p>
        <h2>Three parts, one delivery system</h2>
        <p class="ppalm-section__lead">
          Read it end to end or pull out the chapter you need. Each part explains the
          decision, shows how the common approaches handle it, names the trade-offs and
          leaves advanced teams with the official references to build their own pipeline.
        </p>
      </div>
      <div class="ppalm-toc">
        <article class="ppalm-part">
          <div class="ppalm-part__num">01</div>
          <div class="ppalm-part__body">
            <span class="ppalm-part__label">Foundations · 5 chapters</span>
            <h3>Understand the system</h3>
            <p>Why ALM matters, how environments and solutions fit together, what belongs in source control and when each delivery model fits.</p>
            <div class="ppalm-part__links">
              <a href="overview/">Guide overview</a>
              <a href="principles/">Principles and best practices</a>
              <a href="environments-and-solutions/">Environments and solutions</a>
              <a href="source-control/">Source control</a>
              <a href="approaches/">Approaches compared</a>
            </div>
          </div>
        </article>
        <article class="ppalm-part">
          <div class="ppalm-part__num">02</div>
          <div class="ppalm-part__body">
            <span class="ppalm-part__label">Delivery pipeline · 5 chapters</span>
            <h3>Prove and promote a release</h3>
            <p>Turn reviewed source into one immutable build, resolve environment settings, carry data and assets, validate before impact and recover deliberately.</p>
            <div class="ppalm-part__links">
              <a href="build-and-artifacts/">Builds and artifacts</a>
              <a href="deployment-settings/">Deployment settings</a>
              <a href="data-assets-hooks/">Data, assets and hooks</a>
              <a href="testing-validation/">Testing and validation</a>
              <a href="approvals-recovery/">Approvals and recovery</a>
            </div>
          </div>
        </article>
        <article class="ppalm-part">
          <div class="ppalm-part__num">03</div>
          <div class="ppalm-part__body">
            <span class="ppalm-part__label">Operations · 2 chapters</span>
            <h3>Run the delivery system safely</h3>
            <p>Protect identities, secrets, runners and environments across teams, then map every lifecycle stage to official CLI, API, task and action references.</p>
            <div class="ppalm-part__links">
              <a href="security-governance/">Security, governance and operations</a>
              <a href="custom-pipeline-reference/">Custom pipeline reference map</a>
            </div>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="ppalm-manifesto">
    <div class="ppalm-manifesto__inner">
      <p class="ppalm-manifesto__quote">Reliable delivery is a chain of evidence, not a product choice.</p>
      <p class="ppalm-manifesto__note">
        The guide explains the mechanics behind a trustworthy release, then compares the
        tools that can supply them. No single approach wins every row of the comparison.
      </p>
    </div>
  </section>

  <section class="ppalm-section ppalm-section--tint">
    <div class="ppalm-section__inner">
      <div class="ppalm-section__header">
        <p class="ppalm-kicker">§02 / Choose a route</p>
        <h2>Start from where you are</h2>
      </div>
      <div class="ppalm-routes">
        <a class="ppalm-route" href="overview/">
          <span class="ppalm-route__tag">Route A</span>
          <strong>New to Power Platform ALM</strong>
          <span class="ppalm-route__desc">Learn the lifecycle, vocabulary and how the chapters fit together.</span>
        </a>
        <a class="ppalm-route" href="approaches/">
          <span class="ppalm-route__tag">Route B</span>
          <strong>Choosing an approach</strong>
          <span class="ppalm-route__desc">Compare manual import, Power Platform Pipelines, custom pipelines and ALM4Dataverse.</span>
        </a>
        <a class="ppalm-route" href="custom-pipeline-reference/">
          <span class="ppalm-route__tag">Route C</span>
          <strong>Building your own pipeline</strong>
          <span class="ppalm-route__desc">Go straight to official CLI, REST API, action and task references for every stage.</span>
        </a>
        <a class="ppalm-route" href="approvals-recovery/">
          <span class="ppalm-route__tag">Route D</span>
          <strong>Preparing for production</strong>
          <span class="ppalm-route__desc">Design approvals, promotion, recovery, security and ownership before the first incident.</span>
        </a>
      </div>
    </div>
  </section>

  <section class="ppalm-section">
    <div class="ppalm-section__inner">
      <div class="ppalm-neutral">
        <div class="ppalm-neutral__label">
          Neutral by design
          <span>Editorial rule 01</span>
        </div>
        <div>
          <p>
            Microsoft platform documentation is treated as a primary source. Every approach
            is described with its fit and limitations, and ALM4Dataverse appears as one
            option among several rather than the assumed answer.
          </p>
          <p>
            Licensing, previews and provider capabilities change. Follow the linked official
            references before committing. Read the
            <a href="overview/#a-neutral-guide-to-a-crowded-landscape">guide overview</a>
            or start with <a href="principles/">principles and best practices</a>.
          </p>
        </div>
      </div>
      <div class="ppalm-cta">
        <div>
          <p class="ppalm-kicker">§03 / Begin</p>
          <h2>Begin with the lifecycle</h2>
          <p>See how intent, source control, builds, validation, approvals, deployment and learning connect into one repeatable path.</p>
        </div>
        <div class="ppalm-cta__actions">
          <a class="ppalm-btn ppalm-btn--primary" href="overview/">Read the guide map</a>
          <a class="ppalm-btn ppalm-btn--ghost" href="principles/">Read the principles</a>
        </div>
      </div>
    </div>
  </section>
</div>

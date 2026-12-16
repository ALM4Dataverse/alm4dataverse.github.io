---
hide:
  - navigation
  - toc
  - path
title: Azure DevOps Extensions
description: Azure DevOps tasks for ALM4Dataverse with modern authentication support and Azure SDK integration.
---

<div class="alm-home">
  <section class="alm-hero">
    <div class="alm-hero__inner">
      <div class="alm-hero__copy">
        <div class="alm-hero__brand">
          <img src="assets/images/logo.png" alt="ALM4Dataverse Azure DevOps Extensions">
        </div>
        <h1>ALM4Dataverse Azure DevOps Extensions</h1>
        <p class="alm-hero__lead">
          Azure DevOps tasks for ALM4Dataverse with enhanced support for workload identity
          federation, managed service identity and client secret authentication. Set
          connection variables from a Power Platform service connection and pass them to
          your pipeline tasks.
        </p>
        <div class="alm-hero__actions">
          <a class="alm-btn alm-btn--primary" href="guide/">Extension guide</a>
          <a class="alm-btn alm-btn--ghost" href="marketplace-overview/">Marketplace overview</a>
        </div>
      </div>
      <aside class="alm-start-card" aria-label="Suggested starting points">
        <h2>Start here</h2>
        <ul>
          <li>
            <a href="guide/#service-connection-setup">
              <strong>Set up a service connection</strong>
              <span>Configure workload identity, managed identity or client secret.</span>
            </a>
          </li>
          <li>
            <a href="guide/#task-configuration">
              <strong>Configure the task</strong>
              <span>Add <code>ALM4DataverseSetConnectionVariables@1</code> to your pipeline.</span>
            </a>
          </li>
          <li>
            <a href="guide/#using-output-variables">
              <strong>Use output variables</strong>
              <span>Pass the environment URL, application ID and tenant ID to later steps.</span>
            </a>
          </li>
          <li>
            <a href="guide/#using-with-defaultazurecredential">
              <strong>Authenticate Azure tools</strong>
              <span>Set the Azure environment variables used by Azure CLI, Az and .NET.</span>
            </a>
          </li>
        </ul>
      </aside>
    </div>
  </section>

  <section class="alm-section">
    <div class="alm-section__inner">
      <div class="alm-section__header">
        <h2>What the extension provides</h2>
        <p>Authentication and connection variables for Azure Pipelines that use ALM4Dataverse.</p>
      </div>
      <div class="alm-link-grid">
        <a class="alm-link-card" href="guide/#service-connection-setup">
          <strong>Workload identity federation</strong>
          <span>Passwordless authentication using Microsoft Entra workload identity federation.</span>
        </a>
        <a class="alm-link-card" href="guide/#managedserviceidentity">
          <strong>Managed service identity</strong>
          <span>Passwordless authentication using an Azure-hosted managed identity.</span>
        </a>
        <a class="alm-link-card" href="guide/#output-variables">
          <strong>Output variables</strong>
          <span>Standard connection variables for environment URL, application and tenant.</span>
        </a>
        <a class="alm-link-card" href="guide/#using-output-variables">
          <strong>Azure SDK integration</strong>
          <span>Set <code>AZURE_</code> environment variables for Azure CLI, Az and .NET.</span>
        </a>
        <a class="alm-link-card" href="guide/#building-the-extension">
          <strong>Build the extension</strong>
          <span>Install dependencies, compile TypeScript and package the extension.</span>
        </a>
        <a class="alm-link-card" href="marketplace-overview/">
          <strong>Marketplace overview</strong>
          <span>Summary of features and usage for the extension listing.</span>
        </a>
      </div>
      <p class="alm-help-line">
        More details are in the <a href="guide/">extension guide</a> and the
        <a href="https://github.com/alm4dataverse/ALM4Dataverse-AzDOExtensions" target="_blank" rel="noopener">GitHub repository</a>.
      </p>
    </div>
  </section>
</div>

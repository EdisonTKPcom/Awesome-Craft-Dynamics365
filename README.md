<div align="center">

# Awesome Craft Dynamics365 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.

<img src="assets/craft-dynamics365.svg" alt="Pixel-art workshop with a tools chest, a data grid on a screen and a network of linked records, labelled CRAFT DYNAMICS365" width="100%">

![Tools](https://img.shields.io/badge/tools-48-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-7-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-19.1k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Dynamics365?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Dynamics365?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365/commits/main)

</div>

Open-source tools can now cover a large part of a Dynamics 365 and Power Platform workflow: admin and developer toolboxes, PCF controls, CLI and ALM automation, client SDKs, test frameworks, starter kits and data migration. Every GitHub entry below was checked on 2026-11-16. Check each project's licence before you connect it to a Dataverse or Dynamics 365 environment, and note that some Microsoft repositories are source replicas of shipped packages.

## Contents

- [Dashboard](#dashboard)
- [Admin and dev toolboxes](#admin-and-dev-toolboxes)
- [PCF controls and galleries](#pcf-controls-and-galleries)
- [CLI, DevOps and ALM](#cli-devops-and-alm)
- [SDKs and client libraries](#sdks-and-client-libraries)
- [Testing](#testing)
- [Samples and component kits](#samples-and-component-kits)
- [Data migration and integration](#data-migration-and-integration)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">48</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">7</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">19.1k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">8.6k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">20/48</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">10</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-16. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-16. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-16. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">19.1k</span>) and combined forks (<span class="ev-est">8.6k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (48 of 48 entries for stars, 48 of 48 for forks).
- Pushed in the last 30 days (<span class="ev-est">20/48</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-17. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Power Fx</b></td><td>SDKs and client libraries</td><td align="right"><span class="ev-fact">3.4k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Power Apps Samples</b></td><td>Samples and component kits</td><td align="right"><span class="ev-fact">2.0k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Common Data Model</b></td><td>Data migration and integration</td><td align="right"><span class="ev-fact">1.8k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">4</td><td><b>Power Platform Connectors</b></td><td>SDKs and client libraries</td><td align="right"><span class="ev-fact">1.3k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">5</td><td><b>Power Apps Tools</b></td><td>CLI, DevOps and ALM</td><td align="right"><span class="ev-fact">1.1k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">6</td><td><b>CoE Starter Kit</b></td><td>Samples and component kits</td><td align="right"><span class="ev-fact">948</span></td><td><code>██████</code></td></tr>
<tr><td align="center">7</td><td><b>XrmToolBox</b></td><td>Admin and dev toolboxes</td><td align="right"><span class="ev-fact">654</span></td><td><code>████</code></td></tr>
<tr><td align="center">8</td><td><b>EasyRepro</b></td><td>Testing</td><td align="right"><span class="ev-fact">547</span></td><td><code>███</code></td></tr>
<tr><td align="center">9</td><td><b>PnP Power Apps Samples</b></td><td>Samples and component kits</td><td align="right"><span class="ev-fact">539</span></td><td><code>███</code></td></tr>
<tr><td align="center">10</td><td><b>Power Apps Code Apps</b></td><td>Samples and component kits</td><td align="right"><span class="ev-fact">526</span></td><td><code>███</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Admin and dev toolboxes" : 1230
    "PCF controls and galleries" : 880
    "CLI, DevOps and ALM" : 2330
    "SDKs and client libraries" : 6256
    "Testing" : 1022
    "Samples and component kits" : 5551
    "Data migration and integration" : 1870
```

### Licences

![MIT](https://img.shields.io/badge/MIT-37-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-5-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-4-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-1-64748b?style=flat-square) ![CC-BY-4.0](https://img.shields.io/badge/CC--BY--4.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with a Dynamics 365 or Dataverse environment.

## Admin and dev toolboxes

Windows and browser tools, many of them XrmToolBox plugins, for customising, querying and administering Dataverse and Dynamics 365 environments.

- [Dataverse REST Builder](https://github.com/GuidoPreite/DRB) - Application for creating and executing requests against the Dataverse Web API endpoint. This snapshot last saw a push on 2023-04-08. Stale: last push 2023-04-08, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/GuidoPreite/DRB?style=flat-square&label=%E2%AD%90)
- [DLaB XrmToolBox Tools](https://github.com/daryllabar/DLaB.Xrm.XrmToolBoxTools) - Collection of XrmToolBox plugins, including the Early Bound Generator for automating early-bound Dataverse classes. ![Stars](https://img.shields.io/github/stars/daryllabar/DLaB.Xrm.XrmToolBoxTools?style=flat-square&label=%E2%AD%90)
- [FetchXML Builder](https://github.com/rappen/FetchXMLBuilder) - XrmToolBox plugin for building FetchXML queries against Microsoft Dataverse, Dynamics 365 and older Dynamics CRM deployments, online and on-premises. ![Stars](https://img.shields.io/github/stars/rappen/FetchXMLBuilder?style=flat-square&label=%E2%AD%90)
- [Plugin Trace Viewer](https://github.com/rappen/PluginTraceViewer) - XrmToolBox plugin for investigating the Dataverse plug-in trace log, with filtering and display tools. This snapshot last saw a push on 2026-02-04. ![Stars](https://img.shields.io/github/stars/rappen/PluginTraceViewer?style=flat-square&label=%E2%AD%90)
- [Ribbon Workbench](https://github.com/scottdurow/RibbonWorkbench) - Tool for editing command-bar ribbons in Dynamics 365, first released as the 2016 workbench. This snapshot last saw a push on 2021-08-09. Stale: last push 2024-07-27, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/scottdurow/RibbonWorkbench?style=flat-square&label=%E2%AD%90)
- [SQL 4 CDS](https://github.com/MarkMpn/Sql4Cds) - Engine and XrmToolBox tool that runs standard SQL against Microsoft Dataverse and Dynamics 365 by translating it into supported Dataverse API requests. ![Stars](https://img.shields.io/github/stars/MarkMpn/Sql4Cds?style=flat-square&label=%E2%AD%90)
- [Web Resources Manager](https://github.com/MscrmTools/MsCrmTools.WebResourcesManager) - XrmToolBox plugin for managing Dataverse web resources. ![Stars](https://img.shields.io/github/stars/MscrmTools/MsCrmTools.WebResourcesManager?style=flat-square&label=%E2%AD%90)
- [XrmToolBox](https://github.com/MscrmTools/XrmToolBox) - Windows application, shipped with more than 30 plugins, that connects to Dataverse to help with customisation, configuration and operation of Dynamics 365 Customer Engagement and model-driven Power Apps. ![Stars](https://img.shields.io/github/stars/MscrmTools/XrmToolBox?style=flat-square&label=%E2%AD%90)

## PCF controls and galleries

Power Apps component framework (PCF) controls and kits that ship reusable code components for canvas apps, custom pages and model-driven apps.

- [Creator Kit](https://github.com/microsoft/powercat-creator-kit) - Toolkit for building Power Apps experiences on web and mobile, including a component library, PCF controls and other utilities. This snapshot last saw a push on 2024-11-19. Stale: last push 2025-03-10, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/microsoft/powercat-creator-kit?style=flat-square&label=%E2%AD%90)
- [PCFControls](https://github.com/rwilson504/PCFControls) - Reusable Power Apps component framework (PCF) controls. ![Stars](https://img.shields.io/github/stars/rwilson504/PCFControls?style=flat-square&label=%E2%AD%90)
- [Power CAT Code Components](https://github.com/microsoft/powercat-code-components) - Set of PCF controls, also shipped as part of the Creator Kit, including user-interface and utility components. This snapshot last saw a push on 2025-06-30. Stale: last push 2025-06-30, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/microsoft/powercat-code-components?style=flat-square&label=%E2%AD%90)
- [Power-Maverick PCF Controls](https://github.com/Power-Maverick/PCF-Controls) - Collection of Power Apps component framework (PCF) controls. This snapshot last saw a push on 2025-06-29. Stale: last push 2025-06-29, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/Power-Maverick/PCF-Controls?style=flat-square&label=%E2%AD%90)

## CLI, DevOps and ALM

Command-line, editor and pipeline tools that wrap or complement the Power Platform CLI for source control, build and deployment. The Power Platform CLI itself is distributed as a product installer rather than a public source repository, so it is not listed as a repo here.

- [ALM Accelerator Templates](https://github.com/microsoft/coe-alm-accelerator-templates) - Templates used by the ALM Accelerator for Power Platform to automate solution build and deployment. This snapshot last saw a push on 2025-02-17. ![Stars](https://img.shields.io/github/stars/microsoft/coe-alm-accelerator-templates?style=flat-square&label=%E2%AD%90)
- [Power Apps Tools](https://github.com/microsoft/powerapps-tools) - Collection of utilities and apps for Power Apps. The repository describes them as unsupported. This snapshot last saw a push on 2024-04-17. Stale: last push 2025-03-09, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/microsoft/powerapps-tools?style=flat-square&label=%E2%AD%90)
- [Power Platform Actions](https://github.com/microsoft/powerplatform-actions) - GitHub Actions that wrap the Power Platform CLI for solution export, unpack, deployment, environment management and static analysis. ![Stars](https://img.shields.io/github/stars/microsoft/powerplatform-actions?style=flat-square&label=%E2%AD%90)
- [Power Platform Build Tools](https://github.com/microsoft/powerplatform-build-tools) - Azure DevOps tasks that wrap the Power Platform CLI for solution synchronisation, build artefacts, deployment, environment management and Power Apps checker analysis. ![Stars](https://img.shields.io/github/stars/microsoft/powerplatform-build-tools?style=flat-square&label=%E2%AD%90)
- [Power Platform VS Code](https://github.com/microsoft/powerplatform-vscode) - Visual Studio Code extension for managing Power Platform environments and working with solutions from the editor. ![Stars](https://img.shields.io/github/stars/microsoft/powerplatform-vscode?style=flat-square&label=%E2%AD%90)
- [xRM CI Framework](https://github.com/WaelHamze/xrm-ci-framework) - Tools for automating the build and deployment of Dynamics 365 and Dataverse solutions. This snapshot last saw a push on 2026-01-11. ![Stars](https://img.shields.io/github/stars/WaelHamze/xrm-ci-framework?style=flat-square&label=%E2%AD%90)

## SDKs and client libraries

.NET, JavaScript/TypeScript, Python and PowerShell libraries for calling the Dataverse Web API or generating typed bindings. Some Microsoft repositories are code replicas of NuGet packages and may have extra build constraints, which the entry notes.

- [DLaB.Xrm](https://github.com/daryllabar/DLaB.Xrm) - Helper library of extension methods and utilities for Dataverse plug-in and .NET development. ![Stars](https://img.shields.io/github/stars/daryllabar/DLaB.Xrm?style=flat-square&label=%E2%AD%90)
- [DynamicsWebApi](https://github.com/AleksandrRogov/DynamicsWebApi) - Microsoft Dataverse Web API helper library for JavaScript and TypeScript. ![Stars](https://img.shields.io/github/stars/AleksandrRogov/DynamicsWebApi?style=flat-square&label=%E2%AD%90)
- [Microsoft.Xrm.Data.PowerShell](https://github.com/seanmcne/Microsoft.Xrm.Data.PowerShell) - PowerShell module, built on Microsoft.Xrm.Tooling.CrmConnector.Powershell, with functions for connecting to, querying and updating Dynamics 365 and Dataverse data. GitHub reports no licence file, so read the repository before you use it. This snapshot last saw a push on 2024-10-09. Stale: last push 2024-10-09, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/seanmcne/Microsoft.Xrm.Data.PowerShell?style=flat-square&label=%E2%AD%90)
- [Power Apps Tooling](https://github.com/microsoft/PowerApps-Tooling) - Tooling support for the Power Apps language and .msapp files. ![Stars](https://img.shields.io/github/stars/microsoft/PowerApps-Tooling?style=flat-square&label=%E2%AD%90)
- [Power Fx](https://github.com/microsoft/Power-Fx) - Source for the low-code programming language used in Power Platform. ![Stars](https://img.shields.io/github/stars/microsoft/Power-Fx?style=flat-square&label=%E2%AD%90)
- [Power Platform Connectors](https://github.com/microsoft/PowerPlatformConnectors) - Repository of connectors for Microsoft Power Automate, Power Apps and Azure Logic Apps. ![Stars](https://img.shields.io/github/stars/microsoft/PowerPlatformConnectors?style=flat-square&label=%E2%AD%90)
- [Power Platform Dataverse Client for Python](https://github.com/microsoft/PowerPlatform-DataverseClient-Python) - Official Python SDK for Microsoft Dataverse, wrapping the Dataverse Web API for records, queries, metadata, Pandas DataFrames and batch operations. ![Stars](https://img.shields.io/github/stars/microsoft/PowerPlatform-DataverseClient-Python?style=flat-square&label=%E2%AD%90)
- [Power Platform Dataverse Model Builder](https://github.com/microsoft/PowerPlatform-DataverseModelBuilder) - Code replica of the Dataverse Model Builder library, used to generate classes and API wrappers and also shipped with the Power Platform CLI. This snapshot last saw a push on 2024-05-08. ![Stars](https://img.shields.io/github/stars/microsoft/PowerPlatform-DataverseModelBuilder?style=flat-square&label=%E2%AD%90)
- [Power Platform Dataverse Service Client](https://github.com/microsoft/PowerPlatform-DataverseServiceClient) - Code replica of the Microsoft.PowerPlatform.Dataverse.Client library, the current .NET client for the Dataverse API. The README states that the Service Client cannot be built outside Microsoft, because of internal package dependencies. This snapshot last saw a push on 2025-06-12. Stale: last push 2025-06-12, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/microsoft/PowerPlatform-DataverseServiceClient?style=flat-square&label=%E2%AD%90)
- [XrmContext](https://github.com/context-and-oss/XrmContext) - Tool to generate early-bound .NET classes and enumerations for Dynamics 365 and CDS. This snapshot last saw a push on 2022-09-16. ![Stars](https://img.shields.io/github/stars/context-and-oss/XrmContext?style=flat-square&label=%E2%AD%90)
- [XrmDefinitelyTyped](https://github.com/context-and-oss/XrmDefinitelyTyped) - Tool to generate TypeScript declaration files for Dynamics 365 and Dataverse client-side and form scripting. This snapshot last saw a push on 2025-05-15. ![Stars](https://img.shields.io/github/stars/context-and-oss/XrmDefinitelyTyped?style=flat-square&label=%E2%AD%90)

## Testing

Unit, API and UI testing tools for plug-ins, custom APIs and model-driven or canvas apps. FakeXrmEasy changed licence between version 1 and version 2; both lines are listed, with the licence called out.

- [EasyRepro](https://github.com/microsoft/EasyRepro) - Automated UI testing API for Dynamics 365, covering common model-driven app commands. The GitHub repository is archived. This snapshot last saw a push on 2024-10-02. ![Stars](https://img.shields.io/github/stars/microsoft/EasyRepro?style=flat-square&label=%E2%AD%90)
- [FakeXrmEasy v1](https://github.com/jordimontana82/fake-xrm-easy) - In-memory test automation framework for Dynamics CRM and Dynamics 365 plug-ins and OrganizationService code. The GitHub repository is archived and is no longer maintained. GitHub reports no standard SPDX licence; the LICENSE.md file is MIT. This is the last 1.x line, which Dynamics Value states remains MIT licensed; versions 2 and later use a different licence. This snapshot last saw a push on 2024-06-16. ![Stars](https://img.shields.io/github/stars/jordimontana82/fake-xrm-easy?style=flat-square&label=%E2%AD%90)
- [FakeXrmEasy v2](https://github.com/DynamicsValue/fake-xrm-easy) - Current FakeXrmEasy test automation framework for Power Platform and Dataverse, split into Core, Plugins, Messages and related packages. GitHub reports no standard SPDX licence. From version 2 onwards the project uses a triple-licence model: the OSI-approved Reciprocal Public License 1.5, a modified PolyForm NonCommercial 1.0.0 licence, or a commercial licence. Version 1.x, listed separately, remains MIT. ![Stars](https://img.shields.io/github/stars/DynamicsValue/fake-xrm-easy?style=flat-square&label=%E2%AD%90)
- [Power Apps SpecFlow Bindings](https://github.com/Capgemini/powerapps-specflow-bindings) - SpecFlow bindings library for automating model-driven Power Apps. This snapshot last saw a push on 2025-04-23. Stale: last push 2025-05-12, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/Capgemini/powerapps-specflow-bindings?style=flat-square&label=%E2%AD%90)
- [Power Platform Playwright Samples](https://github.com/microsoft/power-platform-playwright-samples) - Reference Playwright automation samples for Power Platform, showing patterns for testing model-driven apps, canvas apps, custom pages and Gen UX pages. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. ![Stars](https://img.shields.io/github/stars/microsoft/power-platform-playwright-samples?style=flat-square&label=%E2%AD%90)
- [XrmMockup](https://github.com/context-and-oss/XrmMockup) - Engine that simulates a Dynamics 365 or Dataverse instance locally, including plugins and business logic, for automated tests. ![Stars](https://img.shields.io/github/stars/context-and-oss/XrmMockup?style=flat-square&label=%E2%AD%90)

## Samples and component kits

Official and community sample repositories, plus starter kits for CoE, automation and Power Apps. Several of these repositories are archived or no longer the in-product path; the entries say so.

- [Automation Kit](https://github.com/microsoft/powercat-automation-kit) - Open-source templates and tools for rolling out and managing Power Platform automation solutions, built on Power Automate, Power Apps and Dataverse. The README notes that the kit requires premium Power Platform licences. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. This snapshot last saw a push on 2025-03-26. Stale: last push 2025-03-31, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/microsoft/powercat-automation-kit?style=flat-square&label=%E2%AD%90)
- [CoE Starter Kit](https://github.com/microsoft/coe-starter-kit) - Power Platform Center of Excellence Starter Kit, historically used for governance, visibility and adoption. The GitHub repository is archived. The README states that the kit is no longer receiving ongoing investment and that core capabilities now live in the Power Platform admin center. GitHub reports no standard SPDX licence; an MIT licence file is in the tree. This snapshot last saw a push on 2026-05-15. ![Stars](https://img.shields.io/github/stars/microsoft/coe-starter-kit?style=flat-square&label=%E2%AD%90)
- [Dynamics 365 Apps Samples](https://github.com/microsoft/Dynamics365-Apps-Samples) - Sample code for Dynamics 365 apps. ![Stars](https://img.shields.io/github/stars/microsoft/Dynamics365-Apps-Samples?style=flat-square&label=%E2%AD%90)
- [Dynamics 365 FastTrack Implementation Assets](https://github.com/microsoft/Dynamics-365-FastTrack-Implementation-Assets) - Implementation guides and assets from the Dynamics 365 FastTrack programme. ![Stars](https://img.shields.io/github/stars/microsoft/Dynamics-365-FastTrack-Implementation-Assets?style=flat-square&label=%E2%AD%90)
- [PnP Power Apps Samples](https://github.com/pnp/powerapps-samples) - Curated community Microsoft Power Apps samples. The GitHub repository is archived. ![Stars](https://img.shields.io/github/stars/pnp/powerapps-samples?style=flat-square&label=%E2%AD%90)
- [PnP Power Fx Samples](https://github.com/pnp/powerfx-samples) - Community samples for the Power Fx low-code programming language. The GitHub repository is archived. ![Stars](https://img.shields.io/github/stars/pnp/powerfx-samples?style=flat-square&label=%E2%AD%90)
- [PnP Power Platform Samples](https://github.com/pnp/powerplatform-samples) - Website and gallery of community Power Platform samples, including Power Apps, Power Automate and related workloads. ![Stars](https://img.shields.io/github/stars/pnp/powerplatform-samples?style=flat-square&label=%E2%AD%90)
- [Power Apps Code Apps](https://github.com/microsoft/PowerAppsCodeApps) - Samples and tooling for creating custom web applications that run inside Power Apps. ![Stars](https://img.shields.io/github/stars/microsoft/PowerAppsCodeApps?style=flat-square&label=%E2%AD%90)
- [Power Apps Samples](https://github.com/microsoft/PowerApps-Samples) - Official sample code for Power Apps, including Dataverse, model-driven apps, canvas apps and related platform scenarios. ![Stars](https://img.shields.io/github/stars/microsoft/PowerApps-Samples?style=flat-square&label=%E2%AD%90)
- [Power Pages Samples](https://github.com/microsoft/power-pages-samples) - Sample websites for Power Pages. ![Stars](https://img.shields.io/github/stars/microsoft/power-pages-samples?style=flat-square&label=%E2%AD%90)
- [xRM Portals Community Edition](https://github.com/amervitz/xRM-Portals-Community-Edition) - Open-source portal framework for Microsoft Power Platform, built on Dataverse. The README states that work resumed on an informal basis after a six-year hiatus. ![Stars](https://img.shields.io/github/stars/amervitz/xRM-Portals-Community-Edition?style=flat-square&label=%E2%AD%90)

## Data migration and integration

Libraries and schema collections for moving or sharing Dataverse data. SQL 4 CDS and Microsoft.Xrm.Data.PowerShell, listed above, are also used for data work.

- [Common Data Model](https://github.com/microsoft/CDM) - Standard, extensible collection of schemas (entities, attributes and relationships) that represent business concepts such as Account, Contact and Lead, to help with data interoperability. Licensed under CC BY-4.0, which is not an OSI software licence. This snapshot last saw a push on 2025-01-22. Stale: last push 2025-01-22, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/microsoft/CDM?style=flat-square&label=%E2%AD%90)
- [Xrm Data Migration](https://github.com/Capgemini/xrm-datamigration) - Library for exporting and importing Microsoft Dataverse data, with JSON and CSV support. This snapshot last saw a push on 2023-09-29. Stale: last push 2023-09-29, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/Capgemini/xrm-datamigration?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Dynamics365&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Dynamics365&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>

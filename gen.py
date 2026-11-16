#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": r[3] if len(r) > 3 and r[3] else "none",
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-16"
ACTIVE_SINCE = "2026-10-17"
NO_SPDX = "GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it."
NO_LIC = "GitHub reports no licence file, so read the repository before you use it."
MIT_IN_TREE = "GitHub reports no standard SPDX licence; an MIT licence file is in the tree."

C = [
    (
        "Admin and dev toolboxes",
        None,
        [
            (
                "Dataverse REST Builder",
                "GuidoPreite/DRB",
                "Application for creating and executing requests against the Dataverse Web API endpoint. This snapshot last saw a push on 2023-04-08.",
            ),
            (
                "DLaB XrmToolBox Tools",
                "daryllabar/DLaB.Xrm.XrmToolBoxTools",
                "Collection of XrmToolBox plugins, including the Early Bound Generator for automating early-bound Dataverse classes.",
            ),
            (
                "FetchXML Builder",
                "rappen/FetchXMLBuilder",
                "XrmToolBox plugin for building FetchXML queries against Microsoft Dataverse, Dynamics 365 and older Dynamics CRM deployments, online and on-premises.",
            ),
            (
                "Plugin Trace Viewer",
                "rappen/PluginTraceViewer",
                "XrmToolBox plugin for investigating the Dataverse plug-in trace log, with filtering and display tools. This snapshot last saw a push on 2026-02-04.",
            ),
            (
                "Ribbon Workbench",
                "scottdurow/RibbonWorkbench",
                "Tool for editing command-bar ribbons in Dynamics 365, first released as the 2016 workbench. This snapshot last saw a push on 2021-08-09.",
            ),
            (
                "SQL 4 CDS",
                "MarkMpn/Sql4Cds",
                "Engine and XrmToolBox tool that runs standard SQL against Microsoft Dataverse and Dynamics 365 by translating it into supported Dataverse API requests.",
            ),
            (
                "Web Resources Manager",
                "MscrmTools/MsCrmTools.WebResourcesManager",
                "XrmToolBox plugin for managing Dataverse web resources.",
            ),
            (
                "XrmToolBox",
                "MscrmTools/XrmToolBox",
                "Windows application, shipped with more than 30 plugins, that connects to Dataverse to help with customisation, configuration and operation of Dynamics 365 Customer Engagement and model-driven Power Apps.",
            ),
        ],
    ),
    (
        "PCF controls and galleries",
        None,
        [
            (
                "Creator Kit",
                "microsoft/powercat-creator-kit",
                "Toolkit for building Power Apps experiences on web and mobile, including a component library, PCF controls and other utilities. This snapshot last saw a push on 2024-11-19.",
            ),
            (
                "PCFControls",
                "rwilson504/PCFControls",
                "Reusable Power Apps component framework (PCF) controls.",
            ),
            (
                "Power CAT Code Components",
                "microsoft/powercat-code-components",
                "Set of PCF controls, also shipped as part of the Creator Kit, including user-interface and utility components. This snapshot last saw a push on 2025-06-30.",
            ),
            (
                "Power-Maverick PCF Controls",
                "Power-Maverick/PCF-Controls",
                "Collection of Power Apps component framework (PCF) controls. This snapshot last saw a push on 2025-06-29.",
            ),
        ],
    ),
    (
        "CLI, DevOps and ALM",
        None,
        [
            (
                "ALM Accelerator Templates",
                "microsoft/coe-alm-accelerator-templates",
                "Templates used by the ALM Accelerator for Power Platform to automate solution build and deployment. This snapshot last saw a push on 2025-02-17.",
            ),
            (
                "Power Apps Tools",
                "microsoft/powerapps-tools",
                "Collection of utilities and apps for Power Apps. The repository describes them as unsupported. This snapshot last saw a push on 2024-04-17.",
            ),
            (
                "Power Platform Actions",
                "microsoft/powerplatform-actions",
                "GitHub Actions that wrap the Power Platform CLI for solution export, unpack, deployment, environment management and static analysis.",
            ),
            (
                "Power Platform Build Tools",
                "microsoft/powerplatform-build-tools",
                "Azure DevOps tasks that wrap the Power Platform CLI for solution synchronisation, build artefacts, deployment, environment management and Power Apps checker analysis.",
            ),
            (
                "Power Platform VS Code",
                "microsoft/powerplatform-vscode",
                "Visual Studio Code extension for managing Power Platform environments and working with solutions from the editor.",
            ),
            (
                "xRM CI Framework",
                "WaelHamze/xrm-ci-framework",
                "Tools for automating the build and deployment of Dynamics 365 and Dataverse solutions. This snapshot last saw a push on 2026-01-11.",
            ),
        ],
    ),
    (
        "SDKs and client libraries",
        None,
        [
            (
                "DLaB.Xrm",
                "daryllabar/DLaB.Xrm",
                "Helper library of extension methods and utilities for Dataverse plug-in and .NET development.",
            ),
            (
                "DynamicsWebApi",
                "AleksandrRogov/DynamicsWebApi",
                "Microsoft Dataverse Web API helper library for JavaScript and TypeScript.",
            ),
            (
                "Microsoft.Xrm.Data.PowerShell",
                "seanmcne/Microsoft.Xrm.Data.PowerShell",
                "PowerShell module, built on Microsoft.Xrm.Tooling.CrmConnector.Powershell, with functions for connecting to, querying and updating Dynamics 365 and Dataverse data. " + NO_LIC + " This snapshot last saw a push on 2024-10-09.",
            ),
            (
                "Power Apps Tooling",
                "microsoft/PowerApps-Tooling",
                "Tooling support for the Power Apps language and .msapp files.",
            ),
            (
                "Power Fx",
                "microsoft/Power-Fx",
                "Source for the low-code programming language used in Power Platform.",
            ),
            (
                "Power Platform Connectors",
                "microsoft/PowerPlatformConnectors",
                "Repository of connectors for Microsoft Power Automate, Power Apps and Azure Logic Apps.",
            ),
            (
                "Power Platform Dataverse Client for Python",
                "microsoft/PowerPlatform-DataverseClient-Python",
                "Official Python SDK for Microsoft Dataverse, wrapping the Dataverse Web API for records, queries, metadata, Pandas DataFrames and batch operations.",
            ),
            (
                "Power Platform Dataverse Model Builder",
                "microsoft/PowerPlatform-DataverseModelBuilder",
                "Code replica of the Dataverse Model Builder library, used to generate classes and API wrappers and also shipped with the Power Platform CLI. This snapshot last saw a push on 2024-05-08.",
            ),
            (
                "Power Platform Dataverse Service Client",
                "microsoft/PowerPlatform-DataverseServiceClient",
                "Code replica of the Microsoft.PowerPlatform.Dataverse.Client library, the current .NET client for the Dataverse API. The README states that the Service Client cannot be built outside Microsoft, because of internal package dependencies. This snapshot last saw a push on 2025-06-12.",
            ),
            (
                "XrmContext",
                "context-and-oss/XrmContext",
                "Tool to generate early-bound .NET classes and enumerations for Dynamics 365 and CDS. This snapshot last saw a push on 2022-09-16.",
            ),
            (
                "XrmDefinitelyTyped",
                "context-and-oss/XrmDefinitelyTyped",
                "Tool to generate TypeScript declaration files for Dynamics 365 and Dataverse client-side and form scripting. This snapshot last saw a push on 2025-05-15.",
            ),
        ],
    ),
    (
        "Testing",
        None,
        [
            (
                "EasyRepro",
                "microsoft/EasyRepro",
                "Automated UI testing API for Dynamics 365, covering common model-driven app commands. The GitHub repository is archived. This snapshot last saw a push on 2024-10-02.",
            ),
            (
                "FakeXrmEasy v1",
                "jordimontana82/fake-xrm-easy",
                "In-memory test automation framework for Dynamics CRM and Dynamics 365 plug-ins and OrganizationService code. The GitHub repository is archived and is no longer maintained. GitHub reports no standard SPDX licence; the LICENSE.md file is MIT. This is the last 1.x line, which Dynamics Value states remains MIT licensed; versions 2 and later use a different licence. This snapshot last saw a push on 2024-06-16.",
            ),
            (
                "FakeXrmEasy v2",
                "DynamicsValue/fake-xrm-easy",
                "Current FakeXrmEasy test automation framework for Power Platform and Dataverse, split into Core, Plugins, Messages and related packages. GitHub reports no standard SPDX licence. From version 2 onwards the project uses a triple-licence model: the OSI-approved Reciprocal Public License 1.5, a modified PolyForm NonCommercial 1.0.0 licence, or a commercial licence. Version 1.x, listed separately, remains MIT.",
            ),
            (
                "Power Apps SpecFlow Bindings",
                "Capgemini/powerapps-specflow-bindings",
                "SpecFlow bindings library for automating model-driven Power Apps. This snapshot last saw a push on 2025-04-23.",
            ),
            (
                "Power Platform Playwright Samples",
                "microsoft/power-platform-playwright-samples",
                "Reference Playwright automation samples for Power Platform, showing patterns for testing model-driven apps, canvas apps, custom pages and Gen UX pages. " + MIT_IN_TREE,
            ),
            (
                "XrmMockup",
                "context-and-oss/XrmMockup",
                "Engine that simulates a Dynamics 365 or Dataverse instance locally, including plugins and business logic, for automated tests.",
            ),
        ],
    ),
    (
        "Samples and component kits",
        None,
        [
            (
                "Automation Kit",
                "microsoft/powercat-automation-kit",
                "Open-source templates and tools for rolling out and managing Power Platform automation solutions, built on Power Automate, Power Apps and Dataverse. The README notes that the kit requires premium Power Platform licences. " + MIT_IN_TREE + " This snapshot last saw a push on 2025-03-26.",
            ),
            (
                "CoE Starter Kit",
                "microsoft/coe-starter-kit",
                "Power Platform Center of Excellence Starter Kit, historically used for governance, visibility and adoption. The GitHub repository is archived. The README states that the kit is no longer receiving ongoing investment and that core capabilities now live in the Power Platform admin center. " + MIT_IN_TREE + " This snapshot last saw a push on 2026-05-15.",
            ),
            (
                "Dynamics 365 Apps Samples",
                "microsoft/Dynamics365-Apps-Samples",
                "Sample code for Dynamics 365 apps.",
            ),
            (
                "Dynamics 365 FastTrack Implementation Assets",
                "microsoft/Dynamics-365-FastTrack-Implementation-Assets",
                "Implementation guides and assets from the Dynamics 365 FastTrack programme.",
            ),
            (
                "PnP Power Apps Samples",
                "pnp/powerapps-samples",
                "Curated community Microsoft Power Apps samples. The GitHub repository is archived.",
            ),
            (
                "PnP Power Fx Samples",
                "pnp/powerfx-samples",
                "Community samples for the Power Fx low-code programming language. The GitHub repository is archived.",
            ),
            (
                "PnP Power Platform Samples",
                "pnp/powerplatform-samples",
                "Website and gallery of community Power Platform samples, including Power Apps, Power Automate and related workloads.",
            ),
            (
                "Power Apps Code Apps",
                "microsoft/PowerAppsCodeApps",
                "Samples and tooling for creating custom web applications that run inside Power Apps.",
            ),
            (
                "Power Apps Samples",
                "microsoft/PowerApps-Samples",
                "Official sample code for Power Apps, including Dataverse, model-driven apps, canvas apps and related platform scenarios.",
            ),
            (
                "Power Pages Samples",
                "microsoft/power-pages-samples",
                "Sample websites for Power Pages.",
            ),
            (
                "xRM Portals Community Edition",
                "amervitz/xRM-Portals-Community-Edition",
                "Open-source portal framework for Microsoft Power Platform, built on Dataverse. The README states that work resumed on an informal basis after a six-year hiatus.",
            ),
        ],
    ),
    (
        "Data migration and integration",
        None,
        [
            (
                "Common Data Model",
                "microsoft/CDM",
                "Standard, extensible collection of schemas (entities, attributes and relationships) that represent business concepts such as Account, Contact and Lead, to help with data interoperability. Licensed under CC BY-4.0, which is not an OSI software licence. This snapshot last saw a push on 2025-01-22.",
            ),
            (
                "Xrm Data Migration",
                "Capgemini/xrm-datamigration",
                "Library for exporting and importing Microsoft Dataverse data, with JSON and CSV support. This snapshot last saw a push on 2023-09-29.",
            ),
        ],
    ),
]

INTRO = {
    "Admin and dev toolboxes": "Windows and browser tools, many of them XrmToolBox plugins, for customising, querying and administering Dataverse and Dynamics 365 environments.\n",
    "PCF controls and galleries": "Power Apps component framework (PCF) controls and kits that ship reusable code components for canvas apps, custom pages and model-driven apps.\n",
    "CLI, DevOps and ALM": "Command-line, editor and pipeline tools that wrap or complement the Power Platform CLI for source control, build and deployment. The Power Platform CLI itself is distributed as a product installer rather than a public source repository, so it is not listed as a repo here.\n",
    "SDKs and client libraries": ".NET, JavaScript/TypeScript, Python and PowerShell libraries for calling the Dataverse Web API or generating typed bindings. Some Microsoft repositories are code replicas of NuGet packages and may have extra build constraints, which the entry notes.\n",
    "Testing": "Unit, API and UI testing tools for plug-ins, custom APIs and model-driven or canvas apps. FakeXrmEasy changed licence between version 1 and version 2; both lines are listed, with the licence called out.\n",
    "Samples and component kits": "Official and community sample repositories, plus starter kits for CoE, automation and Power Apps. Several of these repositories are archived or no longer the in-product path; the entries say so.\n",
    "Data migration and integration": "Libraries and schema collections for moving or sharing Dataverse data. SQL 4 CDS and Microsoft.Xrm.Data.PowerShell, listed above, are also used for data work.\n",
}

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

RELATED = [
    ("Awesome Craft", "Awesome-Craft", "A curated list of open-source, self-hostable alternatives to popular SaaS tools."),
    ("Awesome Craft 3DPrinting", "Awesome-Craft-3DPrinting", "A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection."),
    ("Awesome Craft Agents", "Awesome-Craft-Agents", "A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs."),
    ("Awesome Craft AI", "Awesome-Craft-AI", "A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure."),
    ("Awesome Craft BSC", "Awesome-Craft-BSC", "A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB."),
    ("Awesome Craft Creative", "Awesome-Craft-Creative", "A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design."),
    ("Awesome Craft CUDA", "Awesome-Craft-CUDA", "A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects."),
    ("Awesome Craft DeepSeek", "Awesome-Craft-DeepSeek", "A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models."),
    ("Awesome Craft DevOps", "Awesome-Craft-DevOps", "A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools."),
    ("Awesome Craft DNA", "Awesome-Craft-DNA", "A curated list of open-source tools for DNA, genomics and synthetic biology."),
    ("Awesome Craft Ethereum", "Awesome-Craft-Ethereum", "A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools."),
    ("Awesome Craft EV", "Awesome-Craft-EV", "A curated list of open-source software and hardware for electric vehicles and charging."),
    ("Awesome Craft Hardware", "Awesome-Craft-Hardware", "A curated list of open-source tools for PCB, FPGA, ASIC and chip design."),
    ("Awesome Craft Hyperliquid", "Awesome-Craft-Hyperliquid", "A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem."),
    ("Awesome Craft Jarvis", "Awesome-Craft-Jarvis", "A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory."),
    ("Awesome Craft Malaysia", "Awesome-Craft-Malaysia", "A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately."),
    ("Awesome Craft Mars", "Awesome-Craft-Mars", "A curated list of open-source tools and open data for Mars missions and settlement planning."),
    ("Awesome Craft Neuro", "Awesome-Craft-Neuro", "A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology."),
    ("Awesome Craft Robotics", "Awesome-Craft-Robotics", "A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware."),
    ("Awesome Craft SecondBrain", "Awesome-Craft-SecondBrain", "A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs."),
    ("Awesome Craft Solana", "Awesome-Craft-Solana", "A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries."),
    ("Awesome Craft Space", "Awesome-Craft-Space", "A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more."),
    ("Awesome Craft Starlink", "Awesome-Craft-Starlink", "A curated list of open-source tools for Starlink and other LEO satellite internet systems."),
    ("Awesome Craft Web3", "Awesome-Craft-Web3", "A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure."),
]


def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# Awesome Craft Dynamics365 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.

<img src="assets/craft-dynamics365.svg" alt="Pixel-art workshop with a tools chest, a data grid on a screen and a network of linked records, labelled CRAFT DYNAMICS365" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Dynamics365?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Dynamics365?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365/commits/main)

</div>

Open-source tools can now cover a large part of a Dynamics 365 and Power Platform workflow: admin and developer toolboxes, PCF controls, CLI and ALM automation, client SDKs, test frameworks, starter kits and data migration. Every GitHub entry below was checked on {AS}. Check each project's licence before you connect it to a Dataverse or Dynamics 365 environment, and note that some Microsoft repositories are source replicas of shipped packages.

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + "Read each project licence before you use it with a Dynamics 365 or Dataverse environment.\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    "[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Dynamics365&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Dynamics365&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)

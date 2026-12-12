[English](README.md) · [简体中文](README.zh-CN.md)

<div align="center"><img src=".github/banner.svg" width="100%" alt="awesome-ai-browser-automation banner"></div>

# Awesome AI Browser Automation

A curated map of the tools that let software drive a browser — web agents, computer-use APIs, cloud browsers, MCP bridges, and the benchmarks that keep their claims honest.

<p align="center">
  <a href="https://github.com/Serennity007/awesome-ai-browser-automation"><img src="https://img.shields.io/github/stars/Serennity007/awesome-ai-browser-automation?style=flat-square" alt="Stars"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square" alt="PRs Welcome"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/updated-2026--12--12-blue?style=flat-square" alt="Updated 2026-12-12">
  <img src="https://img.shields.io/badge/entries-56-lightgrey?style=flat-square" alt="56 entries">
  <a href="https://github.com/Serennity007/awesome-ai-browser-automation/actions/workflows/link-check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Serennity007/awesome-ai-browser-automation/link-check.yml?style=flat-square&label=link%20check" alt="link check"></a>
</p>

## Why now

Browser automation used to mean writing selectors. Now a model can look at the page and decide what to click. That shift moved the hard problems: not "how do I find the button" but "whose login is this, what happens when the agent clicks the wrong thing, and how do I prove the run was correct". This list is for developers, QA engineers and RPA people who have to ship those decisions, not just demo them.

## Contents

- [Why this list](#why-this-list)
- [Start here](#start-here)
- [Open-source frameworks & agent SDKs](#open-source-frameworks--agent-sdks)
- [Commercial web agents & computer-use APIs](#commercial-web-agents--computer-use-apis)
- [Browser infrastructure: cloud browsers, sessions, proxies](#browser-infrastructure-cloud-browsers-sessions-proxies)
- [Testing, recording & scripted automation](#testing-recording--scripted-automation)
- [MCP & agent integration](#mcp--agent-integration)
- [Benchmarks, learning & reference implementations](#benchmarks-learning--reference-implementations)
- [How links are verified](#how-links-are-verified)
- [Pitfalls & safety boundaries](#pitfalls--safety-boundaries)
- [Prompts you can copy](#prompts-you-can-copy)
- [Contributing](#contributing)
- [License](#license)

## Why this list

Most "awesome AI browser" lists stop at a logo grid. This one labels the three facts that decide whether a tool survives contact with a real workflow:

1. **Form** — is it a library you run, a hosted service you call, an API on a model provider, or a browser extension? Automation frameworks and managed services are not interchangeable, and this list never mixes them in one row.
2. **Free tier** — `free` (open source, runs locally), `limited` (free credits or trial), `paid`, or `unknown` when the vendor page did not state it. Price bands only, never guessed numbers.
3. **What it actually controls** — your own logged-in browser, a fresh remote browser, or a whole desktop. That single difference determines whether a tool can touch your production accounts.

Rows are checked against the vendor page or repository on 2026-12-12; the raw HTTP codes live in [`link-check.tsv`](link-check.tsv). No listing is paid, sponsored, or affiliate.

## Start here

| If you need to… | Start with | Why |
| --- | --- | --- |
| Build a bot that fills a form end to end | [browser-use](https://github.com/browser-use/browser-use), [Skyvern](https://github.com/Skyvern-AI/skyvern) | Both take a natural-language task and drive a real browser; Skyvern leans on vision, browser-use on Playwright primitives |
| Run end-to-end tests on your own app | [Playwright](https://github.com/microsoft/playwright), [Midscene.js](https://github.com/web-infra-dev/midscene), [Momentic](https://momentic.ai) | Scripted tests stay cheapest; add AI locators where selectors keep breaking |
| Collect information across many sites | [Stagehand](https://github.com/browserbase/stagehand), [Browserbase](https://www.browserbase.com), [Crawlee](https://github.com/apify/crawlee) | Structure extraction, session reuse and scale are the bottlenecks, not clicking |
| Give your agent a browser | [Playwright MCP](https://github.com/microsoft/playwright-mcp), [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | No new agent framework needed: the tools appear over MCP |
| Keep a human in the loop | [ChatGPT Work cloud browser](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt), [Skyvern](https://github.com/Skyvern-AI/skyvern), [Anchor Browser](https://anchorbrowser.io) | All three pause for sign-in or confirmation instead of running unattended |
| Run hundreds of concurrent sessions | [Steel](https://steel.dev), [Hyperbrowser](https://www.hyperbrowser.ai), [Browserless](https://www.browserless.io) | Session limits and pricing are explicit per plan |
| Measure whether an agent is actually good | [WebArena](https://github.com/web-arena-x/webarena), [BrowserGym](https://github.com/ServiceNow/BrowserGym), [WebVoyager](https://github.com/MinorJerry/WebVoyager) | Reproducible tasks beat a Twitter demo |

## Open-source frameworks & agent SDKs

| Name | What it does | Free tier | Form |
| --- | --- | --- | --- |
| **[browser-use](https://github.com/browser-use/browser-use)** | Python library that lets an LLM drive a real browser through Playwright; a hosted cloud option is offered separately. | free | OSS library + cloud |
| **[Stagehand](https://github.com/browserbase/stagehand)** | TypeScript SDK adding AI `act`/`extract`/`observe` calls on top of Playwright, local or on Browserbase. | free | OSS SDK |
| **[Midscene.js](https://github.com/web-infra-dev/midscene)** | Drives web and mobile UI from natural language or screenshots and returns a visual report per run. | free | OSS library |
| **[Skyvern](https://github.com/Skyvern-AI/skyvern)** | Vision-based workflow automation meant to replace brittle selectors; self-host with Docker or use the managed cloud. | free | OSS (AGPL-3.0) + cloud |
| **[Notte](https://github.com/nottelabs/notte)** | Python SDK and cloud platform for web agents, bundling sessions, extraction, proxies and a CLI. | free | OSS SDK + cloud |
| **[LaVague](https://github.com/lavague-ai/LaVague)** | Early open-source web-agent framework; still the clearest read on agent-loop design, though development has slowed. | free | OSS framework |
| **[Agent-E](https://github.com/EmergenceAI/Agent-E)** | Emergence AI's planner/executor agent that breaks a browser task into subtasks; research-leaning codebase. | free | OSS framework |
| **[Nanobrowser](https://github.com/nanobrowser/nanobrowser)** | Open-source Chrome extension running multi-agent browser automation locally on your own model keys. | free | OSS extension |
| **[AgentQL](https://github.com/tinyfish-io/agentql)** | Query language plus Playwright integration for selecting elements and extracting data with fewer brittle selectors. | free | OSS SDK |
| **[Browser Harness](https://github.com/browser-use/browser-harness)** | Lets coding agents such as Claude Code or Codex drive your own already-logged-in Chrome. | free | OSS tooling |
| **[DrissionPage](https://github.com/g1879/DrissionPage)** | Python library that combines browser control with plain HTTP requests; widely used in Chinese automation projects. | free | OSS library |
| **[Crawlee](https://github.com/apify/crawlee)** | Apify's crawling and browser automation library with queues, storage and sane defaults for scale. | free | OSS library |
| **[OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt)** | Records a desktop or browser workflow and replays it, with LLM hooks for adapting recorded steps. | free | OSS tool |
| **[OmniParser](https://github.com/microsoft/OmniParser)** | Microsoft's screenshot parser turning raw UI into structured elements, used to ground computer-use agents. | free | OSS model |
| **[Self-Operating Computer](https://github.com/OthersideAI/self-operating-computer)** | Runs a model against your desktop through screenshots and mouse/keyboard actions; small, readable reference. | free | OSS tool |
| **[Open Interpreter](https://github.com/openinterpreter/openinterpreter)** | Local code-execution agent whose computer-control modes can drive a browser through generated scripts. | free | OSS tool |

## Commercial web agents & computer-use APIs

| Name | What it does | Free tier | Form |
| --- | --- | --- | --- |
| **[ChatGPT Work cloud browser](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)** | OpenAI's remote browser inside ChatGPT Work: reads pages, clicks and fills forms, pauses for sign-in and confirmation. | paid | Hosted agent |
| **[Anthropic computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)** | Screenshot plus mouse/keyboard toolset for Claude; you supply the VM and execute every action. | paid | Model API |
| **[Anthropic browser use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool)** | Newer Claude toolset that acts on page elements instead of raw pixels, so no full desktop is needed. | paid | Model API |
| **[Gemini computer use](https://ai.google.dev/gemini-api/docs/computer-use)** | Google's tool for browser, mobile and desktop control from screenshots; supported models vary by version. | unknown | Model API |
| **[Amazon Nova Act](https://nova.amazon.com/act)** | AWS service and SDK for automating UI workflows, with a playground for exploration and managed deployment. | unknown | Cloud service |
| **[Claude in Chrome](https://claude.com/claude-in-chrome)** | Anthropic browser extension that reads the tab you are signed in to, then clicks, types and fills forms. | paid | Browser extension |

## Browser infrastructure: cloud browsers, sessions, proxies

| Name | What it does | Free tier | Form |
| --- | --- | --- | --- |
| **[Browserbase](https://www.browserbase.com)** | Managed browser sessions with live view, recordings, stealth and proxies; a free plan exists before usage billing. | limited | Cloud service |
| **[Steel](https://steel.dev)** | Hosted browser API plus a self-hostable open-source edition; launch plan starts at zero with one-time credits. | limited | Cloud + OSS |
| **[Hyperbrowser](https://www.hyperbrowser.ai)** | Cloud browser sessions, sandboxes and agent APIs; free accounts get credits and one concurrent session. | limited | Cloud service |
| **[Browserless](https://www.browserless.io)** | Browsers-as-a-service with a self-hosted Docker option; the free plan includes a monthly unit allowance. | limited | Cloud + OSS |
| **[Airtop](https://www.airtop.ai)** | Cloud browsers for agents plus an agent builder; the free plan lists credits and three concurrent sessions. | limited | Cloud service |
| **[Anchor Browser](https://anchorbrowser.io)** | Managed browser environments aimed at fleets of deterministic tasks; its pricing page showed no free tier. | unknown | Cloud service |
| **[Lightpanda](https://github.com/lightpanda-io/browser)** | Headless browser written for automation workloads rather than pixel-perfect compatibility; low memory footprint, AGPL-3.0. | free | OSS browser |

## Testing, recording & scripted automation

| Name | What it does | Free tier | Form |
| --- | --- | --- | --- |
| **[Playwright](https://github.com/microsoft/playwright)** | Cross-browser automation and testing library with tracing, codegen and several language bindings. | free | OSS framework |
| **[Puppeteer](https://github.com/puppeteer/puppeteer)** | Chrome-focused Node library with direct DevTools protocol access and a very large ecosystem. | free | OSS library |
| **[Selenium](https://github.com/SeleniumHQ/selenium)** | The long-standing WebDriver standard and grid, with official bindings in many languages. | free | OSS framework |
| **[Cypress](https://github.com/cypress-io/cypress)** | Developer-friendly end-to-end test runner for JavaScript teams, with time-travel debugging and a test runner UI. | free | OSS framework |
| **[SeleniumBase](https://github.com/seleniumbase/SeleniumBase)** | Python framework layered on Selenium and Playwright, bundling a test runner, recorder and assertion helpers. | free | OSS framework |
| **[mabl](https://www.mabl.com)** | Commercial low-code testing platform with agentic test maintenance and credit-based pricing; trial instead of a free tier. | limited | Cloud service |
| **[Momentic](https://momentic.ai)** | AI-native end-to-end testing with natural-language locators and auto-healing; free plan includes usage credit each month. | limited | Cloud service |

## MCP & agent integration

| Name | What it does | Free tier | Form |
| --- | --- | --- | --- |
| **[Playwright MCP](https://github.com/microsoft/playwright-mcp)** | Microsoft's MCP server exposing Playwright browsing to MCP clients, mainly through accessibility snapshots. | free | OSS MCP server |
| **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** | Google's MCP server giving agents DevTools: performance traces, console, network and page control. | free | OSS MCP server |
| **[Browser MCP](https://github.com/BrowserMCP/mcp)** | MCP server that drives your existing browser through an extension, so your own sessions stay in place. | free | OSS MCP server |
| **[browser-use MCP](https://docs.browser-use.com/open-source/mcp)** | MCP mode built into browser-use, letting any MCP client hand browser tasks to the library. | free | OSS + docs |
| **[Hyperbrowser MCP](https://github.com/hyperbrowserai/mcp)** | MCP server wrapping Hyperbrowser sessions and extraction calls. | free | OSS MCP server |
| **[Skyvern MCP](https://www.skyvern.com/docs/developers/getting-started/mcp)** | Skyvern's MCP integration for triggering managed browser workflows from agent clients. | free | OSS + docs |
| **[WebMCP](https://github.com/webmachinelearning/webmcp)** | Emerging browser standard letting websites expose tools directly to agents; specs and reference implementations. | free | Standard / OSS |
| **[Browserbase Skills](https://github.com/browserbase/skills)** | Browserbase's official agent skills for reaching the web from coding agents. | free | OSS skills |

## Benchmarks, learning & reference implementations

| Name | What it does | Free tier | Form |
| --- | --- | --- | --- |
| **[WebVoyager](https://github.com/MinorJerry/WebVoyager)** | End-to-end web agent benchmark on live sites, built around a multimodal browsing setup. | free | Benchmark |
| **[WebArena](https://github.com/web-arena-x/webarena)** | Self-hosted realistic web environments for reproducible agent evaluation. | free | Benchmark |
| **[VisualWebArena](https://github.com/web-arena-x/visualwebarena)** | Visual variant of WebArena with image-based tasks scored on screenshot-only agents. | free | Benchmark |
| **[OSWorld](https://github.com/xlang-ai/OSWorld)** | Desktop computer-use benchmark across real applications and operating systems. | free | Benchmark |
| **[BrowserGym](https://github.com/ServiceNow/BrowserGym)** | Gym-style environment putting many web-agent benchmarks behind one action and observation space. | free | Benchmark harness |
| **[WebLINX](https://github.com/McGill-NLP/weblinx)** | Dataset and benchmark for conversational web navigation with human demonstrations. | free | Dataset |
| **[Mind2Web](https://github.com/OSU-NLP-Group/Mind2Web)** | Large dataset for generalist web agents, with tasks spread across many real websites. | free | Dataset |
| **[WorkArena](https://github.com/ServiceNow/WorkArena)** | ServiceNow benchmark of common knowledge-work tasks performed in an enterprise web app. | free | Benchmark |
| **[TheAgentCompany](https://github.com/TheAgentCompany/TheAgentCompany)** | Simulated company environment for evaluating agents on realistic multi-step software work. | free | Benchmark |
| **[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)** | Anthropic's engineering guide on agent patterns, including when a deterministic script is the better answer. | free | Guide |
| **[Claude Quickstarts](https://github.com/anthropics/claude-quickstarts)** | Anthropic reference implementations, including a Docker-based computer-use demo you can run locally. | free | Reference code |
| **[computer-use-preview](https://github.com/google-gemini/computer-use-preview)** | Google's reference implementation and samples for the Gemini computer-use tool. | free | Reference code |

## How links are verified

Every URL in both READMEs was requested on **2026-12-12** and the HTTP status recorded in [`link-check.tsv`](link-check.tsv) (`url`, `http_code`, `method`, `checked_at`).

- GitHub projects were checked with `gh api repos/<owner>/<repo>` for existence, archived state and license; the page URL was then fetched over HTTPS.
- Other links were fetched with `curl -sS -L -o /dev/null -w "%{http_code}"`.
- A few sites answer `403` to command-line clients while rendering fine in a browser; those rows are marked `web_fetch-ok` only when a browser-style fetch succeeded.

Limitations, stated plainly: a `200` proves a page exists today, not that a product is good, maintained or secure. Star counts change daily and are deliberately not used as a ranking here. Deprecated products are removed rather than left with a quiet "archived" note; if a row disappears, its link went dead or the product no longer exists.

Nothing on this list is a paid placement. There are no affiliate, tracking or referral links, and no vendor can buy a row.

- **This page re-checks itself.** The [`link-check`](.github/workflows/link-check.yml) GitHub Action re-requests every link here every Monday and on README changes; a red run means a link died and is queued for repair.

## Pitfalls & safety boundaries

- **Login state is the real permission boundary.** An agent that drives your signed-in browser inherits every permission that account has. Prefer a remote browser with its own session (Browserbase, Steel, Hyperbrowser) or a scoped test account over your personal profile.
- **Credentials should never reach the model.** Pass them through a secure sign-in form or a vault, and check the vendor's claim that the model cannot read them. If a tool asks you to paste a password into a prompt, that tool is not production-ready.
- **The target site's terms come first.** Read `robots.txt` and the ToS before automating a site; "technically possible" is not "allowed". Rate-limit yourself, identify your traffic, and stop when a site blocks agents instead of working around it.
- **CAPTCHA and bot defences are a stop signal, not a puzzle.** This list deliberately excludes solver and anti-detect tooling. If a workflow depends on defeating a bot check, the correct engineering answer is an official API or a human in the loop.
- **The wrong click is destructive and irreversible.** Submit, delete, pay and send are one action away from a read-only task. Gate them behind an allowlist, require confirmation for consequential steps, and keep a dry-run mode.
- **Observability is part of the product.** Record screenshots, action logs and traces per run; without them you cannot tell a flaky site from a broken agent, and you cannot audit what an agent did with your account.
- **Sandbox the browser.** Run agents in a container or VM with a minimal privilege set and an egress allowlist; a prompt-injected page is an untrusted input, not a trusted colleague.

## Prompts you can copy

Twelve ready-to-paste prompts for decomposing a web task, choosing selector fallbacks, retrying safely, handing control to a human, and turning a manual flow into a test case: [`docs/prompts.md`](docs/prompts.md).

## More from Serennity007

- [awesome-ai-slides](https://github.com/Serennity007/awesome-ai-slides) — AI tools for building and polishing slide decks.
- [awesome-ai-excel](https://github.com/Serennity007/awesome-ai-excel) — AI assistants for spreadsheets, formulas and data cleanup.
- [awesome-ai-job-search](https://github.com/Serennity007/awesome-ai-job-search) — resumes, ATS, JD matching and interview prep.
- [awesome-agent-interview](https://github.com/Serennity007/awesome-agent-interview) — the agent/LLM technical-interview question bank.
- [awesome-video-creation](https://github.com/Serennity007/awesome-video-creation) — AI video generation and editing.
- [awesome-mcp-servers](https://github.com/Serennity007/awesome-mcp-servers) — MCP servers worth installing.

## Contributing

One entry per pull request, with a working official link, a one-line description, and the free-tier/form labels. No ads, no affiliate links, no reposted marketing copy. Maintainers re-check every link before merging. Full rules: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## License

[MIT](LICENSE) © 2026 Serennity007

[English](README.md) · [简体中文](README.zh-CN.md)

<div align="center"><img src=".github/banner.svg" width="100%" alt="awesome-ai-browser-automation banner"></div>

# Awesome AI 浏览器自动化

一份把"让程序操作浏览器"讲清楚的地图：Web Agent、Computer Use API、云浏览器、MCP 桥接，以及用来校准它们真实水平的评测基准。

<p align="center">
  <a href="https://github.com/Serennity007/awesome-ai-browser-automation"><img src="https://img.shields.io/github/stars/Serennity007/awesome-ai-browser-automation?style=flat-square" alt="Stars"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square" alt="PRs welcome"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/updated-2026--12--12-blue?style=flat-square" alt="更新于 2026-12-12">
  <img src="https://img.shields.io/badge/entries-56-lightgrey?style=flat-square" alt="56 个条目">
  <a href="https://github.com/Serennity007/awesome-ai-browser-automation/actions/workflows/link-check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Serennity007/awesome-ai-browser-automation/link-check.yml?style=flat-square&label=link%20check" alt="link check"></a>
</p>

## 为什么是现在

以前的浏览器自动化，核心工作写选择器；现在模型能看页面、自己决定点哪里。难点随之转移：不再是"按钮怎么定位"，而是"这个登录态是谁的"、"点错了会怎样"、"怎么证明这一轮跑对了"。这份清单写给要真正落地这些决定的人——开发者、测试工程师、RPA/自动化从业者，而不是只想看 Demo 的人。

## 目录

- [这份清单的取舍](#这份清单的取舍)
- [从这里开始](#从这里开始)
- [开源框架与 Agent SDK](#开源框架与-agent-sdk)
- [商业 Web Agent 与 Computer Use API](#商业-web-agent-与-computer-use-api)
- [浏览器基础设施：云浏览器 / 会话 / 代理](#浏览器基础设施云浏览器--会话--代理)
- [测试、录制与脚本化自动化](#测试录制与脚本化自动化)
- [MCP 与 Agent 集成](#mcp-与-agent-集成)
- [评测基准、学习资料与参考实现](#评测基准学习资料与参考实现)
- [链接怎么核验](#链接怎么核验)
- [避坑与安全边界](#避坑与安全边界)
- [可直接复制的提示词](#可直接复制的提示词)
- [参与贡献](#参与贡献)
- [许可证](#许可证)

## 这份清单的取舍

同主题的 awesome 列表大多停在"logo 墙"。这里每一行都把三个决定性事实标出来：

1. **形态（Form）**——是你自己跑的库、要调用的托管服务、模型厂商的 API，还是浏览器插件？自动化框架和托管服务不能互换使用，所以本表从不把两者混在一行。
2. **免费额度（Free tier）**——`free`（开源、本地可跑）、`limited`（有免费额度或试用）、`paid`、`unknown`（官方页面没写清楚）。只给区间，不猜具体价格。
3. **它到底控制谁**——你自己已登录的浏览器、一个全新的远程浏览器，还是一整台桌面。这一个差别，直接决定它能不能碰你的生产账号。

所有条目在 2026-12-12 对照官方页面或仓库重新核验，原始 HTTP 状态码在 [`link-check.tsv`](link-check.tsv)。没有任何收费收录、赞助位或返佣链接。

## 从这里开始

| 你的需求 | 建议起点 | 为什么 |
| --- | --- | --- |
| 做一个能自动填表的 bot | [browser-use](https://github.com/browser-use/browser-use)、[Skyvern](https://github.com/Skyvern-AI/skyvern) | 都用自然语言描述任务驱动真实浏览器；Skyvern 偏视觉，browser-use 偏 Playwright 原语 |
| 给自己产品跑端到端测试 | [Playwright](https://github.com/microsoft/playwright)、[Midscene.js](https://github.com/web-infra-dev/midscene)、[Momentic](https://momentic.ai) | 脚本化测试最便宜；只在选择器反复失效的地方引入 AI 定位 |
| 跨多个站点收集信息 | [Stagehand](https://github.com/browserbase/stagehand)、[Browserbase](https://www.browserbase.com)、[Crawlee](https://github.com/apify/crawlee) | 瓶颈是结构化抽取、会话复用和规模，不是点击本身 |
| 给现有 agent 接一个浏览器 | [Playwright MCP](https://github.com/microsoft/playwright-mcp)、[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 不用换 agent 框架，工具通过 MCP 直接出现 |
| 需要人工接管的流程 | [ChatGPT Work 云浏览器](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)、[Skyvern](https://github.com/Skyvern-AI/skyvern)、[Anchor Browser](https://anchorbrowser.io) | 都会在登录或确认环节停下来等人处理，而不是无人值守硬闯 |
| 要跑几百个并发会话 | [Steel](https://steel.dev)、[Hyperbrowser](https://www.hyperbrowser.ai)、[Browserless](https://www.browserless.io) | 各档位的会话上限和计费方式写得明确 |
| 判断一个 agent 到底行不行 | [WebArena](https://github.com/web-arena-x/webarena)、[BrowserGym](https://github.com/ServiceNow/BrowserGym)、[WebVoyager](https://github.com/MinorJerry/WebVoyager) | 可复现的任务比一条演示视频可靠得多 |

## 开源框架与 Agent SDK

| 名称 | 一句话说明 | 免费额度 | 形态 |
| --- | --- | --- | --- |
| **[browser-use](https://github.com/browser-use/browser-use)** | Python 库，让 LLM 通过 Playwright 操作真实浏览器；另提供独立的云服务版本。 | free | 开源库 + 云服务 |
| **[Stagehand](https://github.com/browserbase/stagehand)** | TypeScript SDK，在 Playwright 之上提供 `act`/`extract`/`observe` 等 AI 动作，可本地跑也可跑在 Browserbase。 | free | 开源 SDK |
| **[Midscene.js](https://github.com/web-infra-dev/midscene)** | 用自然语言或截图驱动 Web 与移动端 UI，每轮执行产出可视化报告。 | free | 开源库 |
| **[Skyvern](https://github.com/Skyvern-AI/skyvern)** | 以视觉为主的工作流自动化，目标是不再依赖易碎选择器；可 Docker 自托管，也可用托管云。 | free | 开源（AGPL-3.0）+ 云 |
| **[Notte](https://github.com/nottelabs/notte)** | Web Agent 的 Python SDK 与云平台，打包了会话、抽取、代理和命令行工具。 | free | 开源 SDK + 云 |
| **[LaVague](https://github.com/lavague-ai/LaVague)** | 较早的开源 Web Agent 框架，读它仍能最快理解 agent 主循环设计；开发进度已明显放缓。 | free | 开源框架 |
| **[Agent-E](https://github.com/EmergenceAI/Agent-E)** | Emergence AI 的规划/执行型 agent，把浏览器任务拆成子任务；偏研究向代码库。 | free | 开源框架 |
| **[Nanobrowser](https://github.com/nanobrowser/nanobrowser)** | 开源 Chrome 插件，用你自己的模型 Key 在本地跑多 agent 浏览器自动化。 | free | 开源插件 |
| **[AgentQL](https://github.com/tinyfish-io/agentql)** | 查询语言加 Playwright 集成，用更稳的方式定位元素和抽取数据。 | free | 开源 SDK |
| **[Browser Harness](https://github.com/browser-use/browser-harness)** | 让 Claude Code、Codex 这类编码 agent 直接操作你自己已登录的 Chrome。 | free | 开源工具 |
| **[DrissionPage](https://github.com/g1879/DrissionPage)** | Python 库，把浏览器控制和普通 HTTP 请求合在一套 API 里；国内自动化项目用得多。 | free | 开源库 |
| **[Crawlee](https://github.com/apify/crawlee)** | Apify 的爬虫与浏览器自动化库，自带队列、存储和应对规模化的默认配置。 | free | 开源库 |
| **[OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt)** | 录制桌面或浏览器操作再回放，并提供 LLM 接口用于改写录制步骤。 | free | 开源工具 |
| **[OmniParser](https://github.com/microsoft/OmniParser)** | 微软的截图解析模型，把原始 UI 转成结构化元素，常用于给 computer use agent 做定位。 | free | 开源模型 |
| **[Self-Operating Computer](https://github.com/OthersideAI/self-operating-computer)** | 通过截图和鼠标键盘操作让模型控制桌面；代码短，适合当参考实现读。 | free | 开源工具 |
| **[Open Interpreter](https://github.com/openinterpreter/openinterpreter)** | 本地代码执行型 agent，其电脑控制模式可以用生成脚本驱动浏览器。 | free | 开源工具 |

## 商业 Web Agent 与 Computer Use API

| 名称 | 一句话说明 | 免费额度 | 形态 |
| --- | --- | --- | --- |
| **[ChatGPT Work 云浏览器](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)** | OpenAI 在 ChatGPT Work 里的远程浏览器：读页面、点击、填表，遇到登录和确认会停下等人。 | paid | 托管 agent |
| **[Anthropic computer use 工具](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool)** | 给 Claude 的截图加鼠标键盘工具集；虚拟机和每个动作的执行都由你自己负责。 | paid | 模型 API |
| **[Anthropic browser use 工具](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool)** | Claude 较新的工具集，直接作用于页面元素而不是像素，因此不需要整套桌面环境。 | paid | 模型 API |
| **[Gemini computer use](https://ai.google.dev/gemini-api/docs/computer-use)** | 谷歌的浏览器/移动端/桌面控制工具，基于截图行动；支持模型随版本变化。 | unknown | 模型 API |
| **[Amazon Nova Act](https://nova.amazon.com/act)** | AWS 的 UI 工作流自动化服务与 SDK，提供 Playground 做探索，也有托管部署路径。 | unknown | 云服务 |
| **[Claude in Chrome](https://claude.com/claude-in-chrome)** | Anthropic 的浏览器插件，读取你当前已登录的标签页，然后点击、输入、填表。 | paid | 浏览器插件 |

## 浏览器基础设施：云浏览器 / 会话 / 代理

| 名称 | 一句话说明 | 免费额度 | 形态 |
| --- | --- | --- | --- |
| **[Browserbase](https://www.browserbase.com)** | 托管浏览器会话，带实时画面、录制、隐身与代理；有免费档，之后按用量计费。 | limited | 云服务 |
| **[Steel](https://steel.dev)** | 托管浏览器 API，另有可自托管的开源版本；入门档 0 元起，含一次性额度。 | limited | 云 + 开源 |
| **[Hyperbrowser](https://www.hyperbrowser.ai)** | 云浏览器会话、沙箱和 agent API；免费账号有额度，限 1 个并发会话。 | limited | 云服务 |
| **[Browserless](https://www.browserless.io)** | 浏览器即服务，同时提供可自托管的 Docker 版本；免费档含每月固定 unit 额度。 | limited | 云 + 开源 |
| **[Airtop](https://www.airtop.ai)** | 给 agent 用的云浏览器加 agent 构建器；免费档写明含额度和 3 个并发会话。 | limited | 云服务 |
| **[Anchor Browser](https://anchorbrowser.io)** | 面向大批量确定性任务的托管浏览器环境；其定价页未见免费档。 | unknown | 云服务 |
| **[Lightpanda](https://github.com/lightpanda-io/browser)** | 为自动化场景重写的无头浏览器，不追求像素级兼容，内存占用低，AGPL-3.0。 | free | 开源浏览器 |

## 测试、录制与脚本化自动化

| 名称 | 一句话说明 | 免费额度 | 形态 |
| --- | --- | --- | --- |
| **[Playwright](https://github.com/microsoft/playwright)** | 跨浏览器自动化与测试库，带 trace、codegen 和多语言绑定。 | free | 开源框架 |
| **[Puppeteer](https://github.com/puppeteer/puppeteer)** | 面向 Chrome 的 Node 库，可直接使用 DevTools 协议，生态非常大。 | free | 开源库 |
| **[Selenium](https://github.com/SeleniumHQ/selenium)** | 资历最老的 WebDriver 标准与 Grid，多语言官方绑定齐全。 | free | 开源框架 |
| **[Cypress](https://github.com/cypress-io/cypress)** | 对 JavaScript 团队友好的端到端测试运行器，支持时间旅行调试和可视化运行器。 | free | 开源框架 |
| **[SeleniumBase](https://github.com/seleniumbase/SeleniumBase)** | 基于 Selenium 与 Playwright 的 Python 框架，自带测试运行器、录制器和断言辅助。 | free | 开源框架 |
| **[mabl](https://www.mabl.com)** | 商业低代码测试平台，主打 agent 化的用例维护，按 credit 计费；提供试用而非免费档。 | limited | 云服务 |
| **[Momentic](https://momentic.ai)** | AI 原生的端到端测试，支持自然语言定位与自动修复；免费档每月含一定用量额度。 | limited | 云服务 |

## MCP 与 Agent 集成

| 名称 | 一句话说明 | 免费额度 | 形态 |
| --- | --- | --- | --- |
| **[Playwright MCP](https://github.com/microsoft/playwright-mcp)** | 微软的 MCP 服务器，主要基于可访问性快照把 Playwright 的浏览能力暴露给 MCP 客户端。 | free | 开源 MCP 服务 |
| **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** | 谷歌的 MCP 服务器，把性能 trace、控制台、网络和页面控制交给 agent。 | free | 开源 MCP 服务 |
| **[Browser MCP](https://github.com/BrowserMCP/mcp)** | 通过浏览器插件驱动你现有的浏览器，让原来的登录态留在原地。 | free | 开源 MCP 服务 |
| **[browser-use MCP](https://docs.browser-use.com/open-source/mcp)** | browser-use 内置的 MCP 模式，任何 MCP 客户端都能把浏览器任务交给它。 | free | 开源 + 文档 |
| **[Hyperbrowser MCP](https://github.com/hyperbrowserai/mcp)** | 封装 Hyperbrowser 会话与抽取接口的 MCP 服务器。 | free | 开源 MCP 服务 |
| **[Skyvern MCP](https://www.skyvern.com/docs/developers/getting-started/mcp)** | Skyvern 的 MCP 集成，可在 agent 客户端里触发托管浏览器流程。 | free | 开源 + 文档 |
| **[WebMCP](https://github.com/webmachinelearning/webmcp)** | 正在推进的浏览器标准，让网站把工具直接暴露给 agent；含规范与参考实现。 | free | 标准 / 开源 |
| **[Browserbase Skills](https://github.com/browserbase/skills)** | Browserbase 官方的 agent skills 集合，供编码 agent 访问网页。 | free | 开源 skills |

## 评测基准、学习资料与参考实现

| 名称 | 一句话说明 | 免费额度 | 形态 |
| --- | --- | --- | --- |
| **[WebVoyager](https://github.com/MinorJerry/WebVoyager)** | 在真实网站上跑的端到端 Web Agent 基准，围绕多模态浏览方案搭建。 | free | 评测基准 |
| **[WebArena](https://github.com/web-arena-x/webarena)** | 可自托管的真实感 Web 环境，用于可复现地评测 agent。 | free | 评测基准 |
| **[VisualWebArena](https://github.com/web-arena-x/visualwebarena)** | WebArena 的视觉版本，任务基于图像，只允许看截图的 agent 参与评分。 | free | 评测基准 |
| **[OSWorld](https://github.com/xlang-ai/OSWorld)** | 跨真实应用和操作系统的桌面 computer use 基准。 | free | 评测基准 |
| **[BrowserGym](https://github.com/ServiceNow/BrowserGym)** | Gym 风格的统一环境，把多个 Web Agent 基准收拢到同一套动作与观测空间。 | free | 评测框架 |
| **[WebLINX](https://github.com/McGill-NLP/weblinx)** | 面向对话式网页导航的数据集与基准，包含真人演示数据。 | free | 数据集 |
| **[Mind2Web](https://github.com/OSU-NLP-Group/Mind2Web)** | 面向通用 Web Agent 的大规模数据集，任务覆盖大量真实网站。 | free | 数据集 |
| **[WorkArena](https://github.com/ServiceNow/WorkArena)** | ServiceNow 的基准，覆盖企业级 Web 应用里的常见知识工作任务。 | free | 评测基准 |
| **[TheAgentCompany](https://github.com/TheAgentCompany/TheAgentCompany)** | 模拟公司环境，用接近真实的软件工作来评测 agent。 | free | 评测基准 |
| **[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)** | Anthropic 的 agent 模式工程指南，也讲清楚了什么情况下不该上 agent。 | free | 指南 |
| **[Claude Quickstarts](https://github.com/anthropics/claude-quickstarts)** | Anthropic 官方参考实现，包含一个可在本地用 Docker 跑起来的 computer use demo。 | free | 参考代码 |
| **[computer-use-preview](https://github.com/google-gemini/computer-use-preview)** | 谷歌为 Gemini computer use 工具提供的参考实现与示例。 | free | 参考代码 |

## 链接怎么核验

中英文两个 README 里的每个链接都在 **2026-12-12** 实际请求过一次，HTTP 状态记录在 [`link-check.tsv`](link-check.tsv)（字段：`url`、`http_code`、`method`、`checked_at`）。

- GitHub 项目先用 `gh api repos/<owner>/<repo>` 确认存在、是否归档、许可证，再用 HTTPS 请求页面本身。
- 其他链接用 `curl -sS -L -o /dev/null -w "%{http_code}"` 检查。
- 少数站点对命令行客户端返回 `403` 但浏览器能正常打开，这类行只会在浏览器式抓取确实成功时标记 `web_fetch-ok`。

局限也说清楚：`200` 只证明这个页面今天还在，不证明产品好用、还在维护、或足够安全。Star 数每天都在变，所以本清单不用它排序。已废弃的产品直接删掉，而不是留一句含糊的"已归档"；某一行消失，通常意味着链接失效或产品已不存在。

本清单没有任何付费收录，也没有返利、追踪或推荐链接，厂商买不到一行位置。

- **本页会自检。** [`link-check`](.github/workflows/link-check.yml) GitHub Action 每周一和 README 变更时重新请求所有链接；变红说明有链接失效、等待修复。

## 避坑与安全边界

- **登录态就是真正的权限边界。** agent 能操作你已登录的浏览器，就等于继承了那个账号的全部权限。优先用带独立会话的远程浏览器（Browserbase、Steel、Hyperbrowser），或用受限的测试账号，不要用个人主账号。
- **凭据不应该进模型上下文。** 通过安全登录表单或密码库传递，并核对厂商"模型看不到密码"的说法是否成立。如果某个工具让你把密码贴进 prompt，它就不适合上生产。
- **目标站的条款优先于技术可行性。** 动手前看 `robots.txt` 和服务条款；"技术能做到"不等于"允许做"。自己限速、标明流量来源，遇到站点拦截 agent 就停下，而不是绕过去。
- **验证码和反爬是停止信号，不是待解谜题。** 本清单刻意不收录打码和反检测工具。如果一条流程依赖绕过人机校验，正确的工程答案是走官方 API，或者加入人工环节。
- **点错一次就是不可逆的破坏。** 提交、删除、付款、发送，离只读任务只有一步。把这些动作放进白名单、对关键步骤要求确认，并保留 dry-run 模式。
- **可观测性是产品的一部分。** 每轮执行都要留截图、动作日志和 trace；没有这些，你分不清是站点抖动还是 agent 坏了，也无法审计 agent 用你的账号做了什么。
- **把浏览器关进沙箱。** 用容器或虚拟机、最小权限和出网白名单来跑 agent；被提示注入污染的页面是不可信输入，不是可信同事。

## 可直接复制的提示词

12 条拿来就能用的提示词，覆盖任务拆解、选择器回退、安全重试、人工接管、把手工流程写成测试用例等场景：[`docs/prompts.md`](docs/prompts.md)。

## 同一作者的其他清单

- [awesome-ai-slides](https://github.com/Serennity007/awesome-ai-slides) — AI 做 PPT 与演示文稿的工具、模板与提示词。
- [awesome-ai-excel](https://github.com/Serennity007/awesome-ai-excel) — AI 表格、公式与数据清洗工具。
- [awesome-ai-job-search](https://github.com/Serennity007/awesome-ai-job-search) — 简历、ATS、JD 匹配与面试准备。
- [awesome-agent-interview](https://github.com/Serennity007/awesome-agent-interview) — Agent / LLM 技术面试题库。
- [awesome-video-creation](https://github.com/Serennity007/awesome-video-creation) — AI 视频生成与剪辑。
- [awesome-mcp-servers](https://github.com/Serennity007/awesome-mcp-servers) — 值得安装的 MCP servers。

## 参与贡献

一个 PR 只提一个条目，附可用的官方链接、一句话说明，以及免费额度和形态两个标签。不收广告、不收返利链接、不转发厂商软文。维护者在合并前会重新核验链接。完整规则见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## 许可证

[MIT](LICENSE) © 2026 Serennity007

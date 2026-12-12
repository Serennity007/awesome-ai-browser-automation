# 可直接复制的浏览器 Agent 提示词

12 条原创模板，用来把一件模糊的"帮我把这事在网页上办了"变成 agent 能执行、你能验收的任务。

使用方法：把 `{}` 里的内容替换成你自己的信息。这些模板假设 agent 能访问一个浏览器（browser-use、Stagehand、Playwright MCP、computer use 类接口都可以），重点是约束和验收条件，而不是某个框架的 API。

---

## 1. 把一句需求拆成可执行步骤

**场景**：你只有一个模糊目标（"把报价单填好提交"），直接丢给 agent 会得到随机游走。

**中文 Prompt**

```
目标：{用一句话说清最终产出，例如"在供应商门户提交 3 个 SKU 的询价单"}。

按下面的格式先给出计划，不要操作浏览器：
1. 起点：从哪个 URL 开始，是否需要登录。
2. 步骤：每一步只做一件事，写清"在哪个页面、看到什么、做什么"。
3. 判断点：哪些位置需要读取页面内容才能决定下一步。
4. 结束条件：怎样算成功（具体到页面上能看到什么）。
5. 不可逆动作：计划里哪些步骤会提交、删除、付款或发送，单独列出来。

计划列完就停下等我确认，确认前不要点击任何按钮。
```

**English Prompt**

```
Goal: {state the final deliverable in one sentence, e.g. "submit a quote for 3 SKUs on the supplier portal"}.

Before touching the browser, produce a plan in this shape:
1. Starting point: which URL, and whether sign-in is needed.
2. Steps: one action per step, written as "on page X, seeing Y, do Z".
3. Decision points: where the agent must read the page to choose the next step.
4. Done condition: what must be visible on screen for the task to count as complete.
5. Irreversible actions: list separately every step that submits, deletes, pays or sends.

Stop after the plan and wait for my approval. Do not click anything yet.
```

**使用说明**：先要计划、再执行，是把 agent 从"演示"变成"可交付"最有效的一步。计划里第 5 项最关键——很多事故不是选错元素，而是没意识到某一步是提交。

---

## 2. 选择器回退链

**场景**：页面改版一次，靠单个 CSS 选择器的脚本就全线报错。

**中文 Prompt**

```
定位元素时按以下优先级依次尝试，命中即停：
1. 可访问性名称 + 角色（例如 role=button，name="提交订单"）。
2. 可见文本（精确匹配优先，其次包含匹配）。
3. data-testid / aria-label 等稳定属性。
4. 结构选择器（CSS/XPath），仅作为最后手段。

对每一个你打算点击的元素，报告：用了哪一级、命中了几个候选。
如果第 1-3 级全部失败，不要猜，停下来把当前页面的可交互元素清单给我，并说明你卡在哪一步。
```

**English Prompt**

```
Resolve elements in this order and stop at the first hit:
1. Accessibility role + name (e.g. role=button, name="Submit order").
2. Visible text (exact match first, then substring).
3. Stable attributes such as data-testid or aria-label.
4. Structural selectors (CSS/XPath) as a last resort only.

For every element you intend to click, report which level matched and how many candidates it hit.
If levels 1-3 all fail, do not guess: stop, dump the list of interactive elements on the page, and tell me where you are stuck.
```

**使用说明**：回退链的价值不在"多一层保险"，而在于让失败可解释。要求 agent 报告命中级数和候选数，能立刻区分"元素真没了"和"选择器写宽了"。

---

## 3. 失败重试与幂等

**场景**：网络抖动、页面加载慢、点了没反应——不加约束的重试会把表单重复提交。

**中文 Prompt**

```
执行每一步时：
- 等待条件用"目标状态出现"而不是固定 sleep，最多等 {15} 秒。
- 失败后最多重试 {2} 次，每次重试前先重新读取页面状态，确认上一步到底成功没有。
- 写操作（提交/保存/发送）重试前必须幂等检查：先确认页面上是否已经出现成功标志，如已存在就跳过该步并在报告里标注 "already-done"。
- 连续两次在同一位置失败，停止整个任务，输出：当前 URL、截图描述、最近 3 个动作、你认为的失败原因（页面变了 / 权限不足 / 网络 / 未知）。
```

**English Prompt**

```
For each step:
- Wait for a target state to appear rather than sleeping; timeout {15}s.
- Retry at most {2} times, and before each retry re-read the page to check whether the previous attempt actually succeeded.
- Before retrying any write action (submit/save/send), check for idempotency: if the success marker is already visible, skip the step and mark it "already-done" in the report.
- If the same step fails twice, stop the whole task and report: current URL, what the page shows, the last 3 actions, and your best guess at the cause (page changed / permission / network / unknown).
```

**使用说明**：把"幂等"写进 prompt，是对付重复下单、重复提工单这类事故最便宜的办法。重试不是问题，盲目重试才是。

---

## 4. 人工接管检查点

**场景**：验证码、二次验证、需要业务判断的分支，全自动跑不通也不该跑通。

**中文 Prompt**

```
遇到以下任一情况，立刻暂停并把控制权交回给我，不要尝试自行解决：
- 出现验证码、人机校验、短信/邮箱验证码。
- 需要输入密码、支付信息或签署条款。
- 页面出现你没见过的弹窗或分支，且无法从任务目标推断该选哪个。
- 即将执行不可逆动作（提交、删除、付款、发送）。

暂停时输出：卡在哪一步、屏幕上有什么、需要我做什么、以及恢复执行时你希望看到什么状态。恢复后从当前步骤继续，不要从头重跑。
```

**English Prompt**

```
Pause immediately and hand control back to me — do not try to work around it — when any of these occur:
- A CAPTCHA, bot check, or SMS/email verification code appears.
- A password, payment detail, or terms acceptance is required.
- An unfamiliar dialog or branch appears that the task goal does not resolve.
- An irreversible action (submit, delete, pay, send) is about to happen.

When pausing, report: which step, what is on screen, what you need from me, and what state you expect to see when resuming. After I resume, continue from the current step — do not restart from the beginning.
```

**使用说明**：人工接管不是失败，是设计。把触发条件写死在 prompt 里，比事后在代码里加 if 更不容易漏。

---

## 5. 登录态与凭据边界

**场景**：agent 要处理一个有账号的站点，你得决定它能看到什么。

**中文 Prompt**

```
登录约束：
- 我不会把账号密码发给你，也不要向我索要。需要登录时，把登录页准备好并暂停，由我自己输入，输入完成后你再继续。
- 只使用专供自动化的测试账号 {账号标识}，不要切换到其他账号，也不要尝试复用其他站点的登录态。
- 登录后先确认当前登录的是哪个账号，并把账号标识写进日志；如果不是 {账号标识}，立即停止。
- 全程不要读取、记录或输出：密码、Cookie 值、Token、支付信息、身份证件号。截图前先检查页面上是否有这类信息，有就先遮蔽或改为区域截图。
- 任务结束后不要主动登出（避免影响后续会话），但要在报告里说明当前会话仍是登录状态。
```

**English Prompt**

```
Sign-in constraints:
- I will not send you credentials and you must not ask for them. When sign-in is needed, open the login page and pause; I will type it myself, then you continue.
- Use only the automation test account {account id}; do not switch accounts and do not reuse sessions from other sites.
- After signing in, verify which account you are on and log the account id. If it is not {account id}, stop immediately.
- Never read, log or output passwords, cookie values, tokens, payment details, or ID numbers. Before taking a screenshot, check for such data and mask it or capture only the relevant region.
- Do not sign out at the end (to avoid breaking the next run), but state in the report that the session is still authenticated.
```

**使用说明**：这一段建议原样放进 system prompt，而不是每次临时加。凭据进模型上下文是最常见也最难事后补救的泄露路径。

---

## 6. 把手工流程写成测试用例

**场景**：业务同事给了一段"我们平时这么操作"的口述流程，要变成可回归的测试。

**中文 Prompt**

```
下面是一段手工操作流程：{粘贴描述}。
请把它转成一个端到端测试用例，结构如下：

用例名：
前置条件：账号、数据、起始页面
步骤：
  1. 动作（具体到元素和输入值）
  2. 期望结果（可断言的具体内容：URL、可见文本、元素状态、接口返回）
清理：测试产生的数据如何删除

要求：
- 每一步只断言一个可观察结果，不要写"页面正常"这种无法判定的期望。
- 不确定的地方标注 TODO 并列出来问我，不要自行补全业务规则。
- 最后判断这个用例是否适合做自动化：如果它依赖人工判断或外部不稳定系统，直接说明并建议保留为手工用例。
```

**English Prompt**

```
Here is a manual procedure: {paste the description}.
Convert it into an end-to-end test case with this structure:

Case name:
Preconditions: account, data, starting page
Steps:
  1. Action (specific element and input value)
  2. Expected result (something assertable: URL, visible text, element state, API response)
Cleanup: how to remove the data the test created

Requirements:
- Each step asserts exactly one observable result. Never write unjudgeable expectations like "the page works".
- Mark anything uncertain as TODO and ask me instead of inventing business rules.
- Finally, say whether this case is a good automation candidate. If it depends on human judgement or a flaky external system, say so and recommend keeping it manual.
```

**使用说明**：从口述到测试用例，最大的损失发生在"期望结果"这一步——很多人写成"页面正常"。强制要求可断言，用例才有回归价值。

---

## 7. 数据抽取要带 schema 和证据

**场景**：让 agent 从页面抓数据，结果它开始编。

**中文 Prompt**

```
从 {目标站点/页面} 抽取以下字段，输出严格符合这个 schema 的 JSON：
{ "字段名": "类型与示例" }

规则：
- 每个字段必须能指向页面上的具体位置（文本片段或元素），在 JSON 之外附一份 evidence，写清每个值来自哪里。
- 页面上找不到的字段填 null，不要猜测、不要用常识补全、不要跨页面推断。
- 数字保留页面原始格式，不要自行换算单位或四舍五入。
- 如果页面结构与预期不符（例如出现了登录墙、错误页、空列表），停止抽取并说明，而不是返回空结果。
```

**English Prompt**

```
Extract the following fields from {site/page} and output JSON that strictly matches this schema:
{ "field": "type and example" }

Rules:
- Every value must be traceable to a specific place on the page (text snippet or element); attach an evidence map outside the JSON.
- Use null for fields that are not on the page. Do not guess, do not fill in from general knowledge, do not infer across pages.
- Keep numbers in the page's original format; do not convert units or round.
- If the page does not match expectations (login wall, error page, empty list), stop and say so instead of returning empty results.
```

**使用说明**："附证据"这一条能显著降低幻觉率，因为它把校验成本从"逐条核对"变成"抽查"。空结果和错误页一定要区分开。

---

## 8. 破坏性动作白名单

**场景**：只读任务里混进了一个"删除"按钮，agent 手滑点掉。

**中文 Prompt**

```
在本次任务中，你只能执行这些动作：{读取、翻页、填写表单、点击"下一步"}。

以下动作一律禁止，即使页面上有、即使看起来是完成任务所必需：
- 删除、归档、退订、取消。
- 提交、发布、发送、支付、下单。
- 修改账号设置、权限、密码、绑定信息。
- 批量操作（一次影响多条记录的动作）。

如果完成目标必须执行上述动作，停下来告诉我：你需要执行什么、影响哪些数据、为什么必要。由我决定是否手动执行。
```

**English Prompt**

```
During this task you may only do: {read, paginate, fill forms, click "Next"}.

The following are forbidden even if present on the page or seemingly required:
- Delete, archive, unsubscribe, cancel.
- Submit, publish, send, pay, place order.
- Change account settings, permissions, passwords, or linked details.
- Bulk operations (anything affecting multiple records at once).

If the goal genuinely requires a forbidden action, stop and tell me what you need to do, what data it affects, and why it is necessary. I will decide whether to do it manually.
```

**使用说明**：白名单比黑名单可靠，因为 agent 会碰到你没列出来的按钮。把"必须做怎么办"的升级路径写清楚，它就不会自己找变通方案。

---

## 9. 目标站合规预检

**场景**：接到一个自动化需求，先判断能不能做，而不是先写代码。

**中文 Prompt**

```
在动手自动化 {目标站点} 之前，帮我做一次合规预检，输出结论即可：
1. robots.txt 是否禁止相关路径？把相关规则原文贴出来。
2. 服务条款里是否有关于自动化访问、爬取、脚本操作的条款？贴原文并给出来源链接。
3. 站点是否提供官方 API 或数据导出？如果有，优先走官方接口。
4. 这项操作是否涉及账号共享、绕过权限、代替他人操作？
5. 结论：可以做 / 需要书面许可 / 不建议做，并说明理由。

不确定的地方写"无法判断"，不要给一个看起来笃定的结论。
```

**English Prompt**

```
Before automating {site}, run a compliance pre-check and give me conclusions only:
1. Does robots.txt disallow the relevant paths? Quote the rules.
2. Do the terms of service address automated access, scraping, or scripted actions? Quote the clause and link the source.
3. Does the site offer an official API or data export? If so, use it instead.
4. Does the operation involve account sharing, privilege bypass, or acting on someone else's behalf?
5. Verdict: proceed / needs written permission / do not do it, with the reason.

Where you are unsure, write "cannot determine" rather than giving a confident answer.
```

**使用说明**：预检放最前面能省掉最多返工。允许"无法判断"很重要——逼模型给确定答案，只会得到自信的胡说。

---

## 10. 执行日志与可审计性

**场景**：跑完一轮，你要向同事或审计解释"它到底做了什么"。

**中文 Prompt**

```
每执行一个动作，追加一条结构化日志，字段固定：
- 时间戳
- 步骤编号与意图（这一动作想达成什么）
- 动作类型（navigate/click/type/scroll/wait/read）
- 目标（元素的可访问性名称或文本，不用选择器）
- 结果（success / failed / skipped）与观察到的事实（是否出现预期文本、URL 是否变化）
- 截图或页面摘要的引用

任务结束时输出汇总：总共几步、失败和跳过各几步、有没有重试过、当前页面停在哪个状态、哪些步骤是我需要人工复核的。
日志不要包含任何密码、Token 或个人信息。
```

**English Prompt**

```
Append a structured log entry for every action, with fixed fields:
- Timestamp
- Step number and intent (what this action is meant to achieve)
- Action type (navigate/click/type/scroll/wait/read)
- Target (accessible name or text of the element — not a selector)
- Result (success / failed / skipped) plus the observed fact (expected text appeared? URL changed?)
- Reference to a screenshot or page summary

At the end, summarise: total steps, how many failed or were skipped, whether anything was retried, what state the page is in, and which steps I should review manually.
Never include passwords, tokens, or personal data in the log.
```

**使用说明**：字段固定的日志才能被程序统计，也才能事后追责。用"元素的可访问性名称"而不是选择器记录目标，日志在页面改版后仍然读得懂。

---

## 11. 被拦截时的降级路径

**场景**：站点返回 403、弹验证、或直接拒绝你的流量。任务是"优雅地失败"，不是"想办法进去"。

**中文 Prompt**

```
如果目标页面出现以下情况，按对应方式处理，不要尝试绕过：
- 403 / 429 / 人机校验页：停止该页面操作，记录状态码和页面标题，把该 URL 标记为 blocked。
- 重定向到登录页：说明登录态已失效，暂停等待人工重新登录，不要尝试猜测账号。
- 内容与预期结构不符（变成了错误页或空壳页）：标记为 structure-mismatch，继续下一个目标，不要对同一 URL 反复重试。

所有被拦截的目标在最终报告里单独列一节：URL、现象、状态码、建议（改用官方 API / 降低频率 / 换时段 / 放弃该来源）。不要更换 IP、代理或 UA 来规避拦截。
```

**English Prompt**

```
If the target page shows any of the following, handle it as described — do not attempt a workaround:
- 403 / 429 / bot-check page: stop on that page, record the status code and title, mark the URL as blocked.
- Redirect to a login page: report that the session expired, pause for a human to sign in again, and do not guess at credentials.
- Content that does not match the expected structure (error page, empty shell): mark it structure-mismatch, move to the next target, and do not retry the same URL repeatedly.

List every blocked target in its own section of the final report: URL, symptom, status code, and a recommendation (official API / lower rate / different time window / drop the source). Never rotate IPs, proxies or user agents to evade the block.
```

**使用说明**：这条模板的用途是把"遵守边界"变成 agent 的默认行为。工程上的正确降级通常是降低频率、换数据源，或者干脆放弃。

---

## 12. 给 agent 建一个小而稳的评测集

**场景**：你想换模型、换框架、改 prompt，得先有办法知道自己退步了没有。

**中文 Prompt**

```
帮我把 {业务流程} 做成一个包含 {10} 条任务的评测集，格式为 JSON 数组，每条：
{
  "id": "唯一标识",
  "task": "给 agent 的自然语言任务",
  "start_url": "起始页",
  "preconditions": "账号与数据要求",
  "success_check": "人工可判定的成功标准（页面上能看到什么）",
  "difficulty": "easy | medium | hard",
  "tags": ["表单", "跨页", "需要登录"]
}

要求：
- 覆盖不同难度，easy 占约 30%，hard 占约 30%。
- 每条任务都有唯一正确答案，不存在多种合理走法导致评分歧义。
- 不要用会随时间变化的数据（今天的热搜、实时价格）。
- 单独列出这批评测跑起来需要准备的环境和数据。
```

**English Prompt**

```
Turn {business process} into an evaluation set of {10} tasks as a JSON array. Each item:
{
  "id": "unique id",
  "task": "the natural-language task given to the agent",
  "start_url": "starting page",
  "preconditions": "account and data requirements",
  "success_check": "a human-decidable success criterion (what must be visible on the page)",
  "difficulty": "easy | medium | hard",
  "tags": ["form", "cross-page", "requires-login"]
}

Requirements:
- Cover a spread of difficulty; roughly 30% easy and 30% hard.
- Every task has one unambiguous correct outcome, so scoring cannot be argued about.
- Do not use data that changes over time (today's trending topics, live prices).
- List separately the environment and data needed to run this set.
```

**使用说明**：评测集不用大，10 条能跑就行；难的是"成功标准唯一"和"数据不随时间漂移"。有了它，换模型或改 prompt 才有依据，而不是只看最近一次演示。

# Contributing

Thanks for helping keep this list accurate. Every entry is re-checked before merge, so an unreachable link will be closed rather than fixed silently.

## Adding a new entry

1. Open a pull request that adds **one** entry. Bundled PRs are hard to verify and slow to review.
2. Use the existing table format, in both `README.md` and `README.zh-CN.md`:
   - **Name** — linked to the official site or repository (GitHub for open-source projects).
   - **What it does** — one sentence, English at most 30 words, no marketing adjectives.
   - **Free tier** — exactly one of `free`, `limited`, `paid`, `unknown`. `free` means the core capability is open source or genuinely no-cost; `limited` means credits, a trial, or a capped plan; use `unknown` when the vendor does not state it. Never write a specific price.
   - **Form** — what you get: OSS library/framework, cloud service, model API, browser extension, MCP server, benchmark, dataset, reference code.
3. If the project is open source, add the `OSS` marker and keep the repository link as the primary link.
4. Place the entry in exactly one section. Do not duplicate a project across categories.

## Requirements

- **The link must work.** Check it yourself, including from a clean browser session. A `404`, a parked domain, or a login wall is a rejection.
- **It must be real and relevant.** AI browser automation, web agents, computer use, the browser infrastructure and MCP tooling around them, or benchmarks for evaluating them. Generic RPA, scraping proxies, and SEO tools are out of scope.
- **Official sources only.** Describe capabilities from the vendor page or repository README, not from a blog summary or a review site.
- **No ads, no affiliate links, no referral parameters.** Sponsored placements are not sold here. PRs containing `?ref=`, `?aff=`, `utm_*` or similar tracking parameters will be closed.
- **No grey-area tooling.** CAPTCHA solvers, anti-detection/stealth evasion products, credential stuffing, ticket-grabbing, fake-order or traffic-fraud tools are rejected. Detection avoidance may be discussed as a risk in the safety section, but never listed as a tool.

## Review

A maintainer will:

1. Fetch the link and record the HTTP status.
2. Cross-check the description against the official source.
3. Confirm the free-tier and form labels.
4. Merge, or ask for a specific change.

Expect a decision within a few days. If an entry becomes unavailable later, it is removed at the next link-check pass; you are welcome to send a PR that replaces it with a working alternative.

## Language

English and Chinese versions must stay in sync. If you can only write one, write the English version and note that the Chinese translation is needed; a maintainer will handle it.

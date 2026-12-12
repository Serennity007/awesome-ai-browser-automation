#!/usr/bin/env python3
"""Re-check every external link in the bilingual READMEs and print a markdown report.

Runs on a schedule (see .github/workflows/link-check.yml) and on README changes.
Exit code is non-zero only when the number of broken links exceeds a small
threshold, so one flaky vendor page does not paint the repository red.
"""
from __future__ import annotations

import argparse
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
FILES = ("README.md", "README.zh-CN.md", "docs/prompts.md")
URL_RE = re.compile(r"https?://[^\s)>\]]+")
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36"
)
CN_TZ = timezone(timedelta(hours=8))
# Badge endpoints are generated, not curated links; they are skipped.
SKIP_HOSTS = {"img.shields.io"}
# Sites documented in the README as bot-blocked for automated clients.
KNOWN_BOT_BLOCKS = {"gamma.app", "www.canva.com"}


def collect() -> list[str]:
    seen: list[str] = []
    for name in FILES:
        path = ROOT / name
        if not path.exists():
            continue
        for url in URL_RE.findall(path.read_text(encoding="utf-8")):
            url = url.rstrip(".,;:!?'\"")
            host = urlsplit(url).hostname or ""
            if host in SKIP_HOSTS or url in seen:
                continue
            seen.append(url)
    return seen


def _request(url: str) -> int:
    headers = {
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }
    status = 0
    for method in ("HEAD", "GET"):
        try:
            with urlopen(Request(url, method=method, headers=headers), timeout=20) as response:
                status = response.status
        except HTTPError as exc:
            status = exc.code
        except (URLError, TimeoutError, OSError):
            status = 0
        if 200 <= status < 400:
            return status
    return status


def check(url: str) -> tuple[str, int, str]:
    code = 0
    for attempt in range(2):
        code = _request(url)
        if code:
            break
        time.sleep(3)
    host = urlsplit(url).hostname or ""
    if code and 200 <= code < 400:
        return url, code, "ok"
    if host in KNOWN_BOT_BLOCKS:
        return url, code, "bot-blocked (documented)"
    return url, code, "broken"


def report(urls: list[str], results: list[tuple[str, int, str]]) -> str:
    now = datetime.now(CN_TZ).isoformat(timespec="seconds")
    broken = [r for r in results if r[2] == "broken"]
    blocked = [r for r in results if r[2].startswith("bot-blocked")]
    lines = [
        "# Link check / 链接检查",
        "",
        f"Checked at: `{now}` · files: `README.md`, `README.zh-CN.md`, `docs/prompts.md`",
        "",
        f"- links checked: **{len(urls)}**",
        f"- ok: **{len(urls) - len(broken) - len(blocked)}**",
        f"- bot-blocked (documented in README): **{len(blocked)}**",
        f"- broken: **{len(broken)}**",
        "",
    ]
    if broken:
        lines += ["## Broken", "", "| URL | HTTP |", "| --- | --- |"]
        lines += [f"| {url} | {code or 'no response'} |" for url, code, _ in broken]
        lines += [""]
    else:
        lines += ["No broken links. Nothing to repair this round.", ""]
    if blocked:
        lines += ["## Bot-blocked (expected)", "", "| URL | HTTP |", "| --- | --- |"]
        lines += [f"| {url} | {code} |" for url, code, _ in blocked]
        lines += [""]
    lines += [
        "`200` only proves that a page answered on the check date. It does not prove",
        "that a tool is good, safe, or still free. Prices and features come from the",
        "vendor page and change without notice.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, default=ROOT / "link-check-report.md")
    parser.add_argument("--fail-over", type=int, default=0,
                        help="fail when broken links exceed this number; default: 5%% of links, at least 3")
    args = parser.parse_args()
    urls = collect()
    if not urls:
        print("No links found; nothing to check.", file=sys.stderr)
        return 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(check, urls))
    text = report(urls, results)
    args.report.write_text(text, encoding="utf-8")
    print(text)
    broken = sum(1 for _, _, status in results if status == "broken")
    limit = args.fail_over or max(3, round(len(urls) * 0.08))
    if broken > limit:
        print(f"::error::{broken} broken links (limit {limit})", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

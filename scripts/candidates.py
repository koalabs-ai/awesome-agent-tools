#!/usr/bin/env python3
"""Propose projects for the list from the public BotMarket API. It prints them; a person decides and writes the line.

Rule: the 100 most used or most starred records of each kind in BotMarket, with an open licence, whose own GitHub
repository has 1,000 stars or more, is not archived and changed in the last 90 days. One line per repository, and
only the ones the list does not have. Names and addresses are facts; the description is never copied.

    GITHUB_TOKEN=... python3 scripts/candidates.py
"""

from __future__ import annotations

import re
import sys
import time
from datetime import datetime, timedelta, timezone
from typing import Any

from common import get_json, github_facts, key, load

API = "https://botmarket.bot/v1/"
# Frameworks have no star order in the API, so all of them are read.
ASK = {
    "MCP servers": ["mcps?open_source=yes&sort=popular&limit=100",
                    "mcps?open_source=yes&first_party=true&sort=popular&limit=100"],
    "Skills": ["skills?open_source=yes&sort=popular&limit=100"],
    "Coding agents and CLIs": ["clis?open_source=yes&sort=stars&limit=100"],
    "Editor extensions": ["extensions?open_source=yes&limit=100"],
    "Frameworks": [f"frameworks?open_source=yes&limit=100&offset={n}" for n in range(0, 700, 100)],
}
STARS, QUIET = 1_000, timedelta(days=90)
_REPO = re.compile(r"https?://github\.com/([A-Za-z0-9-]+/[A-Za-z0-9._-]+)")


def repo_of(record: dict[str, Any]) -> str | None:
    for field in ("github_url", "repo_url", "repository", "url", "homepage"):
        if found := _REPO.match(str(record.get(field) or "")):
            return "https://github.com/" + re.sub(r"\.git$", "", found[1])
    return None


def passes(facts: dict[str, Any] | None, now: datetime) -> bool:
    return bool(facts and not facts["isArchived"] and not facts["isFork"] and facts["stargazerCount"] >= STARS
                and (facts.get("licenseInfo") or {}).get("spdxId") not in (None, "NOASSERTION")
                and now - datetime.fromisoformat(facts["pushedAt"].replace("Z", "+00:00")) <= QUIET)


def main() -> int:
    held = {key(e["url"]) for e in load()["entries"]}
    now = datetime.now(timezone.utc)
    for kind, asks in ASK.items():
        urls: dict[str, str] = {}
        for ask in asks:
            for record in get_json(API + ask):
                if (url := repo_of(record)) and key(url) not in held:
                    urls.setdefault(key(url), url)
            time.sleep(0.3)
        facts = github_facts(list(urls.values()))
        good = {key(f["url"]): f for f in facts.values() if passes(f, now) and key(f["url"]) not in held}
        held |= set(good)
        print(f"\n{kind}: {len(good)}")
        for f in sorted(good.values(), key=lambda f: -f["stargazerCount"]):
            print(f"  {f['stargazerCount']:>7,}  {f['licenseInfo']['spdxId']:<14} {f['url']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

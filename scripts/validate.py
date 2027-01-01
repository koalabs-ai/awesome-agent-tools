#!/usr/bin/env python3
"""Check data/list.json against the rules in CONTRIBUTING.md.

    python3 scripts/validate.py            the file itself, no network
    python3 scripts/validate.py --online   also each repository at GitHub (needs GITHUB_TOKEN)
"""

from __future__ import annotations

import re
import sys
from datetime import datetime, timedelta, timezone
from typing import Any

from common import REPO, github_facts, key, load

FIELDS = {"name", "url", "section", "description"}
MAX_TEXT = 120
MIN_AGE, MAX_QUIET = timedelta(days=30), timedelta(days=180)
PRAISE = re.compile(r"\b(best|amazing|awesome|ultimate|revolutionary|blazing|powerful|cutting-edge|seamless(ly)?|"
                    r"world-class|next-gen(eration)?|game-chang\w+|effortless(ly)?|#1|leading|most advanced)\b", re.IGNORECASE)


def check_file(data: dict[str, Any]) -> list[str]:
    """Every problem in plain words; an empty list means it passes."""
    bad: list[str] = []
    sections = [s["id"] for s in data["sections"]]
    if len(set(sections)) != len(sections):
        bad.append("Two sections have the same id.")
    urls: dict[str, str] = {}
    names: dict[str, str] = {}
    for i, e in enumerate(data["entries"]):
        who = str(e.get("name") or f"entry {i + 1}")
        if set(e) != FIELDS or not all(isinstance(v, str) for v in e.values()):
            bad.append(f"{who}: needs exactly these text fields: {', '.join(sorted(FIELDS))}.")
            continue
        text = e["description"]
        if e["section"] not in sections:
            bad.append(f"{who}: there is no section \"{e['section']}\". Use one of: {', '.join(sections)}.")
        if not e["name"].strip() or e["name"] != e["name"].strip() or re.search(r"[\[\]<>|`\n]", e["name"]):
            bad.append(f"{who}: the name is empty or has spaces around it or a character that breaks the list.")
        if not REPO.match(e["url"]) or e["url"].endswith(".git"):
            bad.append(f"{who}: the address must be https://github.com/owner/project, with nothing after it.")
        if re.search(r"[\[\]<>\n]|https?:", text):
            bad.append(f"{who}: the description takes no links, HTML or line breaks.")
        if not 20 <= len(text) <= MAX_TEXT:
            bad.append(f"{who}: the description has {len(text)} characters; it needs 20 to {MAX_TEXT}.")
        if not text.endswith(".") or not (text[:1].isupper() or text[:1].isdigit()):
            bad.append(f"{who}: the description starts with a capital letter and ends with a period.")
        if found := PRAISE.search(text):
            bad.append(f"{who}: \"{found[0]}\" is praise. Say what it does.")
        for held, value, what in ((urls, key(e["url"]), "address"), (names, e["name"].lower(), "name")):
            if value in held:
                bad.append(f"{who}: same {what} as {held[value]}.")
            held[value] = who
    order = [(sections.index(e["section"]), e["name"].lower()) for e in data["entries"]
             if set(e) == FIELDS and e["section"] in sections]
    for a, b in zip(order, order[1:]):
        if a > b:
            bad.append(f"Order: \"{b[1]}\" goes before \"{a[1]}\" (by section, then by name).")
            break
    empty = [s for s in sections if not any(e.get("section") == s for e in data["entries"])]
    bad += [f"Section \"{s}\" has no project." for s in empty]
    return bad


def check_facts(entry: dict[str, str], facts: dict[str, Any] | None, now: datetime) -> list[str]:
    """What GitHub says of one repository against the rules."""
    who = entry["name"]
    if facts is None:
        return [f"{who}: GitHub has no public repository at {entry['url']}."]
    if "unread" in facts:
        print(f"note: {who} could not be read today ({facts['unread']}); look at it by hand.")
        return []
    bad = []
    if key(facts["url"]) != key(entry["url"]):
        bad.append(f"{who}: the project moved to {facts['url']}.")
    if facts["isArchived"]:
        bad.append(f"{who}: the repository is archived.")
    if facts["isFork"]:
        bad.append(f"{who}: the repository is a fork; link the original.")
    if (facts.get("licenseInfo") or {}).get("spdxId") in (None, "NOASSERTION"):
        bad.append(f"{who}: GitHub finds no known open licence.")
    when = lambda name: datetime.fromisoformat(facts[name].replace("Z", "+00:00"))  # noqa: E731
    if now - when("createdAt") < MIN_AGE:
        bad.append(f"{who}: the repository is less than {MIN_AGE.days} days old.")
    if now - when("pushedAt") > MAX_QUIET:
        bad.append(f"{who}: no change in the last {MAX_QUIET.days} days.")
    return bad


def main(argv: list[str]) -> int:
    data = load()
    bad = check_file(data)
    if "--online" in argv and not bad:
        facts = github_facts([e["url"] for e in data["entries"]])
        now = datetime.now(timezone.utc)
        for e in data["entries"]:
            bad += check_facts(e, facts[key(e["url"])], now)
    for line in bad:
        print(f"- {line}")
    print(f"{len(data['entries'])} projects, {len(bad)} problems"
          + (" (file and GitHub)." if "--online" in argv else " (file only)."))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

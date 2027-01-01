#!/usr/bin/env python3
"""Write the list in README.md from data/list.json. Only the part between the two marks changes.

    python3 scripts/build.py           write it
    python3 scripts/build.py --check   exit 1 when README.md is not up to date
"""

from __future__ import annotations

import re
import sys
from typing import Any

from common import README, load

START, END = "<!-- list:start -->", "<!-- list:end -->"


def anchor(title: str) -> str:
    return re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")


def render(data: dict[str, Any]) -> str:
    sections = data["sections"]
    lines = ["## Contents", ""]
    lines += [f"- [{s['title']}](#{anchor(s['title'])})" for s in sections]
    for s in sections:
        lines += ["", f"## {s['title']}", "", s["about"], ""]
        mine = [e for e in data["entries"] if e["section"] == s["id"]]
        lines += [f"- [{e['name']}]({e['url']}) - {e['description']}"
                  for e in sorted(mine, key=lambda e: e["name"].lower())]
    return "\n".join(lines)


def place(readme: str, text: str) -> str:
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise SystemExit("README.md needs each of the two list marks once.")
    before, rest = readme.split(START)
    return f"{before}{START}\n\n{text}\n\n{END}{rest.split(END)[1]}"


def main(argv: list[str]) -> int:
    now = README.read_text(encoding="utf-8")
    new = place(now, render(load()))
    if "--check" in argv:
        if new != now:
            print("README.md is not up to date: run python3 scripts/build.py")
            return 1
        print("README.md is up to date.")
        return 0
    README.write_text(new, encoding="utf-8")
    print(f"README.md written: {len(load()['entries'])} projects.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

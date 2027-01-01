"""What the scripts share: where the list is and how to ask the two public APIs."""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "list.json"
README = ROOT / "README.md"
REPO = re.compile(r"^https://github\.com/([A-Za-z0-9][A-Za-z0-9-]{0,38})/([A-Za-z0-9._-]{1,100})$")
AGENT = "awesome-agent-tools"


def load(path: Path = DATA) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def key(url: str) -> str:
    """One project, one key: GitHub does not tell upper from lower case."""
    return url.rstrip("/").lower()


def get_json(url: str, body: dict[str, Any] | None = None) -> Any:
    headers = {"User-Agent": AGENT, "Accept": "application/json"}
    if url.startswith("https://api.github.com/"):
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            raise SystemExit("Set GITHUB_TOKEN to ask GitHub (any token works, no permission is needed).")
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(body).encode() if body is not None else None
    with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=40) as answer:
        return json.load(answer)


def public_facts(url: str) -> dict[str, Any] | None:
    """One repository, asked without a token. Some organisations refuse the token of GitHub Actions and the answer
    above is then empty for a repository anyone can open. None only when GitHub says 404."""
    owner, name = REPO.match(url).groups()  # type: ignore[union-attr]
    ask = urllib.request.Request(f"https://api.github.com/repos/{owner}/{name}", headers={"User-Agent": AGENT})
    try:
        with urllib.request.urlopen(ask, timeout=40) as answer:
            r = json.load(answer)
    except urllib.error.HTTPError as problem:
        return None if problem.code == 404 else {"unread": problem.code}
    except OSError as problem:
        return {"unread": str(problem)}
    return {"url": r["html_url"], "isArchived": r["archived"], "isFork": r["fork"], "stargazerCount": r["stargazers_count"],
            "createdAt": r["created_at"], "pushedAt": r["pushed_at"], "licenseInfo": r["license"] and {"spdxId": r["license"]["spdx_id"]}}


def github_facts(urls: list[str]) -> dict[str, dict[str, Any] | None]:
    """key -> what GitHub says of each repository today; None when it does not exist. 50 in one request."""
    out: dict[str, dict[str, Any] | None] = {}
    for start in range(0, len(urls), 50):
        part = urls[start:start + 50]
        asked = []
        for i, url in enumerate(part):
            owner, name = REPO.match(url).groups()  # type: ignore[union-attr]
            asked.append(f"r{i}:repository(owner:{json.dumps(owner)},name:{json.dumps(name)})"
                         "{url isArchived isFork stargazerCount createdAt pushedAt licenseInfo{spdxId}}")
        answer = get_json("https://api.github.com/graphql", {"query": "{" + " ".join(asked) + "}"})
        found = answer.get("data")
        if not isinstance(found, dict):
            raise SystemExit(f"GitHub gave no data: {str(answer)[:300]}")
        for i, url in enumerate(part):
            out[key(url)] = found.get(f"r{i}") or public_facts(url)
    return out

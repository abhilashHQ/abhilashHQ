"""Rewrite the open source PR table in README.md from GitHub.

Lists PRs the user opened on repos they don't own that are merged or still open.
Descriptions come from .github/oss-descriptions.json, falling back to the PR title.
"""

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
DESCRIPTIONS = ROOT / ".github" / "oss-descriptions.json"
START, END = "<!-- OSS-PR-LIST:START -->", "<!-- OSS-PR-LIST:END -->"

QUERY = """query($q: String!) {
  search(query: $q, type: ISSUE, first: 50) {
    nodes {
      ... on PullRequest {
        number title url state merged
        repository { nameWithOwner }
      }
    }
  }
}"""


def fetch_prs(user: str, token: str) -> list[dict]:
    body = json.dumps(
        {"query": QUERY, "variables": {"q": f"is:pr author:{user} -user:{user} sort:created-desc"}}
    ).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        payload = json.load(res)
    if payload.get("errors") or not payload.get("data"):
        raise RuntimeError(f"GraphQL error: {payload.get('errors')}")
    return [pr for pr in payload["data"]["search"]["nodes"] if pr["merged"] or pr["state"] == "OPEN"]


def render(prs: list[dict], descriptions: dict[str, str]) -> str:
    rows = ["| PR | What it does | Status |", "|---|---|---|"]
    for pr in prs:
        name = f"{pr['repository']['nameWithOwner']}#{pr['number']}"
        text = descriptions.get(pr["url"], pr["title"]).replace("|", "\\|")
        status = "merged" if pr["merged"] else "open"
        rows.append(f"| [{name}]({pr['url']}) | {text} | {status} |")
    return "\n".join(rows)


def main() -> int:
    user = os.environ.get("GITHUB_USER", "abhilashHQ")
    token = os.environ["GITHUB_TOKEN"]
    prs = fetch_prs(user, token)
    if not prs:
        print("No PRs returned, leaving README alone")
        return 0
    descriptions = json.loads(DESCRIPTIONS.read_text(encoding="utf-8"))
    readme = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(readme):
        print("Markers not found in README", file=sys.stderr)
        return 1
    table = render(prs, descriptions)
    updated = pattern.sub(lambda _: f"{START}\n{table}\n{END}", readme)
    README.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Wrote {len(prs)} PRs")
    return 0


if __name__ == "__main__":
    sys.exit(main())

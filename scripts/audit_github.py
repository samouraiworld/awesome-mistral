#!/usr/bin/env python3
"""Read public GitHub metadata; never install or execute listed repositories.

Requires authenticated `gh`. Writes evidence even when some requests fail.
An unresolved request or an unacknowledged archived/disabled primary listing
fails the command; inactivity is a review signal, not proof of abandonment.
Run: python3 scripts/audit_github.py --output audit-output/github.json
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import json
from pathlib import Path
import re
import subprocess
import sys

PRIMARY_ENTRY = re.compile(
    r"^- [🧠🌍🧪] \[([^\]]+)\]\((https://[^\s)]+)\)(?: ⭐ (\d+)k\+)? – (.+)$"
)
PRODUCT_REPO_ALIASES = {
    "https://ollama.com": "ollama/ollama",
}


def fetch(name):
    try:
        result = subprocess.run(
            ["gh", "api", f"repos/{name}"], text=True, capture_output=True, timeout=45
        )
        if result.returncode:
            return {"requested": name, "error": result.stderr.strip()}
        data = json.loads(result.stdout)
        keys = ("full_name", "html_url", "archived", "disabled", "pushed_at",
                "stargazers_count", "default_branch", "fork")
        return {"requested": name, **{key: data[key] for key in keys}}
    except (subprocess.TimeoutExpired, OSError, ValueError, KeyError) as exc:
        return {"requested": name, "error": str(exc)}


def parse_primary_entries(text):
    entries = {}
    for number, line in enumerate(text.splitlines(), 1):
        match = PRIMARY_ENTRY.fullmatch(line)
        if not match:
            continue
        name, url, stars, description = match.groups()
        repo = PRODUCT_REPO_ALIASES.get(url.rstrip("/"))
        if not repo:
            gh_match = re.fullmatch(r"https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)/?", url)
            if gh_match:
                repo = gh_match.group(1)
        if repo:
            entries[repo.casefold()] = {
                "line": number,
                "name": name,
                "stars": int(stars) if stars else None,
                "marked_warning": "⚠️" in description,
            }
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("audit-output/github.json"))
    parser.add_argument("--inactive-days", type=int, default=183)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    text = (root / "README.md").read_text()
    # These first path segments are GitHub site sections, not usernames, so
    # "github.com/advisories/GHSA-..." must not be treated as an owner/repo.
    NON_OWNER_PATHS = {
        "advisories", "apps", "codespaces", "dashboard", "features",
        "marketplace", "notifications", "orgs", "pulls", "issues", "search",
        "settings", "sponsors", "topics", "security",
    }
    names = {
        name
        for name in re.findall(r"https://github.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)", text)
        if name.split("/", 1)[0] not in NON_OWNER_PATHS
    }
    for product_url, repo_name in PRODUCT_REPO_ALIASES.items():
        if product_url in text:
            names.add(repo_name)
    primary_entries = parse_primary_entries(text)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        repositories = list(pool.map(fetch, sorted(names, key=str.casefold)))
    now = dt.datetime.now(dt.timezone.utc)
    failures = 0
    for repo in repositories:
        if "error" in repo:
            failures += 1
            print(f"ERROR: {repo['requested']}: {repo['error']}")
            continue
        pushed = dt.datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
        age = (now - pushed).days
        flags = []
        if repo["archived"]:
            flags.append("archived")
        if repo["disabled"]:
            flags.append("disabled")
        if age > args.inactive_days:
            flags.append(f"last push {age} days ago")
        if repo["requested"] != repo["full_name"]:
            flags.append(f"canonical name: {repo['full_name']}")
        entry = primary_entries.get(repo["requested"].casefold()) or primary_entries.get(repo["full_name"].casefold())
        if entry:
            actual_k = repo["stargazers_count"] // 1000
            if (repo["archived"] or repo["disabled"]) and not entry["marked_warning"]:
                failures += 1
                flags.append("unacknowledged archive/disabled in README")
                print(
                    f"ERROR: README.md:{entry['line']} ({entry['name']}): "
                    f"{repo['full_name']} is archived/disabled without a ⚠️ warning"
                )
            if entry["stars"] is not None and entry["stars"] != actual_k:
                flags.append(f"stars snapshot {entry['stars']}k+ vs actual {actual_k}k+")
            elif entry["stars"] is None and actual_k >= 5:
                flags.append(f"eligible for ⭐ {actual_k}k+ badge")
        repo["flags"] = flags
        if flags:
            print(f"REVIEW: {repo['requested']}: {', '.join(flags)}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"checked_at": now.isoformat(), "repositories": repositories}, indent=2) + "\n")
    print(f"Checked {len(repositories)} repositories; {failures} failure(s). Evidence: {args.output}")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())

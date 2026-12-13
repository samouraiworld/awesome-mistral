#!/usr/bin/env python3
"""Offline editorial invariants. Python 3.11+, no third-party dependencies."""

import datetime as dt
import json
from pathlib import Path
import re
import sys
import tomllib
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
ENTRY = re.compile(r"^- ([🧠🌍🧪]) \[([^\]]+)\]\((https://[^\s)]+)\)(?: ⭐ (\d+)k\+)? – (.+)$")
NEWS_ITEM = re.compile(r"^- \*\*(\d{4}-\d{2}-\d{2}) · \[([^\]]+)\]\((https://[^\s)]+)\)\*\* – (.+)$")
LINKED_ITEM = re.compile(r"^\s*[-*+] .*\]\(https?://")
MAX_NEWS_ITEMS = 3
MAX_NEWS_CHARS = 320


def github_slug(heading):
    slug = heading.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    return re.sub(r"\s", "-", slug)


def canonical_url(url):
    parts = urlsplit(url)
    host = parts.netloc.lower()
    path = parts.path.rstrip("/")
    if host == "github.com":
        path = path.casefold()
    return f"{parts.scheme.lower()}://{host}{path}" + (f"?{parts.query}" if parts.query else "")


def check_readme(text, today=None):
    errors, previous, seen = [], None, {}
    section = None
    in_code_fence = False
    news_count = 0
    previous_news_date = None
    toc_anchors = []
    heading_slugs = set()

    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            in_code_fence = not in_code_fence
            continue
        if in_code_fence:
            continue
        if re.fullmatch(r"---+", stripped):
            errors.append(f"README.md:{number}: avoid horizontal rules in body prose; headings separate sections")
            continue
        if line.startswith("#"):
            previous = None
            heading_match = re.match(r"^(#{2,6})\s+(.+?)\s*$", line)
            if heading_match:
                level, heading_text = heading_match.groups()
                heading_slugs.add(github_slug(heading_text))
                if level == "##":
                    section = heading_text
            continue
        if section == "Contents":
            toc_match = re.match(r"^- \[([^\]]+)\]\(#([^)]+)\)$", line)
            if toc_match:
                toc_anchors.append((number, toc_match.group(2)))
                continue
        if section == "Latest Updates" and line.startswith("- **"):
            news_match = NEWS_ITEM.fullmatch(line)
            if not news_match:
                errors.append(f"README.md:{number}: invalid Latest Updates item format")
                continue
            news_count += 1
            if news_count > MAX_NEWS_ITEMS:
                errors.append(f"README.md:{number}: Latest Updates must have at most {MAX_NEWS_ITEMS} items")
            date_str = news_match.group(1)
            try:
                news_date = dt.date.fromisoformat(date_str)
            except ValueError:
                errors.append(f"README.md:{number}: invalid ISO date in Latest Updates: {date_str}")
                news_date = None
            if news_date is not None:
                if today is not None and news_date > today:
                    errors.append(f"README.md:{number}: future-dated Latest Updates item: {date_str}")
                if previous_news_date is not None and news_date > previous_news_date:
                    errors.append(f"README.md:{number}: Latest Updates must be sorted newest-first")
                previous_news_date = news_date
            if len(line) > MAX_NEWS_CHARS:
                errors.append(
                    f"README.md:{number}: Latest Updates item exceeds {MAX_NEWS_CHARS} characters ({len(line)})"
                )
            continue
        if not re.match(r"^- [🧠🌍🧪] .*\[", line):
            if LINKED_ITEM.match(line):
                errors.append(f"README.md:{number}: linked list item needs the standard marker format")
            continue
        match = ENTRY.fullmatch(line)
        if not match:
            errors.append(f"README.md:{number}: invalid resource format")
            continue
        marker, name, url, stars, description = match.groups()
        key = name.lstrip("@").casefold()
        if previous and key < previous:
            errors.append(f"README.md:{number}: {name} is out of alphabetical order")
        previous = key
        canonical = canonical_url(url)
        if canonical in seen:
            errors.append(f"README.md:{number}: duplicate primary URL (line {seen[canonical]})")
        seen[canonical] = number
        if stars and int(stars) < 5:
            errors.append(f"README.md:{number}: stars are displayed only from 5k")
        if not description.endswith((".", ")*")):
            errors.append(f"README.md:{number}: description needs terminal punctuation")
        if marker == "🧠" and not re.match(
            r"https://(?:(?:[a-z0-9-]+\.)?mistral\.ai(?:/|$)|"
            r"(?:github\.com|huggingface\.co)/mistralai(?:/|$)|"
            r"www\.npmjs\.com/package/@mistralai/|arxiv\.org/abs/|"
            r"discord\.gg/mistralai$|x\.com/MistralAI$)", url
        ):
            errors.append(f"README.md:{number}: official marker needs ownership verification")
    for number, anchor in toc_anchors:
        if anchor not in heading_slugs:
            errors.append(f"README.md:{number}: Contents anchor #{anchor} has no matching heading")
    return errors


def check_metadata(data, text, today):
    errors = []
    required = ("last_reviewed", "audit", "max_age_days", "link_exceptions")
    missing = [key for key in required if key not in data]
    if missing:
        return [f"maintenance.json missing required key(s): {', '.join(missing)}"]
    reviewed = dt.date.fromisoformat(data["last_reviewed"])
    age = (today - reviewed).days
    if not 0 <= age <= 31 or data["max_age_days"] != 31:
        errors.append(f"Editorial review is future-dated or older than 31 days ({age} days)")
    elif age > 7:
        print(f"WARNING: editorial review is {age} days old; weekly refresh is due")
    if f"Last editorial review: {reviewed.isoformat()}." not in text:
        errors.append("README review date does not match maintenance.json")
    expected_audit = f"audits/{reviewed.isoformat()}.md"
    if data["audit"] != expected_audit:
        errors.append("Audit path must match the editorial review date")
    if f"({expected_audit})" not in text:
        errors.append("README audit link does not match maintenance.json")
    for entry in data["link_exceptions"]:
        entry_missing = [k for k in ("url", "reason", "evidence", "checked_at", "expires_on") if k not in entry]
        if entry_missing:
            errors.append(f"Link exception missing key(s): {', '.join(entry_missing)}")
            continue
        checked = dt.date.fromisoformat(entry["checked_at"])
        expires = dt.date.fromisoformat(entry["expires_on"])
        if not checked <= today <= expires or not 0 < (expires - checked).days <= 14:
            errors.append(f"Link exception expired, future-dated or longer than 14 days: {entry['url']}")
        if not entry["reason"] or not entry["evidence"].startswith("https://"):
            errors.append(f"Missing evidence for link exception: {entry['url']}")
    return errors


def main():
    text = (ROOT / "README.md").read_text()
    data = json.loads((ROOT / "maintenance.json").read_text())
    today = dt.datetime.now(dt.timezone.utc).date()
    errors = check_readme(text, today=today) + check_metadata(data, text, today)
    audit = ROOT / data["audit"]
    if not audit.is_file():
        errors.append(f"Missing audit: {data['audit']}")
    config = tomllib.loads((ROOT / "lychee.toml").read_text())
    expected = {"^" + re.escape(e["url"]) + "$" for e in data["link_exceptions"]}
    actual = set(config.get("exclude", []))
    if actual != expected:
        only_lychee = sorted(actual - expected)
        only_meta = sorted(expected - actual)
        errors.append(
            f"Lychee exclusions must exactly match documented, dated URLs "
            f"(only in lychee.toml: {only_lychee}; only in maintenance.json: {only_meta})"
        )
    # Pin every action, including any introduced by subsequent maintenance.
    for path in sorted((ROOT / ".github/workflows").glob("*.y*ml")):
        source = path.read_text()
        if "pull_request_target" in source:
            errors.append(f"{path.name}: privileged pull-request execution is forbidden")
        for action in re.findall(r"\buses:\s+(\S+)", source):
            if not re.fullmatch(r"[\w.-]+/[\w./-]+@[0-9a-f]{40}", action):
                errors.append(f"{path.name}: action must use a complete commit SHA: {action}")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    print(f"Content checks: {len(errors)} error(s)")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())

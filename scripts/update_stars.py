#!/usr/bin/env python3
"""Fetch GitHub metadata, validate data/tuis.json, and regenerate README.md."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
from pathlib import Path
import sys
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "tuis.json"
README_PATH = ROOT / "README.md"

# Only list GitHub-backed tools with at least this many stars in README.md.
# data/tuis.json keeps every accepted entry; tools appear automatically once
# they cross the threshold.
MIN_STARS = 100
MAX_WORKERS = 8

CATEGORIES: list[tuple[str, str, str, str]] = [
    (
        "coding-agents",
        "💻 Coding Agents & Harnesses",
        "-coding-agents--harnesses",
        "Interactive terminal coding agents and harnesses that read codebases, edit files, and run commands.",
    ),
    (
        "orchestrators",
        "🎛 Multi-Agent Orchestrators & Multiplexers",
        "-multi-agent-orchestrators--multiplexers",
        "Terminal multiplexers, tmux/worktree managers, and session orchestrators for running multiple coding agents in parallel.",
    ),
    (
        "monitoring-companions",
        "📊 Monitoring, Usage & Companion TUIs",
        "-monitoring-usage--companion-tuis",
        "Token/cost monitors, session viewers, config managers, and sidecar TUIs built to run alongside coding agents.",
    ),
    (
        "local-llm-tuis",
        "🦙 Local LLM & Ollama Chat TUIs",
        "-local-llm--ollama-chat-tuis",
        "Keyboard-first terminal interfaces for chatting with and managing local (Ollama, llama.cpp) and multi-provider LLMs.",
    ),
    (
        "control-planes",
        "🖥 Desktop & Web Control Planes for Terminal Agents",
        "-desktop--web-control-planes-for-terminal-agents",
        "Open-source desktop, web, and native terminal workspaces designed to orchestrate CLI/TUI coding agents across worktrees and devices.",
    ),
]

VALID_CATEGORY_IDS = {c[0] for c in CATEGORIES}

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")
HEADERS = {
    "Accept": "application/vnd.github.v3+json",
    "User-Agent": "awesome-ai-tuis-bot/2.0",
}
if GITHUB_TOKEN:
    HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"


def fmt_stars(n: int) -> str:
    """Format star count for display."""
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}k"
    return str(n)


def get_description(entry: dict) -> str:
    """Extract description string (supports flat string or legacy {'en': ...})."""
    desc = entry.get("description", "")
    if isinstance(desc, dict):
        return str(desc.get("en", "")).strip()
    return str(desc).strip()


def get_features(entry: dict) -> list[str]:
    """Extract features list (supports flat list or legacy {'en': [...]})."""
    feats = entry.get("features", [])
    if isinstance(feats, dict):
        feats = feats.get("en", [])
    return [str(f).strip() for f in feats if str(f).strip()]


def fetch_repo_meta(repo: str, retries: int = 2) -> tuple[dict | None, int | str]:
    """Fetch repository metadata from the GitHub API with gentle retries."""
    url = f"https://api.github.com/repos/{repo}"
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read())
                return {
                    "stars": int(data.get("stargazers_count", 0)),
                    "language": data.get("language") or None,
                    "archived": bool(data.get("archived", False)),
                    "full_name": str(data.get("full_name", repo)),
                    "pushed_at": str(data.get("pushed_at", "")),
                }, resp.status
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(1.5 * (attempt + 1))
                continue
            return None, e.code
        except Exception as e:  # noqa: BLE001
            if attempt < retries:
                time.sleep(1.5 * (attempt + 1))
                continue
            return None, str(e)
    return None, "unknown"


def load_data() -> dict:
    """Load structured TUI data from JSON."""
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def fetch_all_metadata(tuis: list[dict]) -> tuple[dict[str, dict], list[tuple[str, int | str]]]:
    """Fetch metadata concurrently for all GitHub repositories."""
    results: dict[str, dict] = {}
    errors: list[tuple[str, int | str]] = []

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_map = {executor.submit(fetch_repo_meta, t["repo"]): t["repo"] for t in tuis}
        for future in as_completed(future_map):
            repo = future_map[future]
            meta, status = future.result()
            if meta is None:
                errors.append((repo, status))
            else:
                results[repo] = meta

    return results, errors


def build_github_table(tuis: list[dict]) -> str:
    """Build a markdown table for GitHub-backed entries."""
    rows = [
        "| # | Name | ⭐ Stars | Language | Description | Key Features |",
        "|---|------|---------|----------|-------------|--------------|",
    ]
    for i, t in enumerate(tuis, 1):
        stars = fmt_stars(t["_stars"])
        name = t["name"]
        repo = t["repo"]
        language = t.get("_language") or t.get("language") or "—"
        desc = get_description(t)
        if t.get("_archived"):
            desc = f"{desc} *(Archived)*"
        features = " · ".join(get_features(t))

        rows.append(
            f"| {i} | [**{name}**](https://github.com/{repo}) "
            f"| {stars} | {language} | {desc} | {features} |"
        )
    return "\n".join(rows)


def build_commercial_table(entries: list[dict]) -> str:
    """Build a markdown table for commercial/closed-source CLIs without a main GitHub repo."""
    rows = [
        "| Name | Vendor | Description | Key Features |",
        "|------|--------|-------------|--------------|",
    ]
    for item in sorted(entries, key=lambda x: x["name"].lower()):
        name = item["name"]
        url = item["url"]
        vendor = item.get("vendor", "—")
        desc = get_description(item)
        features = " · ".join(get_features(item))
        rows.append(f"| [**{name}**]({url}) | {vendor} | {desc} | {features} |")
    return "\n".join(rows)


def render_readme(tuis: list[dict], commercial: list[dict]) -> str:
    """Render the full README.md from enriched data."""
    grouped: dict[str, list[dict]] = {cid: [] for cid, _, _, _ in CATEGORIES}
    hidden_count = 0

    for t in tuis:
        if t["_stars"] >= MIN_STARS:
            grouped[t["category"]].append(t)
        else:
            hidden_count += 1

    for cid in grouped:
        grouped[cid].sort(key=lambda x: (-x["_stars"], x["name"].lower()))

    total_listed = sum(len(v) for v in grouped.values())

    toc_lines = []
    sections = []

    for cid, title, anchor, subtitle in CATEGORIES:
        items = grouped[cid]
        if not items:
            continue
        toc_lines.append(f"- [{title}](#{anchor}) ({len(items)})")
        table = build_github_table(items)
        sections.append(f"## {title}\n\n> {subtitle}\n\n{table}")

    if commercial:
        comm_title = "🏢 Commercial & Closed-Source Terminal Agents"
        comm_anchor = "-commercial--closed-source-terminal-agents"
        toc_lines.append(f"- [{comm_title}](#{comm_anchor}) ({len(commercial)})")
        comm_table = build_commercial_table(commercial)
        sections.append(
            f"## {comm_title}\n\n"
            "> Notable terminal coding agents distributed without a primary public GitHub repository (ordered alphabetically).\n\n"
            f"{comm_table}"
        )

    toc_md = "\n".join(toc_lines)
    sections_md = "\n\n---\n\n".join(sections)

    return f"""# 🤖 awesome-ai-tuis

> Terminal User Interfaces for AI-powered coding — curated, categorized, ranked, and updated daily.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: CC0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)

A hand-picked list of **TUI (Terminal User Interface)** coding agents, multi-agent terminal orchestrators, monitoring companions, local LLM TUIs, and control planes built to drive terminal agents.

> Tracking **{len(tuis)}** open-source repositories (**{total_listed}** listed with {MIN_STARS}+ ⭐, {hidden_count} below threshold) and **{len(commercial)}** commercial terminal agents. Stars and languages update automatically every day.

## 📑 Contents

{toc_md}
- [📋 Template — Add a new TUI](#-template--add-a-new-tui)
- [🤖 Automation](#-automation)
- [🙌 Credits](#-credits)

---

{sections_md}

---

## 📋 Template — Add a new TUI

Want to contribute? Add your entry to [`data/tuis.json`](data/tuis.json) and open a PR:

```json
{{
  "repo": "owner/repo",
  "name": "ToolName",
  "category": "coding-agents",
  "language": "Rust",
  "description": "Short one-line description.",
  "features": ["🏷 Feature 1", "🏷 Feature 2", "🏷 Feature 3"]
}}
```

Valid categories: `coding-agents`, `orchestrators`, `monitoring-companions`, `local-llm-tuis`, `control-planes`.

**The README is auto-generated** — do not edit `README.md` directly. Stars and primary languages are synced automatically via GitHub Actions.

See [CONTRIBUTING.md](CONTRIBUTING.md) for full details and validation instructions.

---

## 🤖 Automation

This list self-updates every day (and whenever `data/tuis.json` changes on `main`) via [GitHub Actions](.github/workflows/update-stars.yml):

1. Reads [`data/tuis.json`](data/tuis.json) (source of truth)
2. Fetches live ⭐ counts and primary languages from the GitHub API
3. Sorts each category by stars descending (filtering to `{MIN_STARS}+` stars)
4. Regenerates and commits `README.md` automatically

---

## 🙌 Credits

Curated with ❤️ by the open-source community. Inspired by the [awesome](https://github.com/sindresorhus/awesome) list tradition.
"""


def validate_schema(raw: dict) -> list[str]:
    """Validate local JSON schema, categories, uniqueness, and formatting."""
    errors: list[str] = []

    if not isinstance(raw, dict) or "tuis" not in raw or not isinstance(raw["tuis"], list):
        return ["Top-level JSON must be an object with a 'tuis' list."]

    seen_repos: set[str] = set()
    for idx, entry in enumerate(raw["tuis"]):
        label = f"tuis[{idx}] ({entry.get('name', '?')})"
        repo = entry.get("repo", "")
        if not isinstance(repo, str) or "/" not in repo or len(repo.split("/")) != 2:
            errors.append(f"{label}: invalid 'repo' format '{repo}' (expected 'owner/repo').")
        else:
            key = repo.lower()
            if key in seen_repos:
                errors.append(f"{label}: duplicate repo '{repo}'.")
            seen_repos.add(key)

        name = entry.get("name", "")
        if not isinstance(name, str) or not name.strip():
            errors.append(f"{label}: missing 'name'.")

        category = entry.get("category", "")
        if category not in VALID_CATEGORY_IDS:
            errors.append(
                f"{label}: invalid 'category' '{category}' (must be one of {sorted(VALID_CATEGORY_IDS)})."
            )

        desc = get_description(entry)
        if not desc:
            errors.append(f"{label}: missing description.")
        elif len(desc) > 140:
            errors.append(f"{label}: description too long ({len(desc)} chars, max 140).")

        feats = get_features(entry)
        if len(feats) < 2 or len(feats) > 6:
            errors.append(f"{label}: expected 2–6 features, got {len(feats)}.")

    commercial = raw.get("commercial", [])
    if not isinstance(commercial, list):
        errors.append("'commercial' must be a list when present.")
    else:
        seen_urls: set[str] = set()
        for idx, entry in enumerate(commercial):
            label = f"commercial[{idx}] ({entry.get('name', '?')})"
            url = entry.get("url", "")
            if not isinstance(url, str) or not url.startswith("https://"):
                errors.append(f"{label}: invalid 'url' '{url}'.")
            elif url.lower() in seen_urls:
                errors.append(f"{label}: duplicate url '{url}'.")
            else:
                seen_urls.add(url.lower())
            if not entry.get("name"):
                errors.append(f"{label}: missing 'name'.")
            if not get_description(entry):
                errors.append(f"{label}: missing description.")
            feats = get_features(entry)
            if len(feats) < 2 or len(feats) > 6:
                errors.append(f"{label}: expected 2–6 features, got {len(feats)}.")

    return errors


def run_validate(raw: dict, offline: bool) -> int:
    """Run schema and optional live GitHub API validation."""
    print("🔍 Validating data/tuis.json schema...")
    errors = validate_schema(raw)
    if errors:
        for err in errors:
            print(f"  ❌ {err}", file=sys.stderr)
        return 1
    print(
        f"  ✅ Schema OK ({len(raw['tuis'])} open-source entries, "
        f"{len(raw.get('commercial', []))} commercial entries)"
    )

    if offline:
        return 0

    print("🌐 Checking repositories against GitHub API...")
    tuis = raw["tuis"]
    meta_map, api_errors = fetch_all_metadata(tuis)

    failed = False
    for repo, status in api_errors:
        print(f"  ❌ {repo}: GitHub API error ({status})", file=sys.stderr)
        failed = True

    for t in tuis:
        repo = t["repo"]
        meta = meta_map.get(repo)
        if not meta:
            continue
        if meta["archived"]:
            print(f"  ❌ {repo}: repository is archived on GitHub", file=sys.stderr)
            failed = True
        if meta["full_name"].lower() != repo.lower():
            print(
                f"  ⚠ {repo}: redirected to '{meta['full_name']}' — consider updating repo slug",
                file=sys.stderr,
            )

    if failed:
        return 1

    listed = sum(1 for t in tuis if meta_map[t["repo"]]["stars"] >= MIN_STARS)
    print(f"  ✅ All {len(tuis)} repositories reachable & active ({listed} at {MIN_STARS}+ ⭐)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate data/tuis.json and regenerate README.md.")
    parser.add_argument("--validate", action="store_true", help="Validate data/tuis.json without writing README.md.")
    parser.add_argument("--offline", action="store_true", help="Skip GitHub API checks (use with --validate).")
    parser.add_argument("--sync-json", action="store_true", help="Sync language and canonical repo names back to data/tuis.json.")
    args = parser.parse_args()

    raw = load_data()

    if args.validate:
        return run_validate(raw, offline=args.offline)

    schema_errors = validate_schema(raw)
    if schema_errors:
        for err in schema_errors:
            print(f"  ❌ {err}", file=sys.stderr)
        return 1

    tuis = raw["tuis"]
    commercial = raw.get("commercial", [])

    print(f"📡 Fetching metadata for {len(tuis)} repositories ({MAX_WORKERS} workers)...")
    meta_map, api_errors = fetch_all_metadata(tuis)

    if api_errors:
        for repo, status in api_errors:
            print(f"  ❌ Failed to fetch {repo}: {status}", file=sys.stderr)
        print(
            f"\n❌ Aborting README generation due to {len(api_errors)} API error(s) "
            "to prevent dropping valid entries.",
            file=sys.stderr,
        )
        return 1

    redirects: list[tuple[str, str]] = []
    archived: list[str] = []

    for t in tuis:
        repo = t["repo"]
        meta = meta_map[repo]
        t["_stars"] = meta["stars"]
        t["_archived"] = meta["archived"]
        if t.get("language_override"):
            t["_language"] = t.get("language") or "—"
        else:
            t["_language"] = meta["language"] or t.get("language") or "—"

        if meta["full_name"] != repo:
            redirects.append((repo, meta["full_name"]))
            if args.sync_json:
                t["repo"] = meta["full_name"]
        if args.sync_json and not t.get("language_override") and meta["language"]:
            t["language"] = meta["language"]
        if meta["archived"]:
            archived.append(repo)

    if redirects:
        print("\n⚠ Renamed / transferred repositories:")
        for old, new in redirects:
            print(f"   {old} → {new}")

    if archived:
        print("\n⚠ Archived repositories:")
        for repo in archived:
            print(f"   {repo}")

    readme = render_readme(tuis, commercial)
    README_PATH.write_text(readme, encoding="utf-8")

    if args.sync_json:
        for t in tuis:
            for k in ("_stars", "_archived", "_language"):
                t.pop(k, None)
        DATA_FILE.write_text(json.dumps(raw, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"💾 Synced metadata to {DATA_FILE}")

    listed = sum(1 for t in tuis if meta_map[t["repo"]]["stars"] >= MIN_STARS)
    print(f"\n✅ Generated {README_PATH} ({listed} listed / {len(tuis)} tracked OSS + {len(commercial)} commercial)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

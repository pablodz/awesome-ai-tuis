# Contributing to awesome-ai-tuis

Thanks for helping grow this list! Here is how to add or update a tool.

## 🚀 Quick Start

1. **Fork** this repository.
2. **Edit [`data/tuis.json`](data/tuis.json)** — do **not** edit `README.md` directly (it is auto-generated from `data/tuis.json` when your PR is merged and every day at 06:00 UTC).
3. **Validate locally** (optional, also checked automatically in CI):
   ```bash
   python scripts/update_stars.py --validate
   ```
4. **Open a Pull Request** with a descriptive title such as `Add MyTUI`.

## 📋 Entry Template

Add your entry to the `tuis` array in [`data/tuis.json`](data/tuis.json):

```json
{
  "repo": "owner/repo",
  "name": "ToolName",
  "category": "coding-agents",
  "language": "Rust",
  "description": "Short one-line description under 140 characters.",
  "features": [
    "🧠 Agentic loop",
    "🔌 Multi-provider",
    "🛠 MCP",
    "🦀 Rust"
  ]
}
```

For commercial / closed-source terminal coding agents without a primary public GitHub repository, add an entry to the `commercial` array instead:

```json
{
  "name": "ToolName",
  "vendor": "Company",
  "url": "https://example.com/cli",
  "description": "Short one-line description under 140 characters.",
  "features": ["🧠 Agentic loop", "🔌 Multi-provider", "🛠 MCP"]
}
```

## 📂 Categories

Pick the single category that best matches the tool's primary role:

- `coding-agents` — Interactive terminal coding agents and harnesses
- `orchestrators` — Multi-agent terminal orchestrators, tmux/worktree managers, and multiplexers
- `monitoring-companions` — Token/cost monitors, session viewers, config managers, and sidecar TUIs
- `local-llm-tuis` — Keyboard-first terminal chat and model management TUIs (Ollama, llama.cpp, etc.)
- `control-planes` — Open-source desktop, web, or native terminal workspaces built specifically to orchestrate CLI/TUI coding agents

## ✅ Guidelines

### Star Threshold
- GitHub-backed entries appear in `README.md` once the repository reaches **100+ ⭐**.
- Entries below 100 stars may still be tracked in `data/tuis.json` and will appear automatically once they cross the threshold.
- Live star counts and primary languages are fetched automatically from the GitHub API.

### Description
- Keep it to **one concise sentence** (under 140 characters).
- Start with a capital letter and end with a period.
- Focus on what makes the tool distinct; avoid marketing fluff.

### Features
- Provide **2 to 6 short tags**, each starting with an emoji for quick scanning (e.g. `🧠`, `🦀`, `⚡`, `🐍`, `📜`, `🔌`, `🛠`, `🪟`, `🌲`, `💰`, `👁`, `🖥`).

### What qualifies
1. Actively maintained (not archived) and publicly available.
2. Fits one of the five open-source categories above (or `commercial` for notable closed-source terminal coding agents).
3. For TUI categories (`coding-agents`, `orchestrators`, `monitoring-companions`, `local-llm-tuis`), provides an interactive terminal UI — not just one-shot CLI flags or an IDE-only plugin.

### What does NOT qualify
- Archived or deleted repositories.
- IDE-only plugins (VS Code, JetBrains, etc.) without a terminal interface.
- Prompt collections, skill packs, or generic dotfiles.

Thank you! 🎉

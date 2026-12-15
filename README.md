# 🤖 awesome-ai-tuis

> Terminal User Interfaces for AI-powered coding — curated, categorized, ranked, and updated daily.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: CC0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)

A hand-picked list of **TUI (Terminal User Interface)** coding agents, multi-agent terminal orchestrators, monitoring companions, local LLM TUIs, and control planes built to drive terminal agents.

> Tracking **148** open-source repositories (**130** listed with 100+ ⭐, 18 below threshold) and **8** commercial terminal agents. Stars and languages update automatically every day.

## 📑 Contents

- [💻 Coding Agents & Harnesses](#-coding-agents--harnesses) (71)
- [🎛 Multi-Agent Orchestrators & Multiplexers](#-multi-agent-orchestrators--multiplexers) (20)
- [📊 Monitoring, Usage & Companion TUIs](#-monitoring-usage--companion-tuis) (17)
- [🦙 Local LLM & Ollama Chat TUIs](#-local-llm--ollama-chat-tuis) (9)
- [🖥 Desktop & Web Control Planes for Terminal Agents](#-desktop--web-control-planes-for-terminal-agents) (13)
- [🏢 Commercial & Closed-Source Terminal Agents](#-commercial--closed-source-terminal-agents) (8)
- [📋 Template — Add a new TUI](#-template--add-a-new-tui)
- [🤖 Automation](#-automation)
- [🙌 Credits](#-credits)

---

## 💻 Coding Agents & Harnesses

> Interactive terminal coding agents and harnesses that read codebases, edit files, and run commands.

| # | Name | ⭐ Stars | Language | Description | Key Features |
|---|------|---------|----------|-------------|--------------|
| 1 | [**Hermes Agent**](https://github.com/NousResearch/hermes-agent) | 272.4k | Python | Nous Research's self-improving AI agent with a full TUI, persistent memory, and skill creation. | 🧠 Self-improving loop · 💾 Persistent memory · 🧩 Auto skills · 🖥 Full TUI · 🐍 Python |
| 2 | [**OpenCode**](https://github.com/anomalyco/opencode) | 233.1k | Rust | The open source coding agent. | 🧠 Plan/Implement modes · 🎨 TUI-first · 🔌 Multi-provider · 📝 Inline diff editing · 🗂 File-aware context · ⚡ Terminal-native |
| 3 | [**Claw Code**](https://github.com/ultraworkers/claw-code) | 194.5k | Rust | Public Rust implementation of the claw CLI/TUI agent harness. | 🦀 Rust · 🧠 Agentic harness · 🛠 Tool execution · 🖥 Terminal TUI · ⚡ Fast startup |
| 4 | [**Claude Code**](https://github.com/anthropics/claude-code) | 159.3k | TypeScript | Anthropic's agentic coding tool that lives in your terminal. | 🧠 Agentic loop · 📚 Codebase understanding · 🌳 Git workflows · 🛠 MCP tools · 🤝 Sub-agents · 💬 Natural language |
| 5 | [**Codex**](https://github.com/openai/codex) | 138.5k | Rust | OpenAI's lightweight coding agent for the terminal. | 🪶 Lightweight binary · 🦀 Rust-powered · 🔌 OpenAI models · 🔒 Sandboxed exec · ⚡ Fast & snappy |
| 6 | [**Pi**](https://github.com/earendil-works/pi) | 127.2k | TypeScript | AI agent toolkit with a unified LLM API, agent loop, and coding-agent TUI. | 🧠 Agent loop · 📜 TypeScript · 🔌 Unified LLM API · 🛠 Tools · 🖥 TUI |
| 7 | [**Gemini CLI**](https://github.com/google-gemini/gemini-cli) | 110.0k | TypeScript | Google's AI agent with Gemini in your terminal. | 🌟 Gemini powered · 🛠 MCP client/server · 🔓 Open source · 🧩 Multi-tool orchestration · ⚡ Fast startup |
| 8 | [**OpenHands**](https://github.com/OpenHands/OpenHands) | 95.6k | TypeScript | Open-source autonomous coding agent with a model-agnostic interactive terminal CLI. | 🧠 Agentic · 🐍 Python · 🖥 TUI · 🔌 Multi-provider · 🛠 MCP |
| 9 | [**Cline**](https://github.com/cline/cline) | 72.2k | TypeScript | Autonomous coding agent available as a terminal CLI, IDE extension, and SDK. | 🧠 Autonomous loop · 🔌 Multi-provider · 🛠 MCP & browser · 🖥 CLI + IDE · 📜 TypeScript |
| 10 | [**Open Interpreter**](https://github.com/openinterpreter/openinterpreter) | 69.1k | Rust | Coding agent for open models (DeepSeek, Kimi, Qwen). | 🧠 ReAct agent · 🦀 Rust · 🏠 Local-first · 🌍 Open models · 🛠 Rich tool set |
| 11 | [**Goose**](https://github.com/aaif-goose/goose) | 57.7k | Rust | Extensible on-machine AI agent that writes, edits, and tests code with any LLM. | 🧠 Agentic · 🦀 Rust · 🔌 Multi-provider · 🛠 MCP & extensions · 🏠 On-machine |
| 12 | [**Aider**](https://github.com/Aider-AI/aider) | 50.5k | Python | AI pair programming in your terminal. | 🤝 Pair programming · 🧠 Multi-model (GPT, Claude, Gemini) · 🌳 Git-aware diffs · 🗺 Map-reduce context · 🎙 Voice coding |
| 13 | [**Codewhale**](https://github.com/codewhale-hq/Codewhale) | 41.3k | Rust | Open-source Rust coding agent for terminal TUI, web, and desktop with multi-agent fleets. | 🦀 Rust · 🤖 Multi-agent fleets · 🔌 Any model · 🛠 MCP · 🖥 Terminal + Desktop |
| 14 | [**oh-my-pi**](https://github.com/can1357/oh-my-pi) | 41.2k | TypeScript | Terminal coding agent with hash-anchored edits, LSP, subagents, and browser. | 🧠 Agentic · 📜 TypeScript · 🛠 MCP & LSP · 🤝 Sub-agents · 📝 Hash-anchored edits |
| 15 | [**Qwen Code**](https://github.com/QwenLM/qwen-code) | 31.4k | TypeScript | Alibaba's open-source terminal coding agent tuned for Qwen-Coder models. | 🧠 Agentic · 📜 TypeScript · 🔌 Multi-provider · 🛠 MCP · 🤝 Sub-agents |
| 16 | [**Crush**](https://github.com/charmbracelet/crush) | 29.7k | Go | Glamourous agentic coding for all. The Charm terminal AI assistant. | 💘 Glamourous TUI · 🧠 Agentic loop · 🔌 Multi-provider · 🛠 MCP & LSP · 🪝 Hooks system · ⚡ Bubble Tea (Go) |
| 17 | [**Kilo Code**](https://github.com/Kilo-Org/kilocode) | 28.3k | TypeScript | Open-source agentic engineering platform with terminal CLI/TUI and orchestrator modes. | 🎛 Orchestrator mode · 🔌 Multi-model · 🛠 MCP · 🖥 CLI + IDE · 📜 TypeScript |
| 18 | [**Grok Build**](https://github.com/xai-org/grok-build) | 28.3k | Rust | SpaceXAI's official coding agent harness with a fullscreen, mouse-interactive Rust TUI. | 🦀 Rust · 🖥 Fullscreen TUI · 🖱 Mouse support · 🧩 Extensible · 🤖 Headless CI mode |
| 19 | [**JCode**](https://github.com/1jehuang/jcode) | 22.6k | Rust | Coding Agent Harness. | 🐝 Swarm mode · 🎛 Multi-provider (Claude, OpenAI) · 🛠 MCP · 🦀 Rust · ⚙ Agent harness |
| 20 | [**OpenHarness**](https://github.com/HKUDS/OpenHarness) | 16.3k | Python | Lightweight open-source agent harness with a terminal TUI, skills, memory, and multi-agent tools. | 🧠 Agent harness · 🧩 Skills & memory · 🤖 Multi-agent · 🖥 Terminal TUI · 🐍 Python |
| 21 | [**Plandex**](https://github.com/plandex-ai/plandex) | 15.9k | Go | Terminal AI agent for large, multi-file tasks with a cumulative diff sandbox. | 📋 Planning · 📝 Diff sandbox · 🧠 Agentic · ⚡ Go · 🖥 TUI |
| 22 | [**Freebuff**](https://github.com/CodebuffAI/freebuff) | 14.7k | TypeScript | Free multi-agent terminal AI coding assistant by Codebuff running locally. | 🤖 Multi-agent · 🆓 Free tier · 🏠 Runs locally · 🖥 Terminal TUI · 📜 TypeScript |
| 23 | [**MiMo Code**](https://github.com/XiaomiMiMo/MiMo-Code) | 13.8k | TypeScript | Xiaomi's open-source terminal-native coding agent with persistent memory and Plan/Build modes. | 💾 Persistent memory · 📋 Plan/Build modes · 🔌 BYOK multi-provider · 🎙 Voice input · 📜 TypeScript |
| 24 | [**Trae Agent**](https://github.com/bytedance/trae-agent) | 12.2k | Python | ByteDance's modular, research-friendly coding agent with an interactive CLI. | 🧠 Agentic · 🐍 Python · 🔌 Multi-provider · 🛠 MCP · 🧪 Research-friendly |
| 25 | [**Copilot CLI**](https://github.com/github/copilot-cli) | 11.6k | Python | GitHub Copilot agent in your terminal. | 🐙 GitHub native · 💻 Shell commands · 📝 Code explanations · 🔗 `gh` CLI integration |
| 26 | [**mini-swe-agent**](https://github.com/SWE-agent/mini-swe-agent) | 10.6k | Python | Minimalist terminal software engineering agent from the SWE-agent team. | 🪶 Minimalist core · 🧪 SWE-bench proven · 🔌 Multi-model · 🖥 Interactive CLI · 🐍 Python |
| 27 | [**Claurst**](https://github.com/Kuberwastaken/claurst) | 10.4k | Rust | Clean-room Rust reimplementation of Claude Code with a rich TUI. | 🦀 Rust · 🧠 Agentic · 🖥 Rich TUI · 🔌 Multi-provider · 🏠 Local |
| 28 | [**Kimi Code CLI**](https://github.com/MoonshotAI/kimi-code) | 8.4k | TypeScript | Moonshot AI's official terminal coding agent (successor to kimi-cli) with multimodal and ACP support. | 🧠 Agentic loop · 🖼 Multimodal TUI · 🛠 MCP & ACP · 📋 Plan mode · 📜 TypeScript |
| 29 | [**Forge**](https://github.com/tailcallhq/forgecode) | 7.6k | Rust | AI pair programmer in the terminal supporting 300+ models. | 🦀 Rust · 🧠 Agentic · 🔌 300+ models · 🛠 MCP · 🖥 TUI |
| 30 | [**Janus**](https://github.com/janus-sh/Janus) | 6.6k | JavaScript | Free terminal coding agent that automatically routes to the strongest available free model. | 🆓 Free model routing · 🧠 Agentic edits · 💻 Shell execution · 🖥 Terminal TUI · 📜 JavaScript |
| 31 | [**Apache Maka**](https://github.com/apache/maka) | 6.0k | Rust | Apache Incubating local-first Rust agent workspace for terminal and desktop with full session history. | 🦀 Rust · 🏠 Local-first · 📚 Full audit trail · 🖥 Terminal workbench · 🔓 Apache license |
| 32 | [**Mistral Vibe**](https://github.com/mistralai/mistral-vibe) | 5.6k | Python | Mistral AI's official minimal CLI coding agent for Devstral/Codestral and local models. | 🌪 Mistral official · 🦙 Ollama/vLLM support · 🛡 Smart approvals · 🌳 Multi-file edits · 🐍 Python |
| 33 | [**Kode**](https://github.com/shareAI-lab/Kode-CLI) | 5.2k | TypeScript | Multi-model terminal coding agent with @mention expert consultation and subagents. | 🤖 Multi-agent · 📜 TypeScript · 🔌 Multi-provider · 🛠 MCP · 🎨 Beautiful UI |
| 34 | [**Docker Agent**](https://github.com/docker/docker-agent) | 4.7k | Go | Docker Engineering's multi-agent TUI builder and runtime configured via declarative YAML. | 🐳 Docker native · 🤖 Multi-agent YAML · 🛠 MCP tools · 🖥 Terminal TUI · ⚡ Go |
| 35 | [**gptme**](https://github.com/gptme/gptme) | 4.5k | Python | Local-first terminal agent that writes code, runs the shell, and browses the web. | 🧠 Agentic · 🐍 Python · 🏠 Local-first · 🛠 Tools & shell · 🔌 Multi-provider |
| 36 | [**fx**](https://github.com/vercel-labs/fx) | 4.3k | Zig | Vercel Labs' Unix-style native coding agent written in Zig with a fast terminal interface. | ⚡ Zig native · 🧱 Unix-style design · 🪶 Lightweight binary · 🖥 Terminal TUI · 🧠 Agentic loop |
| 37 | [**Command Code**](https://github.com/CommandCodeAI/command-code) | 4.3k | TypeScript | The coding agent that learns your coding taste. | 🧠 Taste learning · 🔌 Multi-model · 🎛 Slash commands · 💾 Checkpoints & forks · 🤝 Team sharing · 🖥 Terminal TUI |
| 38 | [**Every Code**](https://github.com/just-every/code) | 4.1k | Rust | Community fork of Codex CLI adding multi-provider orchestration, validation, and automation. | 🦀 Rust · 🔌 Multi-provider · 🤖 Orchestration · 🧪 Validation · 🖥 Terminal TUI |
| 39 | [**Letta Code**](https://github.com/letta-ai/letta-code) | 4.0k | TypeScript | Stateful, memory-first terminal coding agent harness that learns and persists context across sessions. | 💾 Stateful memory · 🧠 Self-improving · 🔌 Multi-provider · 🖥 Terminal CLI · 📜 TypeScript |
| 40 | [**Grok CLI**](https://github.com/superagent-ai/grok-cli) | 3.5k | TypeScript | Terminal coding agent for xAI's Grok with subagents and web/X search. | 🧠 Agentic · 📜 TypeScript · 🤝 Sub-agents · 🛠 MCP · 🔎 Web/X search |
| 41 | [**FuXi**](https://github.com/fuxicodex/Fuxi) | 3.1k | Python | Fast, self-contained terminal AI coding agent for code editing and command execution. | 🧠 Agentic loop · 🪶 Self-contained · 🔌 Multi-provider · 🖥 Terminal TUI · 🐍 Python |
| 42 | [**Nanocoder**](https://github.com/Nano-Collective/nanocoder) | 2.6k | TypeScript | Community-built local-first coding agent for your terminal. | 🏠 Local-first · 📜 TypeScript · 🔌 Multi-provider · 🧠 Agentic · 🖥 TUI |
| 43 | [**deepclaude**](https://github.com/aattaran/deepclaude) | 2.3k | JavaScript | Runs a Claude Code-style autonomous agent loop over DeepSeek, OpenRouter, or Anthropic-compatible APIs. | 🔌 DeepSeek & OpenRouter · 🧠 Autonomous loop · 💰 Cost-efficient · 🖥 Terminal TUI · 📜 JavaScript |
| 44 | [**Kimchi**](https://github.com/getkimchi/kimchi) | 2.3k | TypeScript | Terminal coding agent with multi-model orchestration built on the Pi coding agent SDK. | 🎛 Multi-model routing · 🥧 Pi SDK based · 🧠 Agentic · 🖥 Terminal TUI · 📜 TypeScript |
| 45 | [**Ante**](https://github.com/AntigmaLabs/ante) | 2.3k | Rust | Self-contained ~15 MB Rust coding agent harness with zero runtime dependencies. | 🦀 Single Rust binary · 🪶 Zero runtime deps · ⚡ Fast startup · 🖥 Terminal TUI · 🧠 Agent harness |
| 46 | [**RA.Aid**](https://github.com/ai-christianson/RA.Aid) | 2.2k | Python | Autonomous coding agent with research, planning, and human-in-the-loop chat. | 📋 Planning · 🐍 Python · 🧠 Autonomous · 🌳 Git · 🖥 TUI |
| 47 | [**Pi Agent Rust**](https://github.com/Dicklesworthstone/pi_agent_rust) | 2.1k | Rust | High-performance AI coding agent CLI in Rust with zero unsafe code. | 🦀 Rust · ⚡ High-performance · 🧠 Agentic · 🛠 Tools · 🖥 TUI |
| 48 | [**CoreCoder**](https://github.com/he-yufeng/CoreCoder) | 2.0k | Python | Minimal pure-Python coding agent inspired by Claude Code, built for readability and hackability. | 🪶 ~2k LOC core · 🔌 Any LLM · 🛠 Tool loop · 🖥 Terminal TUI · 🐍 Pure Python |
| 49 | [**Amazon Q Developer CLI**](https://github.com/aws/amazon-q-developer-cli) | 2.0k | Rust | AWS's agentic chat coding experience for the terminal. | 🧠 Agentic · 🦀 Rust · 🛠 MCP & tools · 🖥 TUI · ☁ AWS |
| 50 | [**Stakpak**](https://github.com/stakpak/agent) | 1.9k | Rust | Open-source Rust terminal agent for coding, DevOps, and autonomous infrastructure workflows. | 🦀 Rust · ☁ DevOps & infra · 🔒 Sandboxed · 🖥 Terminal TUI · 🧠 Autonomous |
| 51 | [**Zero**](https://github.com/Twigpine/zero) | 1.8k | Go | Local-first Go coding agent with durable local state and bring-your-own-model flexibility. | ⚡ Go · 🏠 Local-first · 💾 Durable state · 🔌 Any model · 🖥 Terminal TUI |
| 52 | [**Zerostack**](https://github.com/gi-dellav/zerostack) | 1.8k | Rust | Lightweight low-memory coding agent in Rust with a crossterm TUI. | 🦀 Rust · 🪶 Low-memory · 🔌 Multi-provider · 🖥 TUI · ⚡ Fast |
| 53 | [**Neovate Code**](https://github.com/neovateai/neovate-code) | 1.6k | TypeScript | Ant Group's open-source terminal coding agent with a plugin system, multi-provider routing, and MCP. | 🧩 Plugin system · 🔌 Multi-provider · 🛠 MCP · 🧠 Agentic · 📜 TypeScript |
| 54 | [**MiniCode**](https://github.com/LiuMengxuan04/MiniCode) | 1.2k | TypeScript | Lightweight terminal coding assistant with a Claude Code-inspired workflow, tool loop, and TUI. | 🪶 Lightweight · 🔁 Tool loop · 🔌 Multi-provider · 🖥 Terminal TUI · 📜 TypeScript |
| 55 | [**hax**](https://github.com/OleksandrChekhovskyi/hax) | 1.1k | C | Minimalist, terminal-native coding agent written in pure C with local llama.cpp support. | ⚙ Pure C · 🦙 Local llama.cpp · 🪶 Minimal footprint · 🖥 Terminal-native · ⚡ Fast |
| 56 | [**Octofriend**](https://github.com/synthetic-lab/octofriend) | 1.0k | TypeScript | Zero-telemetry terminal coding agent that swaps models mid-conversation. | 🔒 Zero telemetry · 📜 TypeScript · 🔌 Multi-provider · 🛠 MCP · 🖥 TUI |
| 57 | [**VT Code**](https://github.com/vinhnx/VTCode) | 931 | Rust | Open-source Rust coding agent with a terminal TUI, code understanding, and shell safety guardrails. | 🦀 Rust · 🛡 Shell safety · 🔌 Multi-provider · 🛠 MCP · 🖥 Terminal TUI |
| 58 | [**AlphaCode**](https://github.com/dragonked2/alphacode) | 763 | Rust | MIT-licensed Rust coding agent supporting 50+ providers, Ollama, and multi-agent swarm mode. | 🦀 Rust · 🐝 Swarm mode · 🔌 50+ providers · 🦙 Ollama · 🖥 Terminal TUI |
| 59 | [**Groq Code CLI**](https://github.com/build-with-groq/groq-code-cli) | 748 | TypeScript | Lightweight, customizable terminal coding CLI powered by Groq's ultra-fast inference. | ⚡ Groq speed · 🧩 Customizable · 🪶 Lightweight · 🖥 Terminal TUI · 📜 TypeScript |
| 60 | [**dao-code**](https://github.com/tigicion/dao-code) | 686 | TypeScript | Open-source TypeScript terminal coding agent tuned for DeepSeek models. | 🧠 Agentic · 🌍 DeepSeek tuned · 🛠 Tools · 🖥 Terminal TUI · 📜 TypeScript |
| 61 | [**Octomind**](https://github.com/Muvon/octomind) | 669 | Rust | Single-binary, model-agnostic Rust coding agent and MCP-native runtime with a community tap registry. | 🦀 Single binary · 🛠 MCP-native · 🔌 Any model · 🧩 Tap registry · 🖥 Terminal TUI |
| 62 | [**Junie CLI**](https://github.com/JetBrains/junie) | 588 | Shell | JetBrains' official LLM-agnostic coding agent for the terminal, IDE, and headless CI/CD. | 🔌 Model-agnostic · 📋 Plan mode · 🤖 Headless CI/CD · 🔗 JetBrains ecosystem · 🖥 Terminal CLI |
| 63 | [**t1code**](https://github.com/maria-rcks/t1code) | 567 | TypeScript | Terminal-native TUI coding workspace bringing the T3 Code experience into your shell. | 🖥 Terminal-native · 🤖 Multi-agent · 🌳 Git workflows · ⚡ Fast TUI · 📜 TypeScript |
| 64 | [**agentty**](https://github.com/agentty-org/agentty) | 565 | C++ | Single static C++ binary terminal agent harness with sub-50 ms startup and ~21 MB idle RAM. | ⚡ Sub-50ms startup · 🪶 21 MB RAM · 🔌 Multi-provider · 🖥 Terminal TUI · ⚙ Static C++ binary |
| 65 | [**g3**](https://github.com/dhanji/g3) | 521 | Rust | Rust coding agent with chat, planning, and autonomous modes. | 🦀 Rust · 🧠 Agentic · 📋 Planning · 🖥 TUI · 🛠 Tools |
| 66 | [**miao**](https://github.com/mttydev/miao) | 518 | TypeScript | Open-source terminal AI coding agent with durable sessions and bring-your-own models. | 💾 Durable sessions · 🔌 Multi-provider · 🧠 Agentic · 🖥 Terminal TUI · 📜 TypeScript |
| 67 | [**Orca Agent**](https://github.com/echoVic/risso) | 497 | Rust | DeepSeek-native terminal coding agent written in Rust. | 🦀 Rust · 🌍 DeepSeek-native · 🧠 Agentic · 🖥 Terminal TUI · ⚡ Fast |
| 68 | [**zot**](https://github.com/patriceckhart/zot) | 377 | Go | Lightweight Go coding agent harness with TUI, JSON, and RPC execution modes. | ⚡ Go · 🪶 Lightweight · 🖥 TUI + RPC modes · 🔌 Multi-provider · 🧠 Agent harness |
| 69 | [**Auggie CLI**](https://github.com/augmentcode/auggie) | 298 | Shell | Augment's agentic CLI with a full-screen TUI and whole-codebase context. | 🧠 Agentic · 🖥 Full-screen TUI · 📚 Codebase context · 🛠 MCP · 📝 Diffs |
| 70 | [**Steer**](https://github.com/BrendanGraham14/steer) | 137 | Rust | TUI-first coding agent in Rust with vim editing and themes. | 🦀 Rust · 🖥 TUI · ✏ Vim editing · 🔌 Multi-provider · 🛠 MCP |
| 71 | [**Factory Droid**](https://github.com/Factory-AI/factory) | 127 | — | Factory's Droid agent: a full-screen terminal TUI plus headless mode. | 🧠 Agentic · 🖥 TUI · 📝 Diffs · 🛠 MCP · 🤖 Droid agent |

---

## 🎛 Multi-Agent Orchestrators & Multiplexers

> Terminal multiplexers, tmux/worktree managers, and session orchestrators for running multiple coding agents in parallel.

| # | Name | ⭐ Stars | Language | Description | Key Features |
|---|------|---------|----------|-------------|--------------|
| 1 | [**herdr**](https://github.com/herdrdev/herdr) | 55.5k | Rust | Agent-native terminal multiplexer in a single Rust binary with tmux keys, mouse, and agent socket API. | 🦀 Single Rust binary · 🤖 Agent-native API · 🪟 Splits & panes · 🖱 Keyboard + mouse · ⚡ No Electron |
| 2 | [**Gas Town**](https://github.com/gastownhall/gastown) | 19.1k | Go | Multi-agent workspace orchestrator for Claude Code, Copilot, and other coding agents with persistent tasks. | 🎛 Multi-agent orchestration · 💾 Persistent work tracking · 🌲 Git worktrees · 🖥 Terminal native · ⚡ Go |
| 3 | [**Claude Squad**](https://github.com/smtg-ai/claude-squad) | 9.0k | Go | Manage multiple Claude Code, Codex, and Aider agents in isolated tmux workspaces. | 🤖 Multi-agent · 🪟 tmux sessions · 🌲 Git worktrees · 🖥 TUI · ⚡ Go |
| 4 | [**TUIOS**](https://github.com/Gaurav-Gosain/tuios) | 7.0k | Go | Vim-modal terminal multiplexer and window manager that tracks what your coding agents are doing. | 🪟 BSP tiling panes · 👁 Agent-aware status · ✏ Vim modal keys · 🖥 Bubble Tea TUI · ⚡ Go |
| 5 | [**Agent of Empires**](https://github.com/agent-of-empires/agent-of-empires) | 5.5k | Rust | TUI session manager to run many AI coding agents via tmux and worktrees. | 🎛 Orchestration · 🤖 Multi-agent · 🪟 tmux · 🌲 Git worktrees · 🦀 Rust |
| 6 | [**Claude Codex Bridge**](https://github.com/SeemSeam/claude_codex_bridge) | 3.7k | Python | Visible multi-agent CLI workspace for mixing AI coding agents. | 🤖 Multi-agent · 🖥 Tmux workspace · 🔄 Agent mixing · 👁 Visible execution |
| 7 | [**Toad**](https://github.com/batrachianai/toad) | 3.5k | Python | Unified terminal UI to run and switch between multiple AI coding agents. | 🤖 Multi-agent · 🎛 Orchestration · 🖥 TUI · 📊 Agent state · 🐍 Python |
| 8 | [**Gentle Shell**](https://github.com/Gentleman-Programming/gentle-shell) | 3.4k | TypeScript | Pi-native workspace for parallel AI-assisted development with terminal orchestration and overview. | 🥧 Pi-native · 🔀 Parallel agents · 🎛 Orchestration · 🖥 Terminal workspace · 📜 TypeScript |
| 9 | [**workmux**](https://github.com/raine/workmux) | 3.1k | Rust | Zero-friction Git worktree and tmux window manager built for running parallel AI coding agents. | 🌲 Git worktrees · 🪟 tmux windows · 🔀 Parallel dev · 🦀 Rust · ⚡ Zero-friction |
| 10 | [**Ralph TUI**](https://github.com/subsy/ralph-tui) | 2.5k | TypeScript | Terminal orchestrator that loops AI agents through task lists autonomously. | 🎛 Orchestration · 🖥 TUI · 🤖 Multi-agent · 👁 Tracing · 📜 TypeScript |
| 11 | [**dmux**](https://github.com/standardagents/dmux) | 1.8k | TypeScript | Dev agent multiplexer for branching, developing, and merging across isolated Git worktrees in parallel. | 🤖 Multi-agent · 🌲 Git worktrees · 🪟 tmux multiplexer · 🔀 Parallel merges · 🖥 Terminal TUI |
| 12 | [**Agent Deck**](https://github.com/asheshgoplani/agent-deck) | 1.4k | Go | Terminal mission control to manage and orchestrate many coding-agent sessions. | 🎛 Orchestration · 🤖 Multi-agent · 🌲 Git worktrees · 💰 Cost tracking · ⚡ Go |
| 13 | [**CCManager**](https://github.com/kbwo/ccmanager) | 1.3k | TypeScript | Session manager to run parallel AI coding agents across Git worktrees. | 🎛 Session manager · 🌲 Git worktrees · 🔀 Parallel · 🤖 Multi-agent · 📜 TypeScript |
| 14 | [**Claude Code Agent Farm**](https://github.com/Dicklesworthstone/claude_code_agent_farm) | 925 | Shell | Orchestrates 20+ parallel Claude Code agents with tmux monitoring. | 🎛 Orchestration · 🔀 20+ parallel · 🪟 tmux · 👁 Monitoring · 🐚 Shell |
| 15 | [**Agent Manager**](https://github.com/wainmann/agent-manager) | 735 | Go | Tmux TUI for running Claude Code, Codex, OpenCode, and Gemini CLI side-by-side with worktrees and diffs. | 🤖 Multi-agent · 🪟 tmux TUI · 🌲 Git worktrees · 📝 Diff review · ⚡ Go |
| 16 | [**HCom**](https://github.com/aannoo/hcom) | 711 | Rust | Let AI agents message, watch, and spawn each other across terminals. | 💬 Agent communication · 🔄 Cross-terminal · 🧠 Multi-agent orchestration · 🦀 Rust |
| 17 | [**Runner**](https://github.com/yicheng47/runner) | 625 | Rust | Collaborative terminal workspace where Claude Code, Codex, Copilot CLI, Antigravity, and Pi share tasks. | 🤝 Cross-agent collab · 🤖 Multi-agent · 🦀 Rust · 🖥 Terminal TUI · 🎛 Orchestration |
| 18 | [**tsk**](https://github.com/smarzban/tsk) | 319 | Rust | Terminal-native shared task board for humans and coding agents — TUI for you, CLI for agents. | 📋 Shared task board · 🤖 Agent CLI + Human TUI · 🦀 Rust · 🏠 Local-first · ⚡ Fast |
| 19 | [**amux**](https://github.com/andyrewlee/amux) | 171 | Go | TUI to run coding agents in parallel across tmux sessions and Git worktrees. | 🔀 Parallel · 🤖 Multi-agent · 🪟 tmux · 🌲 Git worktrees · ⚡ Go |
| 20 | [**OpenKanban**](https://github.com/TechDufus/openkanban) | 160 | Go | TUI kanban board that orchestrates AI coding agents in per-ticket worktrees. | 🎛 Orchestration · 🌲 Git worktrees · 🤖 Multi-agent · 📋 Kanban · ⚡ Go |

---

## 📊 Monitoring, Usage & Companion TUIs

> Token/cost monitors, session viewers, config managers, and sidecar TUIs built to run alongside coding agents.

| # | Name | ⭐ Stars | Language | Description | Key Features |
|---|------|---------|----------|-------------|--------------|
| 1 | [**ccusage**](https://github.com/ccusage/ccusage) | 19.9k | Rust | Analyze coding agent token usage, costs, and 5-hour billing blocks from local logs with live monitoring. | 💰 Cost & token analytics · 👁 Live block monitor · 📊 Daily/session views · 🏠 100% local · 🦀 Rust |
| 2 | [**codeburn**](https://github.com/getagentseal/codeburn) | 12.1k | TypeScript | Local-first token usage and cost tracker across 37+ AI coding tools with terminal TUI and web views. | 💰 Cost breakdown · 🔌 37+ tools supported · 📊 Project & model stats · 🖥 Terminal TUI · 📜 TypeScript |
| 3 | [**Claude Code Usage Monitor**](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor) | 8.8k | Python | Real-time token, cost, and rate-limit monitor for Claude Code sessions. | 💰 Cost/usage · 👁 Real-time · 📊 Dashboard · 🐍 Python · 🖥 TUI |
| 4 | [**tokscale**](https://github.com/junhoyeo/tokscale) | 6.0k | Rust | High-performance Rust TUI and CLI for tracking token usage and costs across multiple coding agents. | 🦀 Rust · 💰 Token & cost tracking · 🤖 Multi-agent · 📊 TUI visualization · ⚡ High-performance |
| 5 | [**claude-swap**](https://github.com/realiti4/claude-swap) | 5.4k | Python | Multi-account switcher for Claude Code with automatic rate-limit rotation and a TUI usage dashboard. | 🔄 Multi-account swap · ⏱ Rate-limit rotation · 📊 Usage dashboard · 🖥 Terminal TUI · 🐍 Python |
| 6 | [**abtop**](https://github.com/graykode/abtop) | 3.9k | Rust | Htop-style TUI to monitor Claude Code and Codex sessions, tokens, and limits. | 👁 Monitoring · 💰 Token tracking · 📊 Dashboard · 🦀 Rust · 🖥 TUI |
| 7 | [**cass (Session Search)**](https://github.com/Dicklesworthstone/coding_agent_session_search) | 1.4k | Rust | Unified high-performance TUI to index and full-text search local session histories across 30+ coding agents. | 🔎 Full-text search · 🔌 30+ agents indexed · 🦀 Rust · 🖥 Fast TUI · 🏠 Local-first |
| 8 | [**Sidecar**](https://github.com/marcus/sidecar) | 1.1k | Go | Companion TUI alongside CLI agents providing diffs, file trees, conversation history, and task tracking. | 📝 Live diffs · 📂 File tree · 💬 Session history · 📋 Tasks · ⚡ Go |
| 9 | [**hermes-hud**](https://github.com/joeynyc/hermes-hud) | 953 | Python | Real-time TUI observability and activity HUD for Hermes Agent sessions. | 👁 Real-time HUD · 📊 Session telemetry · 🖥 Terminal TUI · 🐍 Python |
| 10 | [**agentacct**](https://github.com/mikehasa/agentacct) | 754 | Python | Terminal accounting tool breaking down coding agent tasks into tool calls, work steps, and token cost. | 💰 Task cost accounting · 🔍 Tool-step audit · 📊 Session reports · 🐍 Python |
| 11 | [**claude-code-filetree**](https://github.com/data-goblin/claude-code-filetree) | 558 | TypeScript | Live IDE-style file tree TUI pane highlighting every file Claude Code reads and edits in real time. | 📂 Live file tree · 👁 Read/edit tracking · 🖥 Side-pane TUI · 📜 TypeScript |
| 12 | [**models**](https://github.com/reyamira/models) | 524 | Rust | TUI and CLI for browsing models.dev pricing, benchmarks, coding agents, and AI provider status. | 📊 Benchmarks & pricing · 🟢 Provider status · 🦀 Rust · 🖥 Terminal TUI |
| 13 | [**Bridle**](https://github.com/neiii/bridle) | 443 | Rust | TUI/CLI config manager for agentic harnesses. | ⚙ Config manager · 🔌 Multi-harness (Claude, OpenCode, Copilot) · 🛠 MCP · 🦀 Rust |
| 14 | [**Contexere**](https://github.com/fajarhide/contexere) | 383 | Rust | Unified skills, API keys, and long-term memory manager for AI agents (formerly Omni). | 🧹 Context distillation · 💾 Long-term memory · 💰 Token savings · 🦀 Rust |
| 15 | [**toktrack**](https://github.com/mag123c/toktrack) | 196 | Rust | Ultra-fast Rust TUI token and cost tracker for LLM and coding agent sessions. | 🦀 Rust · 💰 Token & cost tracking · ⚡ Ultra-fast · 🖥 Terminal TUI |
| 16 | [**agf**](https://github.com/subinium/agf) | 167 | Rust | Fuzzy-find, search, and resume local coding-agent sessions across Claude, Codex, Kimi, Qwen, and more. | 🔎 Fuzzy session finder · ▶ Instant resume · 🔌 Multi-agent · 🦀 Rust |
| 17 | [**claude-esp**](https://github.com/phiat/claude-esp) | 159 | Go | Go TUI streaming Claude Code's hidden thinking, tool calls, and subagents to a separate terminal pane. | 👁 Hidden thinking stream · 🤝 Subagent tracing · 🔎 Content filters · ⚡ Go |

---

## 🦙 Local LLM & Ollama Chat TUIs

> Keyboard-first terminal interfaces for chatting with and managing local (Ollama, llama.cpp) and multi-provider LLMs.

| # | Name | ⭐ Stars | Language | Description | Key Features |
|---|------|---------|----------|-------------|--------------|
| 1 | [**AIChat**](https://github.com/sigoden/aichat) | 10.7k | Rust | All-in-one LLM CLI with an interactive chat REPL and shell assistant. | 🦀 Rust · 💬 Chat REPL · 🔌 Multi-provider · 🐚 Shell assistant · 🛠 Function tools |
| 2 | [**Elia**](https://github.com/darrenburns/elia) | 2.5k | Python | Snappy, keyboard-centric terminal UI for chatting with local and cloud LLMs. | 🐍 Python · 🖥 Keyboard-centric TUI · 🔌 Multi-provider · 🦙 Local models · 🎨 Beautiful UI |
| 3 | [**oterm**](https://github.com/ggozad/oterm) | 2.5k | Python | Terminal client for Ollama with persistent chats, tools, and MCP support. | 🐍 Python · 🦙 Ollama-native · 💬 Persistent chats · 🛠 MCP · 🖥 Textual TUI |
| 4 | [**Gollama**](https://github.com/sammcj/gollama) | 1.9k | Go | Bubble Tea TUI for listing, inspecting, running, and managing local Ollama models. *(Archived)* | 🦙 Ollama manager · 🖥 Bubble Tea TUI · 📊 VRAM & model info · ⚡ Go |
| 5 | [**MCP Client for Ollama**](https://github.com/jonigl/mcp-client-for-ollama) | 847 | Python | Terminal UI MCP client bringing Model Context Protocol tools and resources to local Ollama models. | 🦙 Ollama-native · 🛠 Full MCP support · 🏠 Local-first · 🖥 Terminal TUI · 🐍 Python |
| 6 | [**Oatmeal**](https://github.com/dustinblackman/oatmeal) | 772 | Rust | Terminal UI to chat with LLMs across backends, with editor integrations. | 🦀 Rust · 🖥 TUI · 🦙 Ollama & local · ✏ Editor integrations · 💬 Chat |
| 7 | [**Tenere**](https://github.com/pythops/tenere) | 689 | Rust | Rust TUI for chatting with LLMs including ChatGPT, llama.cpp, and Ollama. | 🦀 Rust · 🖥 TUI · 🦙 Ollama/llama.cpp · 💬 Chat · ⚡ Streaming |
| 8 | [**PAR LLAMA**](https://github.com/paulrobello/parllama) | 501 | Python | Textual TUI for Ollama and other providers with chat and model management. | 🐍 Python · 🦙 Ollama · 🖥 Textual TUI · 🔌 Multi-provider · 🛠 Model management |
| 9 | [**LlamaTerm**](https://github.com/adammpkins/llama-terminal-completion) | 194 | Go | AI terminal assistant for any OpenAI-compatible API. | 🦙 Ollama/LM Studio support · 💬 Interactive chat TUI · ⚡ Streaming · 🔌 OpenAI-compatible |

---

## 🖥 Desktop & Web Control Planes for Terminal Agents

> Open-source desktop, web, and native terminal workspaces designed to orchestrate CLI/TUI coding agents across worktrees and devices.

| # | Name | ⭐ Stars | Language | Description | Key Features |
|---|------|---------|----------|-------------|--------------|
| 1 | [**T3 Code**](https://github.com/pingdotgg/t3code) | 101.0k | TypeScript | Open-source desktop, web, and mobile control plane driving Claude Code, Codex, OpenCode, Pi, and ACP agents. | 📱 Desktop + Web + Mobile · 🤖 Multi-agent threads · 🌲 Git worktrees & PRs · 🌐 Remote access · 📜 TypeScript |
| 2 | [**Multica**](https://github.com/multica-ai/multica) | 60.5k | Go | Team workspace connecting Claude Code, Codex, Antigravity, and other CLI agents across desktop, web, and mobile. | 👥 Team workspace · 🤖 Multi-agent · 🖥 Desktop + Web + CLI · 🎛 Scriptable API · ⚡ Go |
| 3 | [**cmux**](https://github.com/manaflow-ai/cmux) | 29.2k | Swift | Open-source Ghostty-based macOS terminal with vertical tabs and notifications built for AI coding agents. | 👻 Ghostty-based · 🍎 Native macOS · 🔔 Agent notifications · 📑 Vertical workspaces · 🦅 Swift |
| 4 | [**Vibe Kanban**](https://github.com/BloopAI/vibe-kanban) | 29.0k | Rust | Kanban workspace for planning, running, and reviewing parallel Claude Code, Codex, and CLI coding agents. | 📋 Kanban board · 🤖 Multi-agent · 🌲 Worktree isolation · 📝 Diff review · 🦀 Rust |
| 5 | [**Paradev**](https://github.com/ParadevAI/Paradev) | 17.4k | TypeScript | Open-source desktop workspace for orchestrating Claude Code, Codex, OpenCode, Gemini, and Cursor agents. | 🤖 Multi-agent · 🛠 CLI & MCP control · 🌲 Workspaces · 🖥 Desktop app · 📜 TypeScript |
| 6 | [**Kun**](https://github.com/KunAgent/Kun) | 6.4k | TypeScript | Local-first cross-platform AI workbench uniting terminal agents, Git worktrees, diffs, and notebooks. | 🏠 Local-first · 🌲 Git worktrees · 🤖 Multi-agent · 📓 Code + Notebooks · 📜 TypeScript |
| 7 | [**Emdash**](https://github.com/generalaction/emdash) | 6.4k | TypeScript | Open-source desktop app for running coding agents in parallel across isolated Git worktrees locally or over SSH. | 🔀 Parallel agents · 🌲 Git worktrees · 🔐 SSH remote · 🖥 Desktop app · 📜 TypeScript |
| 8 | [**nodeterm**](https://github.com/eneskirca/nodeterm) | 2.6k | TypeScript | Node-based terminal manager placing live tmux-backed agent terminals on an infinite interactive canvas. | 🗺 Infinite canvas · 🪟 tmux-backed · 🔀 Parallel agents · 🖥 Visual workspace · 📜 TypeScript |
| 9 | [**Kandev**](https://github.com/kdlbs/kandev) | 1.3k | Go | AI Kanban and development environment to orchestrate multi-agent pipelines, review diffs, and open PRs. | 📋 Kanban & pipelines · 🤖 Multi-agent · 📝 Diff & PR review · ⚡ Go native binary |
| 10 | [**Parallel Code**](https://github.com/johannesjo/parallel-code) | 1.1k | TypeScript | Cross-vendor workspace to run Claude Code, Codex, Copilot, and other agent CLIs across parallel worktrees. | 🌲 Parallel worktrees · 🤖 Multi-vendor agents · 🌳 Merge management · 📜 TypeScript |
| 11 | [**WhipCode**](https://github.com/context-labs/whip) | 892 | Go | Fast Go coding-agent harness and native desktop workspace with provider-routable models. | ⚡ Go harness · 🔌 Provider routing · 🍎 Desktop app · 🛠 Tool-use loop |
| 12 | [**Lanes**](https://github.com/lanes-sh/app) | 285 | — | Agentic desktop workspace for running parallel CLI coding agents across worktrees and lanes. | 🎛 Parallel agents · 🖥 Orchestration · 🔌 Multi-provider · 📊 Dashboard |
| 13 | [**Mjolnir**](https://github.com/BrokkAi/mjolnir) | 143 | Go | Terminal and web control plane for ACP coding agents with durable sessions, quotas, and remote control. | 🔌 ACP native · 💾 Durable sessions · 🌐 Terminal + Web UI · 💰 Quota tracking · ⚡ Go |

---

## 🏢 Commercial & Closed-Source Terminal Agents

> Notable terminal coding agents distributed without a primary public GitHub repository (ordered alphabetically).

| Name | Vendor | Description | Key Features |
|------|--------|-------------|--------------|
| [**Amp**](https://ampcode.com) | Sourcegraph | Multi-model terminal coding agent with subagents, an Oracle reasoning mode, and remote control. | 🧠 Multi-model · 🤝 Sub-agents · 🔮 Oracle mode · 🌐 Remote control |
| [**Antigravity CLI**](https://antigravity.google) | Google | Google's agent-first terminal coding platform with multi-agent workflows and deep tool integration. | 🌟 Google official · 🤖 Multi-agent · 🛠 MCP & tools · 🖥 Terminal CLI |
| [**CodeBuddy CLI**](https://www.codebuddy.com) | Tencent Cloud | Tencent's terminal coding agent with custom subagent definitions, lifecycle hooks, and MCP extensions. | 🤖 Custom sub-agents · 🪝 Hooks · 🛠 MCP · ☁ Enterprise ready |
| [**Cortex Code CLI**](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-code) | Snowflake | Snowflake's terminal coding and data-engineering agent connected natively to Snowflake workspaces. | ❄ Snowflake native · 🗄 Data & SQL engineering · 🧠 Agentic loop · 🖥 Terminal CLI |
| [**Cursor CLI**](https://cursor.com/cli) | Anysphere | Cursor's official terminal agent with Agent/Plan/Ask modes, .cursor/rules, MCP, and headless CI support. | 📋 Plan/Ask/Agent modes · 🔌 Multi-model · 🛠 MCP & rules · 🤖 Headless CI |
| [**Kiro CLI**](https://kiro.dev/cli/) | AWS | AWS's terminal coding agent (successor to Amazon Q Developer CLI) with steering files, hooks, and sandboxes. | ☁ AWS native · 📐 Steering files · 🪝 Hooks & MCP · 🔒 Cloud sandboxes |
| [**Qoder CLI**](https://qoder.com) | Qoder | Autonomous terminal coding agent with Quest, Plan, and headless modes plus an embeddable Agent SDK. | 📋 Quest & Plan modes · 🧠 Autonomous loop · 🧩 Agent SDK · 🤖 Headless mode |
| [**Rovo Dev CLI**](https://www.atlassian.com/software/rovo-dev) | Atlassian | Atlassian's terminal coding agent tightly integrated with Jira issues, Confluence docs, and PR workflows. | 🔗 Jira & Confluence · 🌳 PR workflows · 🛡 Enterprise permissions · 🖥 Terminal CLI |

---

## 📋 Template — Add a new TUI

Want to contribute? Add your entry to [`data/tuis.json`](data/tuis.json) and open a PR:

```json
{
  "repo": "owner/repo",
  "name": "ToolName",
  "category": "coding-agents",
  "language": "Rust",
  "description": "Short one-line description.",
  "features": ["🏷 Feature 1", "🏷 Feature 2", "🏷 Feature 3"]
}
```

Valid categories: `coding-agents`, `orchestrators`, `monitoring-companions`, `local-llm-tuis`, `control-planes`.

**The README is auto-generated** — do not edit `README.md` directly. Stars and primary languages are synced automatically via GitHub Actions.

See [CONTRIBUTING.md](CONTRIBUTING.md) for full details and validation instructions.

---

## 🤖 Automation

This list self-updates every day (and whenever `data/tuis.json` changes on `main`) via [GitHub Actions](.github/workflows/update-stars.yml):

1. Reads [`data/tuis.json`](data/tuis.json) (source of truth)
2. Fetches live ⭐ counts and primary languages from the GitHub API
3. Sorts each category by stars descending (filtering to `100+` stars)
4. Regenerates and commits `README.md` automatically

---

## 🙌 Credits

Curated with ❤️ by the open-source community. Inspired by the [awesome](https://github.com/sindresorhus/awesome) list tradition.

<div align="center">

# 🧠 socratic-skills

### The Skills Manager for AI Agents

[![Tests](https://img.shields.io/github/actions/workflow/status/codes1gn/socratic-skills/tests.yml?label=tests&style=flat-square)](https://github.com/codes1gn/socratic-skills/actions)
[![Python](https://img.shields.io/badge/python-3.8%2B-blue?style=flat-square)](https://www.python.org)
[![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)](LICENSE)
[![Platforms](https://img.shields.io/badge/platforms-Cursor%20%7C%20Copilot-purple?style=flat-square)](https://github.com/codes1gn/socratic-skills)

**`sk` is to AI agent skills what `brew` is to packages.**  
One command to install, update, test, and manage all your AI agent skill packs.

[📦 Install](#installation) · [🚀 Quick Start](#quick-start) · [🌐 Website](https://codes1gn.github.io/socratic-skills) · [📖 Skills Registry](#skills-registry) · [🧪 8,400 Tests Passing](#testing)

</div>

---

## What is socratic-skills?

AI agent skills (SKILL.md files) are scattered across repos. `socratic-skills` is the meta-layer that:

- **Manages** all skill repos as git submodules (version-pinned, reproducible)
- **Installs** skills to the right platform directories with one command
- **Tests** each skill via subagent pattern matching — no live AI calls needed
- **Scales** to 8,400 parallel checks for regression testing

```
┌─────────────────────────────────────────────────────┐
│                      sk CLI                         │
│  list │ install │ install-all │ update │ test        │
└──────────────────────┬──────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
   Registry        Installer     Test Engine
   (JSON)          (pathlib)     (ThreadPool)
        │              │              │
        └──────────────┼──────────────┘
                       │
           ┌───────────┴──────────┐
           │  skills/ submodules  │
           │  agent-handoff       │
           │  arxiv-cli           │
           │  workflows           │
           │  ir-explorer         │
           └──────────────────────┘
```

---

## Skills Registry

| Skill | CLI | Description | Platforms |
|-------|-----|-------------|-----------|
| [agent-handoff](https://github.com/codes1gn/agent-handoff) | `handoff`/`resume` | Cross-session memory & handoff | Cursor, Copilot |
| [arxiv-cli](https://github.com/codes1gn/arxiv-cli) | `arxiv` | arXiv paper search & download | Cursor, Copilot |
| [workflows](https://github.com/codes1gn/workflows) | `wf` | Multi-agent workflow orchestration | Cursor, Copilot |
| [ir-explorer](https://github.com/codes1gn/ir-explorer) | `irx` | LLVM/MLIR IR visualizer | Cursor, Copilot |

---

## Installation

```bash
git clone git@github.com:codes1gn/socratic-skills.git
cd socratic-skills
pip install -e .
```

---

## Quick Start

```bash
# See all registered skills
sk list

# Install everything to Cursor + Copilot
sk install-all

# Install one skill to a specific platform
sk install arxiv-cli --platform cursor

# Find skills by keyword
sk search llvm
sk search research

# Show skill details
sk info workflows

# Run integration tests
sk test

# Run full batch subagent tests (8,400 checks)
sk test --batch
```

---

## How It Works

### Install a Skill

`sk install <skill>` copies the skill's SKILL.md to each platform's expected directory:

```
~/.cursor/skills/<skill>/SKILL.md     ← Cursor reads this
~/.copilot/skills/<skill>/SKILL.md    ← GitHub Copilot reads this
~/.claude/skills/<skill>/SKILL.md     ← Claude (future)
```

### Subagent Pattern Testing

Tests work without live AI calls. Each "subagent" is a worker thread that:
1. Reads the skill's cached SKILL.md
2. Runs regex pattern checks (structure, commands, platform mentions)
3. Reports pass/fail

```
15 scenarios × 7 checks × 8 workers × 10 runs = 8,400 total checks
```

### Git Submodule Management

All 4 skill repos are registered as git submodules. Pull the latest with:

```bash
sk update   # runs git submodule update --remote --merge
```

---

## Platform Compatibility

| Feature | GitHub Copilot | Cursor IDE |
|---------|---------------|------------|
| `sk` CLI | ✅ integrated terminal | ✅ terminal |
| Install path | `~/.copilot/skills/` | `~/.cursor/skills/` |
| Pattern tests | ✅ | ✅ |
| Batch testing | ✅ | ✅ |
| Submodule update | ✅ | ✅ |

---

## Testing

```bash
# Smoke test
python tests/run_tests.py

# Batch mode (8,400 checks)
sk test --batch
```

Expected output:
```
============================================================
socratic-skills Integration Test Harness
15 scenarios x 7 checks x 8 workers x 10 runs
Expected: 8400 checks
============================================================

Results:
  Total  : 8400
  Passed : 8400
  Failed : 0
  Rate   : 100.0%
  Time   : 0.28s

8400/8400 ALL CHECKS PASSED
```

---

## Project Structure

```
socratic-skills/
├── .gitmodules                  # git submodule config
├── skill_manager/               # Python package
│   ├── cli.py                   # sk CLI (argparse, 7 subcommands)
│   ├── registry.py              # SkillDescriptor, Registry
│   ├── installer.py             # Platform installer
│   └── tester.py                # PatternChecker, batch runner
├── skills/                      # cached SKILL.md files
│   ├── agent-handoff/SKILL.md
│   ├── arxiv-cli/SKILL.md
│   ├── workflows/SKILL.md
│   └── ir-explorer/SKILL.md
├── skills-registry.json         # skill metadata
├── tests/run_tests.py           # 8,400 check harness
├── docs/index.html              # GitHub Pages
├── SKILL.md                     # meta-skill for sk CLI
└── setup.py
```

---

## Related Projects

- [agent-handoff](https://github.com/codes1gn/agent-handoff) — session handoff
- [arxiv-cli](https://github.com/codes1gn/arxiv-cli) — arXiv research
- [workflows](https://github.com/codes1gn/workflows) — multi-agent workflows
- [ir-explorer](https://github.com/codes1gn/ir-explorer) — LLVM/MLIR visualizer

---

## License

MIT © [codes1gn](https://github.com/codes1gn)

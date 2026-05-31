# socratic-skills — PRD
## Product Requirements Document

---

## 1. Problem Statement

The AI agent skills ecosystem under `codes1gn` has grown to 4+ independent repos:
- `agent-handoff` — cross-session memory and handoff
- `arxiv-cli` — arXiv paper discovery CLI
- `workflows` — multi-agent workflow orchestration
- `ir-explorer` — LLVM/MLIR IR visualizer

Each skill is independently useful, but there is **no meta-layer** that:
1. Manages all skills as a cohesive collection (version-pinned, discoverable)
2. Installs them to the right platform directories (`~/.cursor/skills/`, `~/.copilot/skills/`, etc.)
3. Tests each skill's behavior through simulated subagent interactions
4. Allows large-scale regression testing across all skills in parallel
5. Provides a unified CLI (`sk`) for the user and AI agents to manage skills

Without this system, users must manually clone each repo, copy files to the right locations, and have no way to verify that skills work correctly after updates.

---

## 2. Goals

| ID | Goal |
|----|------|
| G1 | Single-command install of any skill to any platform |
| G2 | Git submodule management for all skills (version-pinned) |
| G3 | Integration tests for each skill via subagent pattern matching |
| G4 | Scalable batch testing: 8+ workers × 10+ runs without live AI API |
| G5 | Works on Cursor IDE and GitHub Copilot (VSCode) |
| G6 | Zero runtime dependencies (Python 3.8+ stdlib) |
| G7 | Skills registry (JSONL) for discovery and metadata |

---

## 3. Non-Goals

- Not a runtime AI engine (no LLM calls at test time — pattern matching only)
- Not a package index (not published to PyPI)
- Not a skill *authoring* tool (skills are authored in their own repos)
- Not a billing/token management system

---

## 4. User Stories

### 4.1 AI Agent
> As an AI agent (Cursor/Copilot), I want to use `sk` to install all skills so I can reference SKILL.md files without manually knowing where to copy them.

### 4.2 Developer
> As a developer, I want to run `sk test` and verify all skills still behave correctly after updating a dependency, without spinning up live AI sessions.

### 4.3 New Machine Setup
> As a user setting up a new machine, I want `sk install-all` to put all skills in the right places for both Cursor and Copilot with one command.

### 4.4 Skill Auditor
> As a skill maintainer, I want to run batch subagent tests (100+ simulated agents) to catch regressions in skill output patterns.

---

## 5. Features

### F1 — `sk` CLI
| Command | Description |
|---------|-------------|
| `sk list` | List all registered skills with status |
| `sk install <skill>` | Install skill to target platform dirs |
| `sk install-all` | Install all skills to all platforms |
| `sk update [skill]` | Pull latest from git submodule(s) |
| `sk info <skill>` | Show skill metadata and SKILL.md path |
| `sk test [skill]` | Run integration tests for skill(s) |
| `sk test --batch` | Run large-scale batch subagent tests |
| `sk search <query>` | Search skills by name/description/tag |

### F2 — Skills Registry (`skills-registry.json`)
Each entry: `{name, repo, description, platforms, version, skill_file, cli_entry}`

### F3 — Git Submodule Management
`.gitmodules` references all skill repos. `sk update` runs `git submodule update --remote`.

### F4 — Integration Test Engine
- **Pattern matching**: Parse SKILL.md sections, extract command examples, verify CLI outputs match regex patterns
- **Subagent simulation**: Each test worker acts as a "subagent" that queries the skill and verifies responses
- **Cross-skill**: Test that skill names don't conflict, SKILL.md format is consistent

### F5 — Batch Subagent Testing
- `N_WORKERS × N_RUNS` parallel test matrix
- ThreadPoolExecutor for concurrency
- Results: total/passed/failed/pass-rate/elapsed

### F6 — Platform Installer
- Cursor: `~/.cursor/skills/<skill>/SKILL.md`
- Copilot: `~/.copilot/skills/<skill>/SKILL.md`
- Claude (future): `~/.claude/skills/<skill>/SKILL.md`
- Dry-run mode: show what would be installed

### F7 — Cached SKILL.md Fixtures
Each `skills/<name>/SKILL.md` is a cached copy for offline testing. Submodule checkout updates these. Tests can run without network.

---

## 6. Tech Stack

| Component | Choice | Rationale |
|-----------|--------|-----------|
| CLI | Python argparse | Zero deps, stdlib |
| Registry format | JSON | Simple, stdlib `json` |
| Submodule mgmt | git submodules | Standard for multi-repo |
| Test concurrency | ThreadPoolExecutor | stdlib, proven |
| Pattern matching | `re` module | stdlib, sufficient |
| Install paths | `pathlib.Path` | Cross-platform |
| HTML site | Standalone HTML | No build step |

---

## 7. Skills Inventory

| Skill | Repo | CLI | SKILL.md | Platforms |
|-------|------|-----|----------|-----------|
| agent-handoff | codes1gn/agent-handoff | `handoff`, `resume` | ✅ | Cursor, Copilot |
| arxiv-cli | codes1gn/arxiv-cli | `ax` | ✅ | Cursor, Copilot |
| workflows | codes1gn/workflows | `wf` | ✅ | Cursor, Copilot |
| ir-explorer | codes1gn/ir-explorer | `irx` | ✅ | Cursor, Copilot |

---

## 8. Platform Support

| Feature | Cursor | Copilot/VSCode | Claude (future) |
|---------|--------|----------------|-----------------|
| SKILL.md install | `~/.cursor/skills/` | `~/.copilot/skills/` | `~/.claude/skills/` |
| sk CLI | ✅ terminal | ✅ integrated terminal | ✅ terminal |
| Pattern tests | ✅ | ✅ | ✅ |

---

## 9. Success Criteria

- `sk install-all` installs all 4 skills to both Cursor and Copilot dirs
- `sk test` passes 100% — 8,400 checks across 15 scenarios
- Pattern engine correctly identifies: command examples, section headings, platform tags in all 4 SKILL.md files
- `sk list` outputs consistent tabular format
- `sk search arxiv` returns arxiv-cli result within 10ms
- Zero runtime dependencies verified

---

## 10. Future Work

- `sk publish <skill>` — push skill updates back to origin
- `sk diff <skill>` — show what changed since last version
- Web registry at socratic-skills.github.io
- Cross-platform CI (Linux, macOS, Windows)
- Auto-update on skill repo push via GitHub webhook

# socratic-skills — ARCHITECTURE.md

## System Architecture

---

## 1. Overview

`socratic-skills` is a skills management system for AI agents. It has three layers:

```
┌─────────────────────────────────────────────────────────┐
│                      sk CLI                             │
│  list │ install │ install-all │ update │ test │ search  │
└────────────────────┬────────────────────────────────────┘
                     │
     ┌───────────────┼───────────────────┐
     │               │                   │
┌────▼──────┐  ┌─────▼──────┐  ┌───────▼──────┐
│ Registry  │  │ Installer  │  │ Test Engine  │
│ (JSON)    │  │ (pathlib)  │  │ (ThreadPool) │
└────┬──────┘  └─────┬──────┘  └───────┬──────┘
     │               │                 │
     └───────────────┼─────────────────┘
                     │
          ┌──────────▼──────────┐
          │  skills/ directory  │
          │  ┌───────────────┐  │
          │  │ agent-handoff │  │
          │  │ arxiv-cli     │  │
          │  │ workflows     │  │
          │  │ ir-explorer   │  │
          │  └───────────────┘  │
          └─────────────────────┘
```

---

## 2. Component Breakdown

### 2.1 `skill_manager/cli.py` — `sk` CLI Entry Point
- argparse with 7 subcommands: list, install, install-all, update, info, test, search
- Reads `skills-registry.json` for skill metadata
- Delegates to `registry.py`, `installer.py`, `tester.py`

### 2.2 `skill_manager/registry.py` — Skills Registry
- Loads `skills-registry.json` (list of skill descriptors)
- Provides: `list_skills()`, `get_skill(name)`, `search_skills(query)`
- SkillDescriptor dataclass: `{name, repo, description, platforms, version, skill_file, cli_entry, tags}`

### 2.3 `skill_manager/installer.py` — Platform Installer
- `install(skill, platform)` — copies SKILL.md + data files to platform dir
- Supported platforms: `cursor`, `copilot`, `claude`
- Platform paths:
  ```
  cursor:  ~/.cursor/skills/<skill>/SKILL.md
  copilot: ~/.copilot/skills/<skill>/SKILL.md
  claude:  ~/.claude/skills/<skill>/SKILL.md
  ```
- `install_all(platforms)` — installs all registered skills
- Dry-run: prints actions without executing

### 2.4 `skill_manager/tester.py` — Integration Test Engine
- `PatternChecker` — regex-based SKILL.md pattern verification
- `SubagentWorker` — simulates one "subagent" executing a skill scenario
- `run_tests(skills, n_workers, n_runs)` — ThreadPoolExecutor batch runner
- Returns `TestResult(total, passed, failed, errors, elapsed)`

### 2.5 `skills-registry.json` — Registry File
```json
[
  {
    "name": "agent-handoff",
    "repo": "https://github.com/codes1gn/agent-handoff",
    "description": "Cross-session memory and handoff for AI agents",
    "platforms": ["cursor", "copilot"],
    "version": "1.0.0",
    "skill_file": "skills/agent-handoff/SKILL.md",
    "cli_entry": null,
    "tags": ["memory", "handoff", "session"]
  },
  ...
]
```

### 2.6 `skills/<name>/SKILL.md` — Cached Skill Files
- Checked-in copies of each skill's SKILL.md for offline testing
- Updated via `sk update` which runs `git submodule update --remote` then re-copies
- Source of truth for pattern tests

---

## 3. Data Flow

### `sk install arxiv-cli --platform cursor`
```
sk CLI
  └── Registry.get_skill("arxiv-cli")
        └── SkillDescriptor{skill_file="skills/arxiv-cli/SKILL.md", ...}
  └── Installer.install(descriptor, platform="cursor")
        └── src = skills/arxiv-cli/SKILL.md
        └── dst = ~/.cursor/skills/arxiv-cli/SKILL.md
        └── shutil.copy2(src, dst)
        └── print: "✓ Installed arxiv-cli → ~/.cursor/skills/arxiv-cli/"
```

### `sk test arxiv-cli`
```
sk CLI
  └── Tester.run_scenario(skill="arxiv-cli")
        └── load skills/arxiv-cli/SKILL.md
        └── PatternChecker.check_structure(content)
              ├── has "## Quick Start" section?
              ├── has command examples (```bash blocks)?
              ├── has platform table?
              └── word count ≥ 200?
        └── PatternChecker.check_commands(content)
              ├── ax search mentioned?
              ├── ax abstract mentioned?
              └── --format flag documented?
        └── PatternChecker.check_cross_compatibility(all_skills)
              └── no duplicate command names across skills
```

### `sk test --batch`
```
sk CLI
  └── Tester.batch_test(n_workers=8, n_runs=10)
        └── tasks = [15 scenarios × 8 workers × 10 runs]
        └── ThreadPoolExecutor(max_workers=8)
              └── each worker: run_scenario_once(scenario)
              └── aggregate: total/passed/failed/elapsed
```

---

## 4. Pattern Matching Engine

The **PatternChecker** checks SKILL.md files using regex patterns. No LLM needed.

```
SKILL.md content
      │
      ▼
┌─────────────────────────────────────────────┐
│           PatternChecker                    │
│                                             │
│  check_structure()                          │
│    re.search(r"## Quick Start", content)    │
│    re.search(r"```bash", content)           │
│    re.search(r"\| .* \|", content)          │
│    len(content.split()) >= 200              │
│                                             │
│  check_commands()                           │
│    for each skill → expected_patterns[]     │
│    re.search(pattern, content)              │
│                                             │
│  check_platform()                           │
│    "Cursor" in content                      │
│    "Copilot" in content                     │
└─────────────────────────────────────────────┘
      │
      ▼
TestResult(passed, failed, errors)
```

"Subagent simulation" = each ThreadPoolExecutor worker acts as an independent agent running a scenario on a skill. Workers are stateless — they read the cached SKILL.md, run checks, return results. This mirrors how real agents would behave: load SKILL.md, try commands, verify outputs.

---

## 5. Directory Structure

```
socratic-skills/
├── .gitmodules                   # submodule config for all 4 skill repos
├── .gitignore
├── .github/
│   └── workflows/
│       ├── tests.yml             # CI: Python 3.9/3.11/3.12
│       └── pages.yml             # GitHub Pages deploy
├── skill_manager/
│   ├── __init__.py               # version 1.0.0
│   ├── __main__.py               # entry point
│   ├── cli.py                    # sk CLI (argparse, 7 subcommands)
│   ├── registry.py               # SkillDescriptor, Registry
│   ├── installer.py              # Platform installer
│   └── tester.py                 # PatternChecker, SubagentWorker, batch runner
├── skills/
│   ├── agent-handoff/
│   │   └── SKILL.md              # cached copy
│   ├── arxiv-cli/
│   │   └── SKILL.md
│   ├── workflows/
│   │   └── SKILL.md
│   └── ir-explorer/
│       └── SKILL.md
├── skills-registry.json          # skill metadata registry
├── tests/
│   ├── run_tests.py              # 15 scenarios × 7 checks × 8 workers × 10 runs
│   └── fixtures/
│       ├── mock-skill-a.md       # minimal valid SKILL.md
│       └── mock-skill-b.md       # SKILL.md with edge cases
├── docs/
│   └── index.html                # GitHub Pages site
├── PRD.md
├── ARCHITECTURE.md
├── SKILL.md                      # meta-skill for the sk CLI itself
├── README.md
├── setup.py
├── requirements.txt
└── LICENSE
```

---

## 6. Design Decisions

### D1: Cached SKILL.md files (not live submodule checkout)
**Decision**: Check in cached copies of SKILL.md under `skills/<name>/SKILL.md`.
**Rationale**: Tests must run in CI without `git submodule update --init` (which requires network + SSH keys). Cached copies make tests hermetic and fast. `sk update` syncs them when the user wants fresh content.

### D2: Pattern matching, not LLM calls
**Decision**: All tests use regex pattern matching, not live AI agent calls.
**Rationale**: LLM calls are non-deterministic, slow (~seconds each), require API keys, and cost money. Pattern matching is deterministic, fast (<1ms each), and works in any CI environment. The "subagent simulation" metaphor means "run checks as if you were an agent reading the skill" — not an actual LLM.

### D3: JSON registry, not YAML
**Decision**: `skills-registry.json` instead of `skills-registry.yaml`.
**Rationale**: Python's `json` module is stdlib. YAML requires `pyyaml` (external dep). JSON is sufficient for skill metadata.

### D4: `sk` CLI name
**Decision**: Single letter `sk` (analogous to `apt`, `brew`, `npm`).
**Rationale**: Memorable, fast to type, follows Unix convention for package managers.

### D5: Platform-aware install paths
**Decision**: Separate install targets for cursor/copilot/claude.
**Rationale**: Each platform has a different directory convention. The installer knows all paths. Users can `sk install-all --platform copilot` to only install to Copilot dirs.

---

## 7. Test Scenario Plan (15 scenarios)

| # | Scenario | What it checks |
|---|----------|----------------|
| 01 | registry-load | JSON loads, all 4 skills present |
| 02 | registry-search | search returns correct results |
| 03 | registry-fields | all required fields present |
| 04 | installer-paths | platform path construction correct |
| 05 | installer-dryrun | dry-run prints without writing |
| 06 | skill-agent-handoff | SKILL.md structure + command patterns |
| 07 | skill-arxiv-cli | SKILL.md structure + ax commands |
| 08 | skill-workflows | SKILL.md structure + wf commands |
| 09 | skill-ir-explorer | SKILL.md structure + irx commands |
| 10 | pattern-checker-structure | section headings detected |
| 11 | pattern-checker-commands | bash blocks extracted |
| 12 | pattern-checker-platform | Cursor/Copilot mentions |
| 13 | cross-skill-compat | no duplicate command names |
| 14 | cli-list-command | `sk list` formatted output |
| 15 | meta-skill-md | SKILL.md for sk itself |

Total: **15 × 7 × 8 × 10 = 8,400 checks**

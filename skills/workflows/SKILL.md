# /workflows — Multi-Agent Workflow Orchestration for Cursor & GitHub Copilot

Replicate Claude Code's powerful workflow system for Cursor IDE and GitHub Copilot. Define multi-phase, multi-agent workflows in YAML. Run them with `wf`.

---

## Quick Start

```bash
wf list           # see all available workflows
wf run deep-research "your topic"
wf status         # check current run status
wf create my-workflow "description"
```

## Built-in Workflows

| Workflow | Command | Description |
|----------|---------|-------------|
| deep-research | `wf run deep-research <topic>` | Fan-out web research + cited report |
| code-review | `wf run code-review [path]` | 5-specialist parallel code review |
| bug-sweep | `wf run bug-sweep [path]` | Whole-codebase parallel bug hunt |
| plan | `wf run plan <goal>` | Multi-angle planning + adversarial review |
| migration | `wf run migration <task>` | Incremental parallel codebase migration |
| batch | `wf run batch <task> --items ...` | Run any task across items in parallel |

## Built-in Sub-Agents

| Agent | Model | Tools | Description |
|-------|-------|-------|-------------|
| explore | Haiku | read-only | Fast codebase mapping |
| plan | Sonnet | read-only | Planning and architecture |
| review | Sonnet | read-only | Code review specialist |
| general | Sonnet | all | Full-capability task execution |

---

## CLI Reference (`wf`)

```bash
wf run <workflow-name> [query...] [--var KEY=VALUE] [--dry-run] [-v]
wf list
wf status
wf create <name> [description]
```

---

## Workflow YAML Schema

```yaml
name: my-workflow
description: What it does
version: 1.0.0
max_parallel_agents: 8
max_total_agents: 100

phases:
  - name: phase-name
    agents: N
    parallel: true|false
    depends_on: [phase1]
    prompt_template: |
      Your prompt here. Use {{query}} for the main input.
```

---

## Platform Compatibility

| Feature | GitHub Copilot | Cursor IDE | Claude Code |
|---------|---------------|------------|-------------|
| Workflow YAML | ✅ via `wf` CLI | ✅ via `wf` CLI | Native JS |
| Parallel agents | ✅ ThreadPoolExecutor | ✅ ThreadPoolExecutor | Native |
| Sub-agents | ✅ `.github/copilot/agents/` | ✅ `.cursor/agents/` | `.claude/agents/` |
| Max parallel | 16 | 16 | 16 |

---

## Installation

```bash
cd workflows
pip install -e .
wf list
```

## File Locations

```
~/.copilot/skills/workflows/SKILL.md   # Copilot
~/.cursor/skills/workflows/SKILL.md    # Cursor
```

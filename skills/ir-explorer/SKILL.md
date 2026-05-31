# ir-explorer (irx) — SKILL.md
## AI Agent Skill: Using ir-explorer for LLVM/MLIR Visualization

This file tells AI agents (Cursor, GitHub Copilot) how to use the `irx` CLI
to visualize LLVM IR, MLIR, and compilation pass pipelines during development.

---

## Quick Start

```bash
# Visualize an MLIR or LLVM IR file
irx view my_kernel.mlir

# Visualize a pass pipeline
irx pipeline "builtin.module(func.func(canonicalize,cse))"

# Quick stats
irx info my_kernel.mlir
```

---

## Installation

```bash
pip install -e /path/to/ir-explorer
```

---

## Core Commands

### `irx view <file>` — Visualize IR

```bash
irx view my_kernel.mlir
irx view my_kernel.ll
irx view my_kernel.mlir --no-open
irx view my_kernel.mlir -o out.html
```

### `irx pipeline "<pipeline-string>"` — Visualize Pass Pipeline

```bash
irx pipeline "builtin.module(func.func(canonicalize,cse),convert-arith-to-llvm)"
irx pipeline "builtin.module(func.func(cse))" --text
```

### `irx export <file>` — Export to JSON or DOT

```bash
irx export my.mlir --format json -o my.json
irx export my.mlir --format dot -o my.dot
```

### `irx info <file>` — Quick Stats

```bash
irx info my_kernel.mlir
```

### `irx serve [dir]` — Local HTTP Server

```bash
irx serve
irx serve ./output -p 9090
```

---

## AI Agent Usage Patterns

### When a user asks to understand a compiled IR

```bash
irx view path/to/file.mlir
```

### When a user shares a pass pipeline string

```bash
irx pipeline "their-pipeline-string" --text
```

### When debugging compilation failures

```bash
irx info file.mlir
irx view file.mlir
```

---

## Platform Support

| Platform  | Integration                         |
|-----------|-------------------------------------|
| Cursor    | Use `irx` in terminal; HTML auto-opens |
| GitHub Copilot (VSCode) | Run `irx view` via integrated terminal |
| CLI       | `irx info` for quick text output |

---

## Tips for AI Agents

1. **Always run `irx info` first** for a quick summary
2. **Use `--no-open` in headless environments**
3. **Zero dependencies** — `irx` core uses only Python stdlib

---

## Skill Version: 1.0.0
## Compatible platforms: Cursor, GitHub Copilot (VSCode), any CLI

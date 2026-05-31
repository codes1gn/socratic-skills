# arxiv-cli — Agent Skill File

**Skill:** `arxiv-cli`  
**Version:** 1.0.0  
**Platforms:** GitHub Copilot (VS Code), Cursor IDE  
**Install:** `pip install arxiv-cli` or `pip install git+https://github.com/codes1gn/arxiv-cli`

---

## Quick Start

```bash
# Search arXiv papers
arxiv search "attention mechanism" --json

# Get recent papers
arxiv recent cs.LG --days 7 --json

# Get paper by ID
arxiv get 1706.03762 --json

# Download PDF
arxiv download 1706.03762 --out ./papers/
```

---

## What This Skill Teaches

This skill teaches AI agents (Copilot, Cursor) how to:
1. Search arXiv papers from the terminal
2. Retrieve paper details by ID
3. Download PDFs locally
4. Parse JSON output for further processing
5. Build research workflows combining multiple commands

---

## Activation

After installing, the CLI is available as the `arxiv` command.

**Verify installation:**
```bash
arxiv --version
# Output: arxiv-cli 1.0.0
```

---

## Command Reference

### 1. `arxiv search` — Search papers by query

```bash
# Basic search (human-readable output)
arxiv search "attention mechanism"

# JSON output (PREFERRED for agent use)
arxiv search "attention mechanism" --limit 10 --json
```

### 2. `arxiv recent` — Recent papers in a category

```bash
arxiv recent cs.LG
arxiv recent cs.AI --days 3 --limit 10
arxiv recent cs.CV --days 7 --limit 20 --json
```

### 3. `arxiv get` — Get paper by ID

```bash
arxiv get 1706.03762 --json
```

### 4. `arxiv download` — Download PDF

```bash
arxiv download 1706.03762 --out ./papers/
```

---

## Agent Rules

1. **Always use `--json` flag** in agent workflows
2. **Check for empty results** — `[]` means no papers found
3. **Use `id` field for follow-up** commands
4. **No API key required** — arXiv is fully open access

---

## Platform Compatibility

| Feature | GitHub Copilot | Cursor IDE |
|---------|---------------|------------|
| arxiv search | ✅ | ✅ |
| arxiv recent | ✅ | ✅ |
| arxiv get | ✅ | ✅ |
| arxiv download | ✅ | ✅ |

## Installation

```bash
pip install arxiv-cli
```

Add to `.github/copilot-instructions.md`:
```markdown
Use `arxiv search`, `arxiv recent`, `arxiv get`, `arxiv download` commands.
Always use `--json` flag for machine-readable output.
```

# mock-skill-b — Edge Case SKILL.md

## Quick Start

Skill with edge cases: unicode, special chars, long lines.

```bash
mock-b --json
mock-b search "query with spaces"
mock-b --limit 100
```

## Commands

| Command | Description | Platform |
|---------|-------------|----------|
| `mock-b --json` | JSON output | Cursor, Copilot |
| `mock-b search` | Search items | Cursor, Copilot |

## Platform Compatibility

| Feature | GitHub Copilot | Cursor IDE |
|---------|---------------|------------|
| Full support | ✅ | ✅ |
| JSON output | ✅ | ✅ |

## Edge Cases Covered

- Unicode: 你好 αβγ δεζ
- Long lines: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
- Nested code blocks
- Tables with many columns

```bash
# Multi-line bash example
mock-b search "first query" \
  --limit 10 \
  --json
```

This skill is compatible with Cursor and Copilot.
It handles edge cases in pattern matching gracefully.

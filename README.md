# Learn Claude — Developer Reference

Everything a developer needs to know about Claude, from first API call to advanced features.

---

## Table of Contents

| # | Topic | What's Inside |
|---|-------|---------------|
| 01 | [Getting Started](./01-getting-started/README.md) | API key, SDKs, first message |
| 02 | [Models](./02-models/README.md) | Opus, Sonnet, Haiku — when to use what |
| 03 | [API Basics](./03-api-basics/README.md) | Messages API, tokens, roles, system prompts |
| 04 | [Features](./04-features/README.md) | Tool use, streaming, vision, files, citations, caching |
| 05 | [Claude Code](./05-claude-code/README.md) | The CLI, hooks, MCP servers, shortcuts |
| 06 | [Prompt Engineering](./06-prompt-engineering/README.md) | Techniques, patterns, best practices |
| 07 | [Advanced](./07-advanced/README.md) | Extended thinking, Batches API, Computer use |
| — | [Examples](./examples/) | Runnable Python & JS code samples |

---

## Quick Start (30 seconds)

```bash
pip install anthropic
export ANTHROPIC_API_KEY=sk-ant-...
```

```python
import anthropic

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude!"}]
)
print(message.content[0].text)
```

---

## Current Model IDs (June 2026)

| Model | ID | Best For |
|-------|----|----------|
| Claude Opus 4.8 | `claude-opus-4-8` | Complex reasoning, research |
| Claude Sonnet 4.6 | `claude-sonnet-4-6` | Balanced — daily workhorse |
| Claude Haiku 4.5 | `claude-haiku-4-5-20251001` | Speed, cost-sensitive tasks |

---

## Official Links

- [Anthropic Docs](https://docs.anthropic.com)
- [API Reference](https://docs.anthropic.com/en/api)
- [Claude Code Docs](https://docs.anthropic.com/en/docs/claude-code)
- [Anthropic GitHub](https://github.com/anthropics)
- [Cookbook (examples)](https://github.com/anthropics/anthropic-cookbook)

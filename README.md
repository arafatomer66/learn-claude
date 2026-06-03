# Learn Claude

> A complete developer reference for building with Claude — Anthropic's AI.  
> From your first API call to advanced agentic systems, everything in one place.

---

## Who is this for?

If you are a developer who wants to:
- Understand what Claude can do and which model to use
- Make your first API call and build from there
- Learn features like tool use, streaming, vision, and prompt caching
- Use Claude Code (the CLI) effectively in your workflow
- Write prompts that actually work
- Build agentic systems with computer use and extended thinking

— this is for you.

No fluff. Just clear explanations and real code.

---

## What's inside

| Section | What you'll learn |
|---------|------------------|
| [01 · Getting Started](./01-getting-started/README.md) | API key setup, SDK install, first message, multi-turn conversations |
| [02 · Models](./02-models/README.md) | Opus, Sonnet, Haiku — capabilities, context windows, when to use each |
| [03 · API Basics](./03-api-basics/README.md) | Messages API, system prompts, roles, tokens, stop reasons, error handling |
| [04 · Features](./04-features/README.md) | Tool use, streaming, vision, Files API, citations, prompt caching |
| [05 · Claude Code](./05-claude-code/README.md) | The official CLI — slash commands, hooks, MCP servers, CLAUDE.md, settings |
| [06 · Prompt Engineering](./06-prompt-engineering/README.md) | XML tags, chain-of-thought, few-shot examples, output formatting, pitfalls |
| [07 · Advanced](./07-advanced/README.md) | Extended thinking, Batches API (50% cheaper), Computer use |
| [08 · Claude Tools](./08-claude-tools/README.md) | Built-in operator tools: computer, text editor, bash, web search |

---

## Quick start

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

That's it. You're talking to Claude.

---

## Current models (2026)

| Model | ID | Best for |
|-------|----|---------|
| Claude Opus 4.8 | `claude-opus-4-8` | Complex reasoning, research, nuanced writing |
| Claude Sonnet 4.6 | `claude-sonnet-4-6` | Balanced — the everyday workhorse |
| Claude Haiku 4.5 | `claude-haiku-4-5-20251001` | Speed, cost-sensitive, high-volume tasks |

All models support a **200K token** context window.

---

## Code examples

Ready-to-copy examples in both Python and JavaScript:

```
examples/
├── python/
│   ├── 01_hello_claude.py       ← basic message + multi-turn
│   ├── 02_streaming.py          ← stream tokens in real time
│   ├── 03_tool_use.py           ← give Claude functions to call
│   ├── 04_vision.py             ← send images to Claude
│   ├── 05_prompt_caching.py     ← cache large contexts (90% cost savings)
│   ├── 06_extended_thinking.py  ← Claude reasons before answering
│   └── 07_computer_use.py       ← agent that controls a GUI
└── javascript/
    ├── 01_hello_claude.js
    ├── 02_streaming.js
    ├── 03_tool_use.js
    └── 04_vision.js
```

---

## Where to go next

- [Anthropic Docs](https://docs.anthropic.com) — official reference
- [API Reference](https://docs.anthropic.com/en/api) — every endpoint and parameter
- [Claude Code Docs](https://docs.anthropic.com/en/docs/claude-code) — full CLI documentation
- [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook) — more worked examples
- [Anthropic GitHub](https://github.com/anthropics) — SDKs, quickstarts, open source

---

## Suggested reading path

**New to Claude?**  
01 Getting Started → 02 Models → 03 API Basics → 04 Features

**Building a chatbot or assistant?**  
03 API Basics → 04 Features (tool use + streaming) → 06 Prompt Engineering

**Using Claude Code daily?**  
05 Claude Code → 06 Prompt Engineering

**Building an autonomous agent?**  
04 Features (tool use) → 07 Advanced → 08 Claude Tools

---

*Built for developers, by a developer learning Claude.*

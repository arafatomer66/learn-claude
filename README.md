<div align="center">

# Learn Claude

**The complete developer reference for building with Claude — Anthropic's AI.**

From your first API call to advanced agentic systems.

<br>

[![Anthropic](https://img.shields.io/badge/Powered%20by-Anthropic-orange?style=flat-square)](https://anthropic.com)
[![Models](https://img.shields.io/badge/Models-Opus%20%7C%20Sonnet%20%7C%20Haiku-blue?style=flat-square)](./02-models/README.md)
[![Python](https://img.shields.io/badge/Python-examples-3776AB?style=flat-square&logo=python&logoColor=white)](./examples/python)
[![JavaScript](https://img.shields.io/badge/JavaScript-examples-F7DF1E?style=flat-square&logo=javascript&logoColor=black)](./examples/javascript)
[![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)](LICENSE)

<br>

</div>

---

## Who is this for?

This repo is for developers who are **new to Claude** or want a single place to reference everything — no scattered tabs, no hunting through docs.

Whether you're building a chatbot, an AI agent, a CLI tool, or just exploring what Claude can do — start here.

---

## What's covered

| # | Section | What you'll learn |
|---|---------|------------------|
| 01 | [Getting Started](./01-getting-started/README.md) | API keys, SDK install, first message, multi-turn chat |
| 02 | [Models](./02-models/README.md) | Opus vs Sonnet vs Haiku — what each is for, context windows |
| 03 | [API Basics](./03-api-basics/README.md) | Messages API, system prompts, tokens, stop reasons, error handling |
| 04 | [Features](./04-features/README.md) | Tool use, streaming, vision, Files API, citations, prompt caching |
| 05 | [Claude Code](./05-claude-code/README.md) | The official CLI — hooks, MCP servers, slash commands, CLAUDE.md |
| 06 | [Prompt Engineering](./06-prompt-engineering/README.md) | XML tags, chain-of-thought, few-shot, output formatting |
| 07 | [Advanced](./07-advanced/README.md) | Extended thinking, Batches API (50% cheaper), Computer use |
| 08 | [Claude Tools](./08-claude-tools/README.md) | Built-in tools: computer, text editor, bash, web search |

---

## Quickstart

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

## Models at a glance

| Model | ID | Use when |
|-------|----|---------|
| **Opus 4.8** | `claude-opus-4-8` | You need the best reasoning, complex analysis |
| **Sonnet 4.6** | `claude-sonnet-4-6` | Everyday tasks — the right balance of speed & quality |
| **Haiku 4.5** | `claude-haiku-4-5-20251001` | High volume, real-time, cost-sensitive workloads |

> All models support a **200,000 token** context window.

---

## Code examples

```
examples/
├── python/
│   ├── 01_hello_claude.py        basic message + multi-turn
│   ├── 02_streaming.py           stream tokens in real time
│   ├── 03_tool_use.py            give Claude functions to call
│   ├── 04_vision.py              send images to Claude
│   ├── 05_prompt_caching.py      cache large contexts — 90% cost savings
│   ├── 06_extended_thinking.py   Claude reasons before answering
│   └── 07_computer_use.py        agent that controls a GUI
└── javascript/
    ├── 01_hello_claude.js
    ├── 02_streaming.js
    ├── 03_tool_use.js
    └── 04_vision.js
```

---

## Where to start

**New to Claude?**
> `01 Getting Started` → `02 Models` → `03 API Basics`

**Building a chatbot or assistant?**
> `03 API Basics` → `04 Features` → `06 Prompt Engineering`

**Using Claude Code daily?**
> `05 Claude Code` → `06 Prompt Engineering`

**Building an autonomous agent?**
> `04 Features (tool use)` → `07 Advanced` → `08 Claude Tools`

---

## Official resources

- [Anthropic Docs](https://docs.anthropic.com) — full platform documentation
- [API Reference](https://docs.anthropic.com/en/api) — every endpoint and parameter
- [Claude Code Docs](https://docs.anthropic.com/en/docs/claude-code) — CLI reference
- [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook) — more examples
- [Anthropic GitHub](https://github.com/anthropics) — SDKs and open source

---

<div align="center">

Built for developers learning Claude.

</div>

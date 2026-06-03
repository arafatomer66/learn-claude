# 02 — Claude Models

## Current Model Lineup (2026)

| Model | ID | Context Window | Best For |
|-------|----|----------------|----------|
| **Claude Opus 4.8** | `claude-opus-4-8` | 200K tokens | Complex reasoning, research, nuanced writing |
| **Claude Sonnet 4.6** | `claude-sonnet-4-6` | 200K tokens | Balanced — the everyday workhorse |
| **Claude Haiku 4.5** | `claude-haiku-4-5-20251001` | 200K tokens | Speed, high-volume, cost-sensitive tasks |

---

## When to Pick Each Model

### Opus 4.8 — Use when quality is non-negotiable
- Multi-step reasoning chains
- Legal/medical/scientific document analysis
- Complex coding tasks (architecture, debugging large codebases)
- Tasks where you need the model to think deeply before answering
- Fine-grained instruction following

### Sonnet 4.6 — Your default choice
- Everyday chat and Q&A
- Code generation and review
- Summarization and rewriting
- Most agentic workflows
- When you want a good balance of speed, cost, and quality

### Haiku 4.5 — Use when throughput and cost matter
- Real-time autocomplete or suggestions
- Classification, tagging, routing tasks
- High-volume pipelines (thousands of requests/hour)
- Simple extraction (pull structured data from text)
- Chatbot first-response layer before escalating to Sonnet/Opus

---

## Model IDs in Code

```python
import anthropic

MODELS = {
    "opus":   "claude-opus-4-8",
    "sonnet": "claude-sonnet-4-6",
    "haiku":  "claude-haiku-4-5-20251001",
}

client = anthropic.Anthropic()

# Choose based on task complexity
def pick_model(task_complexity: str) -> str:
    return {
        "high":   MODELS["opus"],
        "medium": MODELS["sonnet"],
        "low":    MODELS["haiku"],
    }[task_complexity]
```

---

## Context Window Deep Dive

All Claude 4.x models support **200,000 token** context windows.

```
200,000 tokens ≈
  - ~150,000 words
  - ~500 pages of text
  - A full novel + your system prompt + conversation history
```

**Counting tokens before sending:**
```python
client = anthropic.Anthropic()

result = client.messages.count_tokens(
    model="claude-sonnet-4-6",
    messages=[{"role": "user", "content": "Hello!"}]
)
print(result.input_tokens)  # 10
```

---

## Output Token Limits

`max_tokens` caps how much Claude generates in one response. It does NOT affect how much input you can send.

```python
# Short answer
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=128,   # brief response
    messages=[{"role": "user", "content": "What is 2+2?"}]
)

# Long document generation
response = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=8192,  # up to 8K output tokens
    messages=[{"role": "user", "content": "Write a detailed report on..."}]
)
```

Maximum output tokens varies by model — check the [API docs](https://docs.anthropic.com/en/docs/about-claude/models) for the latest limits.

---

## Versioning Note

Anthropic uses `major.minor` naming (e.g., `4.6`, `4.8`). Model IDs are pinned — the same ID always returns the same model version, so your production prompts won't change behavior unless you upgrade deliberately.

---

## Next: [API Basics →](../03-api-basics/README.md)

# Prompt Caching

Prompt caching lets Anthropic cache expensive parts of your prompt. On cache hits you pay ~10% of the normal input token price and get significantly lower latency.

---

## When to Use It

Cache anything that stays the same across many requests:
- Long system prompts with instructions
- Large reference documents (docs, codebases, knowledge bases)
- Few-shot examples
- Tool definitions

---

## How It Works

Add `"cache_control": {"type": "ephemeral"}` to the last content block you want cached. Everything **up to and including** that block is cached.

Cache lifetime: **5 minutes** (resets on each cache hit).

Minimum cacheable size: **1024 tokens** (Sonnet/Opus) or **2048 tokens** (Haiku).

---

## Basic Example — System Prompt Caching

```python
import anthropic

client = anthropic.Anthropic()

LARGE_DOCUMENT = "... (your 10,000 word document here) ..."

# First call — cache MISS, full price
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    system=[
        {
            "type": "text",
            "text": LARGE_DOCUMENT,
            "cache_control": {"type": "ephemeral"},  # ← mark for caching
        }
    ],
    messages=[{"role": "user", "content": "Summarize the key points."}]
)
print("Cache created:", response.usage.cache_creation_input_tokens)

# Second call — cache HIT, 10% cost
response2 = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    system=[
        {
            "type": "text",
            "text": LARGE_DOCUMENT,
            "cache_control": {"type": "ephemeral"},
        }
    ],
    messages=[{"role": "user", "content": "What are the risks mentioned?"}]
)
print("Cache hit tokens:", response2.usage.cache_read_input_tokens)
```

---

## Caching in Conversations

Cache the system prompt + early conversation turns:

```python
system_prompt = "You are a code review assistant. " + "..." * 500  # long prompt

# Turn 1
messages = [{"role": "user", "content": "Review this PR: ..."}]
r1 = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    system=[{"type": "text", "text": system_prompt, "cache_control": {"type": "ephemeral"}}],
    messages=messages,
)
messages.append({"role": "assistant", "content": r1.content})

# Turn 2 — system prompt is cached, so it's cheap
messages.append({"role": "user", "content": "What's the most critical issue?"})
r2 = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    system=[{"type": "text", "text": system_prompt, "cache_control": {"type": "ephemeral"}}],
    messages=messages,
)
```

---

## Multiple Cache Breakpoints

You can have up to **4** cache breakpoints per request:

```python
system=[
    {"type": "text", "text": company_docs,    "cache_control": {"type": "ephemeral"}},
    {"type": "text", "text": product_catalog, "cache_control": {"type": "ephemeral"}},
    {"type": "text", "text": dynamic_context},  # ← not cached (changes each call)
]
```

---

## Usage Fields for Caching

```python
response.usage.input_tokens               # total input tokens billed
response.usage.cache_creation_input_tokens  # tokens written to cache (full price)
response.usage.cache_read_input_tokens      # tokens read from cache (10% price)
```

---

## Pricing Summary

| Token Type | Price (relative) |
|-----------|-----------------|
| Normal input tokens | 1× |
| Cache creation tokens | 1.25× (one-time write cost) |
| Cache read tokens | 0.1× (90% savings!) |

---

## Best Practices

1. Put the longest, most static content first — cache it
2. Put dynamic per-user content last — don't cache it
3. Cache creation is slightly more expensive — only cache if you'll reuse it 3+ times
4. Monitor `cache_read_input_tokens` to confirm your caching is working

# 03 — API Basics

## The Messages API

The core endpoint is `POST /v1/messages`. Every call you make — chat, tool use, vision — goes through this single endpoint.

```
POST https://api.anthropic.com/v1/messages
Headers:
  x-api-key: YOUR_KEY
  anthropic-version: 2023-06-01
  content-type: application/json
```

---

## Anatomy of a Request

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-6",   # required: which model
    max_tokens=1024,              # required: output cap
    system="You are a pirate.",  # optional: system prompt
    messages=[                   # required: conversation history
        {"role": "user",      "content": "Tell me a joke."},
        {"role": "assistant", "content": "Why did the ship sink?"},
        {"role": "user",      "content": "Why?"},
    ]
)
```

### Key Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | ✅ | Model ID |
| `max_tokens` | int | ✅ | Max output tokens (1–8192+) |
| `messages` | list | ✅ | Alternating user/assistant turns |
| `system` | string | ❌ | System prompt |
| `temperature` | float | ❌ | 0.0–1.0 (default 1.0) |
| `top_p` | float | ❌ | Nucleus sampling |
| `stop_sequences` | list | ❌ | Stop generating at these strings |
| `stream` | bool | ❌ | Enable streaming (see features) |
| `metadata` | dict | ❌ | `user_id` for abuse detection |

---

## The System Prompt

The system prompt sets Claude's persona, constraints, and context. It is processed before any user messages.

```python
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=512,
    system="""You are a senior Python engineer. 
Rules:
- Only output code, no prose.
- Always include type hints.
- Never use global variables.""",
    messages=[{"role": "user", "content": "Write a function to reverse a string."}]
)
```

**Tips:**
- Put long documents / context at the top of the system prompt for best caching
- Be explicit — Claude follows instructions literally
- Use XML tags to separate distinct sections: `<rules>`, `<examples>`, `<context>`

---

## Message Roles

Conversations alternate strictly between `user` and `assistant`:

```python
messages = [
    {"role": "user",      "content": "Hi"},           # ← must start with user
    {"role": "assistant", "content": "Hello!"},        # ← Claude's prior reply
    {"role": "user",      "content": "How are you?"},  # ← next user turn
]
```

Rules:
- First message must be `role: "user"`
- Roles must alternate — no two user or two assistant messages in a row
- You can prefill Claude's response by ending with `role: "assistant"`

### Prefilling the Response

```python
messages = [
    {"role": "user",      "content": "Answer in JSON only. What is the capital of France?"},
    {"role": "assistant", "content": "{"},  # force JSON output
]
```

---

## Content Blocks

Content can be a plain string OR a list of typed blocks:

```python
# Simple string
{"role": "user", "content": "Hello"}

# List of blocks (for mixed text + images)
{"role": "user", "content": [
    {"type": "text", "text": "What's in this image?"},
    {"type": "image", "source": {"type": "url", "url": "https://..."}},
]}
```

Content block types: `text`, `image`, `tool_use`, `tool_result`, `document`

---

## The Response Object

```python
response = client.messages.create(...)

response.id           # "msg_01XFDUDYJgAACzvnptvVoYEL"
response.type         # "message"
response.role         # "assistant"
response.model        # "claude-sonnet-4-6"
response.content      # list of content blocks
response.content[0].type   # "text"
response.content[0].text   # "The actual response text"

response.stop_reason  # see below
response.usage.input_tokens   # tokens you sent
response.usage.output_tokens  # tokens Claude generated
```

### Stop Reasons

| `stop_reason` | Meaning |
|---------------|---------|
| `"end_turn"` | Claude finished naturally |
| `"max_tokens"` | Hit your `max_tokens` limit — response may be cut off |
| `"stop_sequence"` | Hit one of your `stop_sequences` strings |
| `"tool_use"` | Claude wants to call a tool |

Always check `stop_reason == "max_tokens"` if you care about complete responses — increase `max_tokens` if truncated.

---

## Temperature & Sampling

```python
# Deterministic / factual (lower temp)
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=256,
    temperature=0.0,   # most deterministic
    messages=[{"role": "user", "content": "What is 12 * 15?"}]
)

# Creative / varied (higher temp)
response = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=1024,
    temperature=1.0,   # default, most creative
    messages=[{"role": "user", "content": "Write me a poem about the ocean."}]
)
```

---

## Stop Sequences

```python
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=512,
    stop_sequences=["</answer>", "DONE"],
    messages=[{"role": "user", "content": "Answer in XML: <answer>..."}]
)
# Claude will stop as soon as it outputs </answer>
```

---

## Error Handling

```python
import anthropic
from anthropic import APIStatusError, APIConnectionError, RateLimitError

client = anthropic.Anthropic()

try:
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=256,
        messages=[{"role": "user", "content": "Hello"}]
    )
except RateLimitError:
    print("Rate limit hit — back off and retry")
except APIStatusError as e:
    print(f"API error {e.status_code}: {e.message}")
except APIConnectionError:
    print("Network error — check connection")
```

Common status codes:
| Code | Meaning |
|------|---------|
| 400 | Bad request (invalid params) |
| 401 | Invalid API key |
| 403 | Permission denied |
| 429 | Rate limit exceeded |
| 529 | API overloaded — retry with backoff |

---

## Next: [Features →](../04-features/README.md)

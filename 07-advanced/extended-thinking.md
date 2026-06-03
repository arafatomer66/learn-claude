# Extended Thinking

Extended Thinking gives Claude a scratchpad to reason through hard problems before responding. It dramatically improves performance on:
- Math and logic puzzles
- Multi-step planning
- Complex coding architecture
- Ambiguous tasks that need careful analysis

---

## How It Works

1. You set a `thinking` block with a `budget_tokens` limit
2. Claude uses those tokens to think internally (you see the thinking)
3. Claude then gives its final response

You're billed for thinking tokens at the normal input rate.

---

## Basic Example

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=16000,
    thinking={
        "type": "enabled",
        "budget_tokens": 10000,  # how much Claude can think
    },
    messages=[{
        "role": "user",
        "content": "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How much does the ball cost?"
    }]
)

for block in response.content:
    if block.type == "thinking":
        print("THINKING:\n", block.thinking)
        print("---")
    elif block.type == "text":
        print("ANSWER:\n", block.text)
```

---

## Budget Tokens Guide

| Task Complexity | Suggested Budget |
|----------------|-----------------|
| Simple Q&A | 1,000–2,000 |
| Moderate reasoning | 5,000–8,000 |
| Hard math / logic | 10,000–16,000 |
| Very complex analysis | 16,000–32,000 |

`max_tokens` must be greater than `budget_tokens`.

---

## Streaming with Thinking

```python
with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=8000,
    thinking={"type": "enabled", "budget_tokens": 5000},
    messages=[{"role": "user", "content": "Design a caching strategy for a social media feed."}]
) as stream:
    for event in stream:
        if event.type == "content_block_start":
            if event.content_block.type == "thinking":
                print("\n[Thinking...]")
        elif event.type == "content_block_delta":
            if hasattr(event.delta, "thinking"):
                print(event.delta.thinking, end="", flush=True)
            elif hasattr(event.delta, "text"):
                print(event.delta.text, end="", flush=True)
```

---

## Multi-turn with Thinking

Preserve thinking blocks in your message history — Claude uses them as context:

```python
messages = []

def chat_with_thinking(user_message: str):
    messages.append({"role": "user", "content": user_message})
    
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=8000,
        thinking={"type": "enabled", "budget_tokens": 4000},
        messages=messages,
    )
    
    # Include ALL content blocks (thinking + text) in history
    messages.append({"role": "assistant", "content": response.content})
    
    # Return only the text to the user
    return next(b.text for b in response.content if b.type == "text")

answer1 = chat_with_thinking("What's the best data structure for a leaderboard?")
answer2 = chat_with_thinking("What are the tradeoffs if I need range queries?")
```

---

## When NOT to Use Extended Thinking

- Simple lookups or factual questions — overkill, wastes tokens
- Creative writing — thinking doesn't help creativity
- High-throughput pipelines where latency matters
- When you just need a quick answer

---

## JavaScript Example

```javascript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const response = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 8000,
  thinking: {
    type: "enabled",
    budget_tokens: 5000,
  },
  messages: [
    {
      role: "user",
      content: "Explain the P vs NP problem and its implications.",
    },
  ],
});

for (const block of response.content) {
  if (block.type === "thinking") {
    console.log("Internal reasoning:", block.thinking.substring(0, 200) + "...");
  } else if (block.type === "text") {
    console.log("Answer:", block.text);
  }
}
```

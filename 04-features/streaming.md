# Streaming

Streaming lets you receive tokens as Claude generates them, instead of waiting for the full response. Essential for chat UIs and long outputs.

---

## Python — Basic Streaming

```python
import anthropic

client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Write a short poem about the stars."}]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)

print()  # newline at end
```

---

## Python — Stream with Final Message

After streaming completes you can access the full response object:

```python
with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Explain quantum entanglement."}]
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)

    # Access full response after streaming
    final = stream.get_final_message()
    print(f"\n\nTokens used: {final.usage.input_tokens} in / {final.usage.output_tokens} out")
    print(f"Stop reason: {final.stop_reason}")
```

---

## Python — Raw Event Stream

For fine-grained control, iterate over raw events:

```python
with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=512,
    messages=[{"role": "user", "content": "Hello!"}]
) as stream:
    for event in stream:
        print(event.type, event)
```

Event types:
- `message_start` — metadata about the response
- `content_block_start` — a new content block begins
- `content_block_delta` — a chunk of text (the actual tokens)
- `content_block_stop` — content block ends
- `message_delta` — stop reason, usage
- `message_stop` — stream is done

---

## JavaScript — Streaming

```javascript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const stream = await client.messages.stream({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages: [{ role: "user", content: "Write a haiku about coding." }],
});

for await (const chunk of stream) {
  if (
    chunk.type === "content_block_delta" &&
    chunk.delta.type === "text_delta"
  ) {
    process.stdout.write(chunk.delta.text);
  }
}

const finalMessage = await stream.finalMessage();
console.log("\nDone. Stop reason:", finalMessage.stop_reason);
```

---

## Streaming with Tool Use

Streaming also works with tool use. Watch for `tool_use` blocks in the stream:

```python
with client.messages.stream(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    tools=tools,
    messages=messages,
) as stream:
    for event in stream:
        if event.type == "content_block_delta":
            if hasattr(event.delta, "text"):
                print(event.delta.text, end="", flush=True)

    final = stream.get_final_message()
    if final.stop_reason == "tool_use":
        # Handle tool calls from final.content
        pass
```

---

## Why Use Streaming?

| Without streaming | With streaming |
|-------------------|----------------|
| User waits 10s for a 500-word response | User sees first word in ~300ms |
| High perceived latency | Natural, conversational feel |
| All-or-nothing — if connection drops, nothing | Partial response already rendered |

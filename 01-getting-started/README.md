# 01 — Getting Started

## 1. Get an API Key

1. Sign up at [console.anthropic.com](https://console.anthropic.com)
2. Go to **API Keys** → **Create Key**
3. Copy the key (starts with `sk-ant-`)

Store it safely — never hardcode it in source files.

```bash
# Mac/Linux — add to ~/.zshrc or ~/.bashrc
export ANTHROPIC_API_KEY=sk-ant-YOUR_KEY_HERE

# Windows PowerShell
$env:ANTHROPIC_API_KEY="sk-ant-YOUR_KEY_HERE"
```

---

## 2. Install the SDK

**Python**
```bash
pip install anthropic
```

**JavaScript / TypeScript**
```bash
npm install @anthropic-ai/sdk
```

---

## 3. Your First Message

**Python**
```python
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env

message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "What is Claude?"}
    ]
)

print(message.content[0].text)
```

**JavaScript**
```javascript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const message = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages: [{ role: "user", content: "What is Claude?" }],
});

console.log(message.content[0].text);
```

---

## 4. Understanding the Response Object

```python
message = client.messages.create(...)

message.id           # unique message ID
message.model        # model used
message.role         # "assistant"
message.content      # list of content blocks
message.content[0].text  # the actual text response
message.stop_reason  # "end_turn" | "max_tokens" | "tool_use"
message.usage.input_tokens   # tokens you sent
message.usage.output_tokens  # tokens Claude generated
```

---

## 5. Multi-turn Conversation

```python
messages = []

# Turn 1
messages.append({"role": "user", "content": "My name is Alex."})
response = client.messages.create(model="claude-sonnet-4-6", max_tokens=256, messages=messages)
messages.append({"role": "assistant", "content": response.content[0].text})

# Turn 2
messages.append({"role": "user", "content": "What's my name?"})
response = client.messages.create(model="claude-sonnet-4-6", max_tokens=256, messages=messages)
print(response.content[0].text)  # "Your name is Alex."
```

---

## Next: [Models →](../02-models/README.md)

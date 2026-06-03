# Vision — Image Inputs

Claude can see images. Send images alongside text in the `content` array.

---

## Supported Image Formats

| Format | MIME Type |
|--------|-----------|
| JPEG | `image/jpeg` |
| PNG | `image/png` |
| GIF | `image/gif` |
| WebP | `image/webp` |

Max image size: **20MB** per image. For best results keep images under 5MB.

---

## Image via URL

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "url",
                        "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/PNG_transparency_demonstration_1.png/280px-PNG_transparency_demonstration_1.png",
                    },
                },
                {
                    "type": "text",
                    "text": "Describe what you see in this image."
                }
            ],
        }
    ],
)
print(response.content[0].text)
```

---

## Image via Base64

```python
import anthropic
import base64
from pathlib import Path

client = anthropic.Anthropic()

def encode_image(path: str) -> tuple[str, str]:
    suffix = Path(path).suffix.lower()
    mime = {".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".png": "image/png", ".gif": "image/gif",
            ".webp": "image/webp"}[suffix]
    data = base64.standard_b64encode(Path(path).read_bytes()).decode("utf-8")
    return data, mime

image_data, mime_type = encode_image("screenshot.png")

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": mime_type,
                        "data": image_data,
                    },
                },
                {"type": "text", "text": "What errors do you see in this screenshot?"}
            ],
        }
    ],
)
print(response.content[0].text)
```

---

## Multiple Images

Claude can handle multiple images in one message:

```python
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "image", "source": {"type": "url", "url": "https://example.com/before.png"}},
                {"type": "text",  "text": "Before"},
                {"type": "image", "source": {"type": "url", "url": "https://example.com/after.png"}},
                {"type": "text",  "text": "After"},
                {"type": "text",  "text": "What changed between the before and after images?"},
            ],
        }
    ],
)
```

Up to **20 images** per request.

---

## Common Vision Use Cases

```python
# 1. OCR — extract text from image
"Extract all text from this image. Return as plain text."

# 2. UI/screenshot analysis
"Identify all UI components visible. List them with their positions."

# 3. Chart/graph reading
"Read the values from this bar chart and return them as JSON."

# 4. Document understanding
"Summarize the key points from this scanned document."

# 5. Code screenshot
"What does this code do? Are there any bugs?"

# 6. Comparison
"Compare these two product images. What are the differences?"
```

---

## JavaScript Example

```javascript
import Anthropic from "@anthropic-ai/sdk";
import fs from "fs";

const client = new Anthropic();

const imageData = fs.readFileSync("image.png").toString("base64");

const response = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages: [
    {
      role: "user",
      content: [
        {
          type: "image",
          source: {
            type: "base64",
            media_type: "image/png",
            data: imageData,
          },
        },
        { type: "text", text: "Describe this image." },
      ],
    },
  ],
});

console.log(response.content[0].text);
```

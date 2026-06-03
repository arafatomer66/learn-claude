# Files API

The Files API lets you upload files once and reference them by ID across multiple requests — no need to re-send the same content every time.

---

## Supported File Types

| Type | MIME |
|------|------|
| PDF | `application/pdf` |
| Plain text | `text/plain` |
| CSV | `text/csv` |
| Images (JPEG, PNG, GIF, WebP) | `image/*` |

---

## Upload a File

```python
import anthropic

client = anthropic.Anthropic()

# Upload a PDF
with open("report.pdf", "rb") as f:
    file_obj = client.beta.files.upload(
        file=("report.pdf", f, "application/pdf"),
    )

file_id = file_obj.id
print(f"Uploaded: {file_id}")  # file_abc123
```

---

## Use the File in a Message

```python
response = client.beta.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {
                        "type": "file",
                        "file_id": file_id,  # reference by ID
                    },
                },
                {"type": "text", "text": "Summarize the executive summary section."},
            ],
        }
    ],
    betas=["files-api-2025-04-14"],
)
print(response.content[0].text)
```

---

## Reuse Across Requests

The power of the Files API is that you upload once and reference many times:

```python
# Upload once
file_id = upload_file("legal_contract.pdf")

# Ask many questions — no re-uploading
questions = [
    "What are the termination clauses?",
    "List all payment obligations.",
    "What is the governing law?",
]

for q in questions:
    r = client.beta.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        messages=[{
            "role": "user",
            "content": [
                {"type": "document", "source": {"type": "file", "file_id": file_id}},
                {"type": "text", "text": q},
            ]
        }],
        betas=["files-api-2025-04-14"],
    )
    print(f"Q: {q}\nA: {r.content[0].text}\n")
```

---

## List & Delete Files

```python
# List all uploaded files
files = client.beta.files.list()
for f in files.data:
    print(f.id, f.filename, f.created_at)

# Delete a file when done
client.beta.files.delete(file_id)
```

---

## Files API vs Base64

| | Files API | Base64 |
|-|-----------|--------|
| Upload overhead | Once | Every request |
| Good for | Large/reused files | One-off images |
| Pricing | Pay once per upload | Pay per request |
| File persistence | Until deleted | None |

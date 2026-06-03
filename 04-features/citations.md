# Citations

Citations ground Claude's answers in source documents. Claude marks exactly which part of which document supports each claim.

---

## Basic Citations Example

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
                    "type": "document",
                    "source": {
                        "type": "text",
                        "media_type": "text/plain",
                        "data": """
                        The Eiffel Tower was built between 1887 and 1889.
                        It was designed by engineer Gustave Eiffel.
                        The tower stands 330 metres tall and is located in Paris.
                        """,
                    },
                    "title": "Eiffel Tower Facts",
                    "citations": {"enabled": True},  # ← enable citations
                },
                {
                    "type": "text",
                    "text": "When was the Eiffel Tower built and how tall is it?",
                },
            ],
        }
    ],
)

# Response will include citation references
for block in response.content:
    if block.type == "text":
        print(block.text)
    elif block.type == "citations":
        for citation in block.citations:
            print(f"  [Source: {citation.document_title}, chars {citation.start_char_index}–{citation.end_char_index}]")
```

---

## Citations with PDF (Files API)

```python
# Upload your source document
with open("research_paper.pdf", "rb") as f:
    file_obj = client.beta.files.upload(file=("research_paper.pdf", f, "application/pdf"))

response = client.beta.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=2048,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {"type": "file", "file_id": file_obj.id},
                    "title": "Research Paper",
                    "citations": {"enabled": True},
                },
                {"type": "text", "text": "What are the main findings? Cite your sources."},
            ],
        }
    ],
    betas=["files-api-2025-04-14"],
)
```

---

## Parsing Citation Responses

```python
def extract_cited_answer(response):
    result = []
    for block in response.content:
        if block.type == "text":
            result.append({"type": "text", "content": block.text})
        elif hasattr(block, "citations"):
            for c in block.citations:
                result.append({
                    "type": "citation",
                    "quote": c.cited_text,
                    "document": c.document_title,
                    "start": c.start_char_index,
                    "end": c.end_char_index,
                })
    return result
```

---

## Multiple Source Documents

```python
messages=[{
    "role": "user",
    "content": [
        {
            "type": "document",
            "source": {"type": "text", "media_type": "text/plain", "data": doc1_text},
            "title": "Q1 Report",
            "citations": {"enabled": True},
        },
        {
            "type": "document",
            "source": {"type": "text", "media_type": "text/plain", "data": doc2_text},
            "title": "Q2 Report",
            "citations": {"enabled": True},
        },
        {"type": "text", "text": "Compare revenue between Q1 and Q2, citing both reports."},
    ],
}]
```

---

## When to Use Citations

- **RAG (Retrieval Augmented Generation)** — show users exactly which chunk backed an answer
- **Legal/compliance** — every claim must be traceable to a source
- **Research tools** — link summaries back to original text
- **Fact-checking** — verify Claude isn't hallucinating

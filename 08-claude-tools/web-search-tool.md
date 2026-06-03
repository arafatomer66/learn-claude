# Web Search Tool

The `web_search` tool gives Claude access to live internet search results, letting it answer questions about current events, latest library versions, recent news, or anything that postdates its training data.

---

## Tool Definition

```python
{
    "type": "web_search_20250305",
    "name": "web_search",
}
```

No extra config needed — Anthropic handles the search infrastructure.

---

## Basic Example

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    tools=[{"type": "web_search_20250305", "name": "web_search"}],
    messages=[{
        "role": "user",
        "content": "What is the latest version of Python as of today?"
    }]
)

for block in response.content:
    if hasattr(block, "text"):
        print(block.text)
```

Claude will automatically search when it needs current information, then summarize the results in its response.

---

## How It Works Internally

1. Claude reads your message
2. Decides a search query is needed
3. Calls `web_search` with a query string
4. Reads the top search results
5. Synthesizes an answer with citations

You don't need to handle the tool result loop manually — the SDK handles it for you when using `tools` with `web_search`.

---

## Combining with Other Tools

Web search works well with other tools:

```python
tools = [
    {"type": "web_search_20250305", "name": "web_search"},
    {"type": "bash_20241022",       "name": "bash"},
    {"type": "text_editor_20241022","name": "str_replace_editor"},
]

messages = [{
    "role": "user",
    "content": "Find the latest version of FastAPI, then update the requirements.txt in this project."
}]

response = client.beta.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=4096,
    tools=tools,
    messages=messages,
    betas=["computer-use-2024-10-22"],
)
```

---

## When Claude Uses Web Search

Claude searches when:
- You ask about "latest", "current", "today", "recent"
- The question involves real-time data (prices, news, scores)
- The answer requires information past its training cutoff
- It's not confident in its training data on the topic

Claude does **not** search when:
- The answer is clearly in its training data
- You explicitly say "don't search" or "from memory"
- The task is purely generative (writing, coding, reasoning)

---

## Controlling Search Behavior

```python
# Force a search even if Claude thinks it knows the answer
system = "Always use web_search to verify current information before answering."

# Prevent searching
system = "Do not use web_search. Answer from your training knowledge only."

# Limit to specific domains
system = "When searching, prefer results from official documentation sites and GitHub."
```

---

## Response with Citations

When Claude uses web search, its response typically includes source citations:

```
The latest version of Python is 3.13.1, released in December 2024 [1].

[1] https://www.python.org/downloads/
```

You can ask Claude to structure these citations differently:
```python
"Find the latest news on AI. Format citations as [Source: title](url)."
```

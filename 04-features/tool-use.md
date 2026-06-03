# Tool Use (Function Calling)

Tool use lets Claude call functions you define. Claude decides when to call them; you execute them and return results.

---

## The Loop

```
1. You define tools (JSON schema)
2. Claude sees user message + tools
3. Claude decides to call a tool  →  stop_reason = "tool_use"
4. You run the function with Claude's args
5. You send the result back as tool_result
6. Claude reads result, continues responding
```

---

## Defining a Tool

```python
import anthropic
import json

client = anthropic.Anthropic()

tools = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "City name, e.g. 'London'"
                },
                "unit": {
                    "type": "string",
                    "enum": ["celsius", "fahrenheit"],
                    "description": "Temperature unit"
                }
            },
            "required": ["city"]
        }
    }
]
```

---

## Full Tool Use Example

```python
def get_weather(city: str, unit: str = "celsius") -> dict:
    # Fake implementation — replace with real API call
    return {"city": city, "temp": 22, "unit": unit, "condition": "sunny"}

def run_agent(user_message: str):
    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )

        # Append Claude's response to history
        messages.append({"role": "assistant", "content": response.content})

        if response.stop_reason == "end_turn":
            # Claude is done — extract text
            for block in response.content:
                if block.type == "text":
                    return block.text

        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    # Execute the function
                    if block.name == "get_weather":
                        result = get_weather(**block.input)
                    else:
                        result = {"error": f"Unknown tool: {block.name}"}

                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result),
                    })

            # Send results back
            messages.append({"role": "user", "content": tool_results})

answer = run_agent("What's the weather like in Tokyo?")
print(answer)
```

---

## Parallel Tool Calls

Claude can call multiple tools in a single response. The response `content` list will contain multiple `tool_use` blocks.

```python
# Claude may respond with:
# [tool_use(get_weather, city="Tokyo"), tool_use(get_weather, city="Paris")]

for block in response.content:
    if block.type == "tool_use":
        print(f"Calling {block.name} with {block.input}")
```

Run all parallel tool calls, then return all results in a single `tool_result` message.

---

## Controlling Tool Choice

```python
# Let Claude decide (default)
tool_choice={"type": "auto"}

# Force Claude to use a specific tool
tool_choice={"type": "tool", "name": "get_weather"}

# Force Claude to use at least one tool
tool_choice={"type": "any"}

# Disable all tools for this turn
tool_choice={"type": "none"}
```

```python
response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    tools=tools,
    tool_choice={"type": "tool", "name": "get_weather"},  # forced
    messages=[{"role": "user", "content": "Paris weather?"}]
)
```

---

## Tool Input Schema Tips

- Use `"description"` on every property — Claude reads these to know what to pass
- Mark required fields in `"required": [...]`
- Use `"enum"` to constrain values (prevents hallucinated args)
- Nested objects and arrays are fully supported

```python
# Example with nested schema
{
    "name": "search_database",
    "description": "Search for records in the database",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {"type": "string"},
            "filters": {
                "type": "object",
                "properties": {
                    "date_from": {"type": "string", "description": "ISO 8601 date"},
                    "date_to":   {"type": "string", "description": "ISO 8601 date"},
                    "status":    {"type": "string", "enum": ["active", "inactive"]}
                }
            },
            "limit": {"type": "integer", "minimum": 1, "maximum": 100}
        },
        "required": ["query"]
    }
}
```

---

## Error Handling in Tool Results

If your tool fails, send back a `tool_result` with `is_error: true`:

```python
tool_results.append({
    "type": "tool_result",
    "tool_use_id": block.id,
    "is_error": True,
    "content": "Database connection failed: timeout after 5s",
})
```

Claude will read the error and either retry, ask for clarification, or explain what went wrong to the user.

# Text Editor Tool (str_replace_editor)

The `str_replace_editor` tool gives Claude the ability to read, create, and edit files. It's how Claude Code edits your code — and you can use the same tool in your own agentic apps.

---

## Tool Definition

```python
{
    "type": "text_editor_20241022",
    "name": "str_replace_editor",
}
```

No extra config needed — just include it in your `tools` array.

---

## Commands Claude Uses

| Command | What it does |
|---------|-------------|
| `view` | Read a file or list a directory |
| `create` | Create a new file |
| `str_replace` | Replace an exact string in a file |
| `insert` | Insert lines at a specific line number |
| `undo_edit` | Undo the last edit |

---

## How Claude Calls It

Claude generates tool_use blocks with the `str_replace_editor` name. Your code runs the actual file operations and returns the result.

Example tool call Claude might generate:
```json
{
  "type": "tool_use",
  "name": "str_replace_editor",
  "input": {
    "command": "str_replace",
    "path": "/app/main.py",
    "old_str": "def hello():\n    print('hello')",
    "new_str": "def hello(name: str = 'world') -> None:\n    print(f'hello {name}')"
  }
}
```

---

## Implementing the Handler

```python
import anthropic
from pathlib import Path

client = anthropic.Anthropic()

def handle_text_editor(input: dict) -> str:
    command = input["command"]
    path = input.get("path", "")
    
    if command == "view":
        p = Path(path)
        if p.is_dir():
            files = [str(f) for f in p.iterdir()]
            return "\n".join(files)
        else:
            return p.read_text()
    
    elif command == "create":
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(input.get("file_text", ""))
        return f"Created {path}"
    
    elif command == "str_replace":
        p = Path(path)
        content = p.read_text()
        old_str = input["old_str"]
        new_str = input["new_str"]
        if old_str not in content:
            return f"ERROR: string not found in {path}"
        p.write_text(content.replace(old_str, new_str, 1))
        return f"Replaced in {path}"
    
    elif command == "insert":
        p = Path(path)
        lines = p.read_text().splitlines()
        line_num = input["insert_line"]
        new_lines = input["new_str"].splitlines()
        lines[line_num:line_num] = new_lines
        p.write_text("\n".join(lines))
        return f"Inserted {len(new_lines)} lines at line {line_num}"
    
    return f"Unknown command: {command}"

# Use in agent loop
tools = [{"type": "text_editor_20241022", "name": "str_replace_editor"}]

messages = [{"role": "user", "content": "Add a docstring to the main() function in app.py"}]

while True:
    response = client.beta.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        tools=tools,
        messages=messages,
        betas=["computer-use-2024-10-22"],
    )
    
    messages.append({"role": "assistant", "content": response.content})
    
    if response.stop_reason == "end_turn":
        break
    
    tool_results = []
    for block in response.content:
        if block.type == "tool_use" and block.name == "str_replace_editor":
            result = handle_text_editor(block.input)
            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": result,
            })
    
    messages.append({"role": "user", "content": tool_results})
```

---

## Notes

- `str_replace` requires **exact** string matching — whitespace and newlines must match exactly
- Always validate `path` to prevent directory traversal attacks
- In production, restrict `path` to a sandboxed directory

# 08 — Claude Tools

Claude has a set of **built-in operator tools** you can give it via the API. These are first-party tools maintained by Anthropic — not custom tools you define yourself.

---

## Available Built-in Tools

| Tool | Type String | What it does |
|------|-------------|-------------|
| Computer Use | `computer_20241022` | Screenshots, clicks, keyboard, scroll |
| Text Editor | `text_editor_20241022` | Read, write, and edit files (str_replace) |
| Bash | `bash_20241022` | Execute shell commands |
| Web Search | `web_search_20250305` | Search the web for current information |

These tools are versioned — the date suffix pins the tool's schema and behavior.

---

## How to Enable Them

Pass the tool definition in your `tools` array. Claude will decide when to call them based on the task.

```python
import anthropic

client = anthropic.Anthropic()

# Enable all tools
tools = [
    {"type": "computer_20241022",   "name": "computer",          "display_width_px": 1024, "display_height_px": 768},
    {"type": "text_editor_20241022","name": "str_replace_editor"},
    {"type": "bash_20241022",       "name": "bash"},
    {"type": "web_search_20250305", "name": "web_search"},
]
```

---

## When to Use Which

```
Need to interact with a GUI or web browser?     → computer
Need to read/edit files on disk?                → str_replace_editor (or bash)
Need to run scripts, install packages, tests?   → bash
Need current info from the internet?            → web_search
Building an agent that does all of the above?   → all four
```

---

## Detailed Guides

- [computer-use-tool.md](./computer-use-tool.md) — GUI automation
- [text-editor-tool.md](./text-editor-tool.md) — File reading and editing
- [bash-tool.md](./bash-tool.md) — Shell command execution
- [web-search-tool.md](./web-search-tool.md) — Live web search

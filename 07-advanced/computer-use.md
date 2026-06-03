# Computer Use (Beta)

Computer Use lets Claude control a GUI — it can take screenshots, click, type, scroll, and navigate applications just like a human user.

---

## Available Tools

| Tool | What it does |
|------|-------------|
| `computer` | Take screenshots, click, type, scroll, key combos |
| `text_editor` | Read/write/edit files |
| `bash` | Execute shell commands |

---

## Basic Setup

```python
import anthropic
import base64

client = anthropic.Anthropic()

tools = [
    {
        "type": "computer_20241022",
        "name": "computer",
        "display_width_px": 1024,
        "display_height_px": 768,
        "display_number": 1,  # X display number (Linux)
    },
    {
        "type": "text_editor_20241022",
        "name": "str_replace_editor",
    },
    {
        "type": "bash_20241022",
        "name": "bash",
    },
]

response = client.beta.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=4096,
    tools=tools,
    messages=[{
        "role": "user",
        "content": "Open a terminal and create a new Python file called hello.py"
    }],
    betas=["computer-use-2024-10-22"],
)
```

---

## The Computer Use Loop

Claude interacts with the computer iteratively — it takes a screenshot, decides what to do, executes an action, then repeats.

```python
import anthropic
import base64

client = anthropic.Anthropic()

def take_screenshot() -> str:
    # In real usage: take actual screenshot
    # Here: read from file for demo
    with open("screenshot.png", "rb") as f:
        return base64.standard_b64encode(f.read()).decode()

def execute_computer_action(action: dict) -> str:
    """Execute the action and return a new screenshot."""
    action_type = action["action"]
    if action_type == "screenshot":
        pass  # just return screenshot
    elif action_type == "left_click":
        x, y = action["coordinate"]
        print(f"Clicking at ({x}, {y})")
        # pyautogui.click(x, y)
    elif action_type == "type":
        text = action["text"]
        print(f"Typing: {text}")
        # pyautogui.typewrite(text)
    elif action_type == "key":
        key = action["key"]
        print(f"Key press: {key}")
        # pyautogui.hotkey(*key.split("+"))
    
    return take_screenshot()

def run_computer_use_agent(task: str):
    messages = [{"role": "user", "content": task}]
    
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
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
        
        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use" and block.name == "computer":
                    screenshot_b64 = execute_computer_action(block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": [{
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": "image/png",
                                "data": screenshot_b64,
                            }
                        }]
                    })
            
            messages.append({"role": "user", "content": tool_results})
```

---

## Security Considerations

Computer use is powerful — treat it carefully:

- **Run in a sandbox** — use Docker/VM, never on your main machine
- **Limit network access** — restrict outbound connections
- **Disable dangerous operations** — consider blocking irreversible actions
- **Watch for prompt injection** — websites Claude visits could try to hijack it
- **Review before production** — always have a human in the loop for critical tasks

---

## Production Architecture

```
User request
     ↓
Your server (orchestration layer)
     ↓
Isolated Docker container with:
  - Virtual display (Xvfb)
  - Browser (Playwright/Chromium)
  - Screenshot tool
  - Action executor (pyautogui)
     ↓
Claude API (computer-use beta)
     ↓
Action → Screenshot → Repeat
```

---

## Docker Setup for Computer Use

```dockerfile
FROM ubuntu:22.04

RUN apt-get update && apt-get install -y \
    python3 python3-pip \
    xvfb x11vnc \
    chromium-browser \
    && pip3 install anthropic pyautogui pillow

ENV DISPLAY=:1
CMD ["Xvfb", ":1", "-screen", "0", "1024x768x24"]
```

---

## Reference

- [Official computer use docs](https://docs.anthropic.com/en/docs/build-with-claude/computer-use)
- [Anthropic computer use demo repo](https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo)

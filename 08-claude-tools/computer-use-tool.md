# Computer Use Tool

The `computer` tool lets Claude see and control a screen — taking screenshots, clicking, typing, scrolling, and pressing keyboard shortcuts.

---

## Tool Definition

```python
{
    "type": "computer_20241022",
    "name": "computer",
    "display_width_px": 1024,   # width of the virtual screen
    "display_height_px": 768,   # height of the virtual screen
    "display_number": 1,        # X display number (Linux only)
}
```

---

## Actions Claude Can Take

| Action | Parameters | Description |
|--------|-----------|-------------|
| `screenshot` | — | Capture the current screen |
| `left_click` | `coordinate: [x, y]` | Left mouse click |
| `right_click` | `coordinate: [x, y]` | Right mouse click |
| `double_click` | `coordinate: [x, y]` | Double click |
| `middle_click` | `coordinate: [x, y]` | Middle click |
| `left_click_drag` | `start_coordinate`, `coordinate` | Click and drag |
| `type` | `text: string` | Type text (keyboard) |
| `key` | `key: string` | Press a key (e.g. "Return", "ctrl+c") |
| `scroll` | `coordinate`, `direction`, `amount` | Scroll at position |
| `mouse_move` | `coordinate: [x, y]` | Move mouse without clicking |
| `cursor_position` | — | Get current cursor position |

---

## Screenshot Response Format

When Claude calls `computer` with action `screenshot`, your code should return:

```python
{
    "type": "tool_result",
    "tool_use_id": block.id,
    "content": [
        {
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": "image/png",
                "data": "<base64 encoded PNG>",
            }
        }
    ]
}
```

---

## Key Reference

Common key strings for the `key` action:

```
Return, Enter, Tab, Escape, BackSpace, Delete
ctrl+c, ctrl+v, ctrl+x, ctrl+z, ctrl+a
ctrl+shift+t   (new tab)
alt+F4         (close window)
super          (Windows/Meta key)
F1 through F12
Up, Down, Left, Right
Home, End, Page_Up, Page_Down
```

---

## Example: Automate a Browser Task

```python
import anthropic
import base64
import subprocess

client = anthropic.Anthropic()

def screenshot_as_base64() -> str:
    result = subprocess.run(
        ["scrot", "-", "--silent"],
        capture_output=True
    )
    return base64.standard_b64encode(result.stdout).decode()

tools = [
    {"type": "computer_20241022", "name": "computer",
     "display_width_px": 1920, "display_height_px": 1080}
]

messages = [{"role": "user", "content": "Open Firefox, go to python.org, and screenshot the homepage."}]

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
        if block.type == "tool_use" and block.name == "computer":
            action = block.input
            
            # Execute the action (using pyautogui or xdotool in production)
            if action["action"] == "screenshot":
                pass  # just take screenshot
            elif action["action"] == "left_click":
                x, y = action["coordinate"]
                # pyautogui.click(x, y)
            elif action["action"] == "type":
                pass  # pyautogui.typewrite(action["text"])
            elif action["action"] == "key":
                pass  # pyautogui.hotkey(*action["key"].split("+"))
            
            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": [{
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/png",
                        "data": screenshot_as_base64(),
                    }
                }]
            })
    
    messages.append({"role": "user", "content": tool_results})
```

---

## Recommended Libraries

```bash
pip install pyautogui pillow anthropic

# Linux screenshot
sudo apt install scrot

# Linux X display
sudo apt install xvfb
```

---

## See Also

- [Full computer use guide](../07-advanced/computer-use.md)

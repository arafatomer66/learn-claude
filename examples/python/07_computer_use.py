"""07 — Computer Use: skeleton for a computer use agent.

This is a skeleton — it shows the loop structure but uses placeholder
screenshot/action functions. In production, replace with pyautogui +
scrot (Linux) or PyAutoGUI + PIL (Mac/Windows).

Requires: pip install anthropic
"""
import anthropic
import base64

client = anthropic.Anthropic()

tools = [
    {
        "type": "computer_20241022",
        "name": "computer",
        "display_width_px": 1024,
        "display_height_px": 768,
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


def take_screenshot() -> str:
    """Return base64-encoded PNG of current screen."""
    # Production: use scrot, PIL, or pyautogui
    # import subprocess
    # result = subprocess.run(["scrot", "-", "--silent"], capture_output=True)
    # return base64.standard_b64encode(result.stdout).decode()
    raise NotImplementedError("Implement take_screenshot() for your platform")


def execute_computer_action(action: dict) -> None:
    """Execute a computer action (click, type, key, scroll...)."""
    # Production: use pyautogui
    # import pyautogui
    action_type = action.get("action")
    print(f"  [computer] {action_type}: {action}")


def handle_tool_call(block) -> dict:
    """Dispatch a tool_use block and return a tool_result dict."""
    if block.name == "computer":
        execute_computer_action(block.input)
        try:
            screenshot = take_screenshot()
            content = [{"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": screenshot}}]
        except NotImplementedError:
            content = "Screenshot not implemented in this demo."
        return {"type": "tool_result", "tool_use_id": block.id, "content": content}

    if block.name == "bash":
        import subprocess
        cmd = block.input.get("command", "")
        print(f"  [bash] {cmd}")
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        return {"type": "tool_result", "tool_use_id": block.id, "content": result.stdout + result.stderr}

    if block.name == "str_replace_editor":
        print(f"  [editor] {block.input.get('command')} {block.input.get('path', '')}")
        return {"type": "tool_result", "tool_use_id": block.id, "content": "Not implemented in demo"}

    return {"type": "tool_result", "tool_use_id": block.id, "content": f"Unknown tool: {block.name}"}


def run_computer_agent(task: str) -> str:
    messages = [{"role": "user", "content": task}]
    max_iterations = 20

    for i in range(max_iterations):
        response = client.beta.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=4096,
            tools=tools,
            messages=messages,
            betas=["computer-use-2024-10-22"],
        )

        messages.append({"role": "assistant", "content": response.content})
        print(f"\n[iteration {i+1}] stop_reason={response.stop_reason}")

        if response.stop_reason == "end_turn":
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text
            return "(done)"

        if response.stop_reason == "tool_use":
            tool_results = [handle_tool_call(b) for b in response.content if b.type == "tool_use"]
            messages.append({"role": "user", "content": tool_results})

    return "Max iterations reached"


if __name__ == "__main__":
    print("=== Computer Use Agent Skeleton ===")
    print("NOTE: screenshot is not implemented — this shows the loop structure only.\n")

    # To test without a real screen, give Claude a bash-only task:
    result = run_computer_agent("Use bash to print the current date and Python version.")
    print(f"\nResult: {result}")

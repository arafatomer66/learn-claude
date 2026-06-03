# Bash Tool

The `bash` tool lets Claude run shell commands. Used in agentic coding workflows to run tests, install packages, execute scripts, and inspect the environment.

---

## Tool Definition

```python
{
    "type": "bash_20241022",
    "name": "bash",
}
```

---

## How Claude Uses It

Claude generates a `tool_use` block with a `command` field:

```json
{
  "type": "tool_use",
  "name": "bash",
  "input": {
    "command": "python -m pytest tests/ -v 2>&1 | tail -20"
  }
}
```

You execute the command and return stdout/stderr as the `tool_result`.

---

## Basic Handler

```python
import anthropic
import subprocess

client = anthropic.Anthropic()

def run_bash(command: str, timeout: int = 30) -> str:
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        output = result.stdout
        if result.returncode != 0:
            output += f"\nSTDERR:\n{result.stderr}"
        return output or "(no output)"
    except subprocess.TimeoutExpired:
        return f"ERROR: command timed out after {timeout}s"
    except Exception as e:
        return f"ERROR: {e}"

tools = [{"type": "bash_20241022", "name": "bash"}]
messages = [{"role": "user", "content": "Run the test suite and show me any failures."}]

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
        if block.type == "tool_use" and block.name == "bash":
            output = run_bash(block.input["command"])
            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": output,
            })
    
    messages.append({"role": "user", "content": tool_results})
```

---

## Security — VERY IMPORTANT

The bash tool executes arbitrary shell commands. **Never use it in production without sandboxing.**

```python
import subprocess
import shlex

ALLOWED_COMMANDS = {"pytest", "python", "pip", "git", "ls", "cat", "grep"}

def safe_bash(command: str) -> str:
    # Parse command and check first token
    try:
        tokens = shlex.split(command)
    except ValueError as e:
        return f"ERROR: invalid command: {e}"
    
    if not tokens or tokens[0] not in ALLOWED_COMMANDS:
        return f"ERROR: command '{tokens[0] if tokens else ''}' not allowed"
    
    return run_bash(command)
```

Or run everything in a Docker container with limited privileges:
```python
def sandboxed_bash(command: str) -> str:
    result = subprocess.run(
        ["docker", "exec", "sandbox-container", "bash", "-c", command],
        capture_output=True, text=True, timeout=30
    )
    return result.stdout + result.stderr
```

---

## Common Use Cases in Coding Agents

```bash
# Run tests
pytest tests/ -v

# Install a dependency
pip install requests

# Check git status
git status && git diff --stat

# Find files
find . -name "*.py" | head -20

# Check for errors
python -c "import ast; ast.parse(open('main.py').read())"

# Get system info
uname -a && python --version
```

---

## Output Truncation

Long command output should be truncated before sending back to Claude:

```python
def run_bash(command: str, max_chars: int = 10000) -> str:
    result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
    output = result.stdout + ("\nSTDERR:\n" + result.stderr if result.returncode != 0 else "")
    if len(output) > max_chars:
        output = output[:max_chars] + f"\n... (truncated, {len(output)} total chars)"
    return output or "(no output)"
```

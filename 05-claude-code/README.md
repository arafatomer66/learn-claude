# 05 — Claude Code (CLI)

Claude Code is Anthropic's official CLI — an AI-powered coding assistant that runs in your terminal, with access to your filesystem, shell, and editor.

---

## Installation

```bash
# Requires Node.js 18+
npm install -g @anthropic-ai/claude-code

# Verify
claude --version
```

Available as:
- **CLI** (terminal) — `claude`
- **Desktop app** — Mac & Windows
- **Web** — claude.ai/code
- **IDE extensions** — VS Code, JetBrains

---

## First Run

```bash
cd your-project/
claude
```

Claude Code reads your codebase, understands the project, and waits for your instructions.

---

## Slash Commands

Type `/` to see all available commands:

| Command | What it does |
|---------|-------------|
| `/help` | Show help |
| `/clear` | Clear conversation context |
| `/compact` | Compress context to save tokens |
| `/config` | Open settings UI |
| `/cost` | Show token usage for this session |
| `/exit` | Exit Claude Code |
| `/init` | Generate a CLAUDE.md for your project |
| `/memory` | View/edit your memory files |
| `/review` | Review current PR diff |
| `/run` | Run the app and verify changes |
| `/code-review` | Review code for bugs and improvements |
| `/code-review ultra` | Deep multi-agent cloud review |
| `/schedule` | Create scheduled recurring agents |
| `/fast` | Toggle Fast mode (Opus with faster output) |

---

## CLAUDE.md — Project Configuration

Create a `CLAUDE.md` in your repo root to give Claude persistent context about your project:

```markdown
# Project: My App

## Tech Stack
- Python 3.12, FastAPI, PostgreSQL
- Frontend: React + TypeScript

## Commands
- `make test` — run test suite
- `make dev` — start dev server

## Rules
- Never modify migration files directly
- All new endpoints need a test
- Use snake_case for Python, camelCase for JS
```

Claude Code reads this at startup. Put important conventions, commands, and constraints here.

---

## Settings

Settings live in:
- **User settings**: `~/.claude/settings.json` (applies everywhere)
- **Project settings**: `.claude/settings.json` (project-specific, commit to git)
- **Local overrides**: `.claude/settings.local.json` (personal, gitignored)

```json
{
  "model": "claude-opus-4-8",
  "permissions": {
    "allow": [
      "Bash(npm run test)",
      "Bash(git status)",
      "Bash(git diff)"
    ]
  }
}
```

---

## Hooks

Hooks execute shell commands automatically on Claude Code events. Configure in `settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [{"type": "command", "command": "echo 'About to run bash command'"}]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit",
        "hooks": [{"type": "command", "command": "npm run lint --fix"}]
      }
    ],
    "Stop": [
      {
        "hooks": [{"type": "command", "command": "say 'Claude is done'"}]
      }
    ]
  }
}
```

Hook events:
| Event | When |
|-------|------|
| `PreToolUse` | Before any tool runs |
| `PostToolUse` | After any tool runs |
| `Stop` | When Claude finishes a response |
| `SubagentStop` | When a subagent finishes |
| `Notification` | On permission prompts |

---

## MCP Servers

Model Context Protocol (MCP) connects Claude Code to external services:

```json
// ~/.claude/settings.json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {"GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_..."}
    },
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres"],
      "env": {"POSTGRES_URL": "postgresql://..."}
    }
  }
}
```

Popular MCP servers:
- `@modelcontextprotocol/server-github` — GitHub issues, PRs, repos
- `@modelcontextprotocol/server-postgres` — query databases
- `@modelcontextprotocol/server-filesystem` — extended file access
- `@modelcontextprotocol/server-brave-search` — web search
- `@modelcontextprotocol/server-slack` — Slack messages

---

## Keyboard Shortcuts

| Shortcut | Action |
|---------|--------|
| `Enter` | Send message |
| `Shift+Enter` | New line |
| `Ctrl+C` | Interrupt Claude |
| `Ctrl+L` | Clear screen |
| `Up/Down` | Navigate history |
| `Tab` | Accept autocomplete |
| `Esc` | Cancel current input |

---

## Useful Patterns

```bash
# Start with context from a file
claude "explain $(cat README.md)"

# Pipe in stdin
git diff | claude "review these changes"

# Run a specific task non-interactively
claude -p "add type hints to all functions in src/utils.py"

# Use a specific model
claude --model claude-opus-4-8

# Print version
claude --version
```

---

## Plan Mode

Type `/plan` or use `EnterPlanMode` — Claude reads the codebase and designs an implementation plan before touching any code. Great for large or risky changes.

---

## Next: [Prompt Engineering →](../06-prompt-engineering/README.md)

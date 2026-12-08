# Mastering Claude AI — Hands-On Labs (Companion Code)

Companion files for **Part Seven: Hands-On Labs** of *Mastering Claude AI* by Cade Corwin.
Every file here matches the code printed in the book, so you can copy and paste instead of typing.

## How to download

Click the green **Code** button on this page, then **Download ZIP**. Unzip it anywhere on your computer.

## 🎁 Free Full-Color Bonus Pack (optional)

Readers can get a free 19-page color PDF: all the book's diagrams in color, 25 copy-and-paste power prompts,
a one-page Claude cheat sheet, fill-in worksheets, and a 30-day Claude habit plan.

**Get it here: https://forms.gle/thfpkSfmREMLDK2c7**. Enter your name and email, and the download link appears
right after you submit. Your email is only used to send the bonus and is never sold or shared. The code in this
repository stays completely free with no sign-up.

## 🔔 Get notified when the code is updated (free)

Claude's tools change often. When a command or library changes, the files here are fixed and a new
**release** is published. To get an email from GitHub each time that happens:

1. Sign in to GitHub (a free account works).
2. At the top of this page, click **Watch** → **Custom** → tick **Releases** → **Apply**.

That's it. You'll only get an email when there's an update, never spam. You can turn it off the same way.
While you're here, clicking **⭐ Star** helps other readers find this code.

## What's inside

| Folder | Lab | For | What you'll do |
|---|---|---|---|
| `lab01-project` | 1 | Everyone | Project instructions template |
| `lab02-artifacts` | 2 | Everyone | Prompts to build a pricing calculator (no code) |
| `lab04-claude-code` | 4 | Coders and curious beginners | A sample `CLAUDE.md` and first prompts |
| `lab05-mcp` | 5 | Coders | `claude mcp` commands, `.mcp.json`, Claude Desktop config |
| `lab06-first-api-call` | 6 | Coders | First API call in Python and JavaScript, plus a chat loop |
| `lab07-automation` | 7 | Coders | Summarize a folder of documents into one report |
| `lab08-tool-use` | 8 | Coders | Let Claude call your own function |
| `lab09-mcp-server` | 9 | Coders | Build your own MCP server (MCP Python SDK v2) |
| `lab10-debugging` | 10 | Coders | Fix a failing test with Claude Code |

(Lab 3, connecting your apps, needs no files.)

## Requirements

- Python 3.10 or newer (Labs 6–10)
- Node.js 18 or newer (only for the JavaScript example in Lab 6)
- [uv](https://docs.astral.sh/uv/) (Lab 9)
- An Anthropic Console account with an API key for Labs 6–8 (the API is billed separately from a Claude.ai subscription)
- A paid Claude plan or Console account for Claude Code (Labs 4, 5, 10)

## Quick start (Lab 6)

```bash
cd lab06-first-api-call
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install anthropic
export ANTHROPIC_API_KEY="sk-ant-..."   # Windows PowerShell: $env:ANTHROPIC_API_KEY="sk-ant-..."
python hello_claude.py
```

## Model names change

These examples use `claude-sonnet-5-5`, current as of December 2026. If you get a
"model not found" error, check the latest model names at
https://platform.claude.com/docs/en/models/overview and update the `model=` line.

## Spotted a problem?

Open an issue on this repository or email **corwincade@gmail.com**. When Anthropic changes
a command or library, this repository is updated so your book keeps working.

## Safety notes

- Never paste your API key into code you share or commit to GitHub. Use environment variables.
- Lab 10's `invoice.py` contains a deliberate bug. That's the exercise.

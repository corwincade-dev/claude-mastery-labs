"""Lab 9 - Build your own MCP server: a simple team-notes tool.

Gives Claude three tools: add a note, search notes, and list recent notes.
Notes are saved in notes.json next to this file.

Setup (uses the official MCP Python SDK, version 2):
    uv init notes-server && cd notes-server
    uv add "mcp[cli]"
    (copy this file into the folder)

IMPORTANT: Never use print() in a stdio MCP server - it breaks the connection.
"""
import json
from datetime import datetime
from pathlib import Path

from mcp.server import MCPServer

NOTES_FILE = Path(__file__).with_name("notes.json")
mcp = MCPServer("team-notes")


def _load() -> list[dict]:
    if NOTES_FILE.exists():
        return json.loads(NOTES_FILE.read_text(encoding="utf-8"))
    return []


def _save(notes: list[dict]) -> None:
    NOTES_FILE.write_text(json.dumps(notes, indent=2), encoding="utf-8")


@mcp.tool()
def add_note(title: str, body: str) -> str:
    """Save a new note.

    Args:
        title: A short title for the note
        body: The full text of the note
    """
    notes = _load()
    created = datetime.now().isoformat(timespec="minutes")
    notes.append({"title": title, "body": body, "created": created})
    _save(notes)
    return f"Saved note '{title}'. Total notes: {len(notes)}."


@mcp.tool()
def search_notes(keyword: str) -> str:
    """Find notes whose title or body contains a keyword.

    Args:
        keyword: The word or phrase to search for
    """
    k = keyword.lower()
    hits = [
        n for n in _load()
        if k in n["title"].lower() or k in n["body"].lower()
    ]
    if not hits:
        return f"No notes mention '{keyword}'."
    return "\n\n".join(
        f"{n['title']} ({n['created']})\n{n['body']}" for n in hits
    )


@mcp.tool()
def list_recent_notes(count: int = 5) -> str:
    """List the most recently added notes.

    Args:
        count: How many notes to show (default 5)
    """
    notes = _load()[-count:]
    if not notes:
        return "There are no notes yet."
    return "\n".join(
        f"- {n['title']} ({n['created']})" for n in reversed(notes)
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")

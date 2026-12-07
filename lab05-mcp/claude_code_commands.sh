# Lab 5 - Adding MCP servers to Claude Code
# Run these in your terminal (not inside a Claude Code session).

# Remote server (recommended type) - Notion:
claude mcp add --transport http notion https://mcp.notion.com/mcp

# Remote server that needs a login - Sentry
# (afterwards, type /mcp inside Claude Code to sign in):
claude mcp add --transport http sentry https://mcp.sentry.dev/mcp

# Local server you built yourself (Lab 9) - change the path to your folder:
claude mcp add --transport stdio team-notes -- \
  uv --directory /ABSOLUTE/PATH/TO/notes-server run notes_server.py

# Share a server with your whole team (writes .mcp.json in the project):
claude mcp add --transport http notion --scope project \
  https://mcp.notion.com/mcp

# Manage servers:
claude mcp list
claude mcp get notion
claude mcp remove notion

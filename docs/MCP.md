# Project Yellowbrick MCP Tools

Project Yellowbrick includes a local MCP stdio server so AI agents can maintain the project manual while building.

## Server

```sh
python3 "/home/pablothethinker/Vektra Industries/Products/Project Yellowbrick/bin/yellowbrick_mcp.py"
```

## Tools

| Tool | Purpose |
|------|---------|
| `yellowbrick_init_project` | Create Yellowbrick files in a project |
| `yellowbrick_status` | Check required framework files |
| `yellowbrick_add_learning` | Add creator-facing learning notes |
| `yellowbrick_explain_code` | Add plain-language explanations of important code |
| `yellowbrick_code_chapter` | Add step-by-step codebase book chapters |
| `yellowbrick_add_decision` | Add technical decision records |
| `yellowbrick_add_checkpoint` | Add human approval checkpoints |
| `yellowbrick_add_visual` | Add charts, metric panels, and flow diagrams |
| `yellowbrick_export_manual` | Export Markdown, browser-reader HTML, PDF, and manifest |
| `yellowbrick_library` | Rebuild the local project manual bookshelf |

## Agent Rule

Agents should call `yellowbrick_add_learning` after meaningful implementation work, `yellowbrick_code_chapter` for full codebase walkthrough chapters, `yellowbrick_explain_code` for smaller important files/modules/functions, `yellowbrick_add_decision` after meaningful technical choices, and `yellowbrick_add_checkpoint` before high-impact changes.

Agents should call `yellowbrick_add_visual` when a chart, metric, or flow diagram would make the manual easier to understand.
Agents should call `yellowbrick_library` after exporting manuals that should appear in the local project Kindle.

High-impact changes include architecture, databases, auth, payments, external APIs, autonomous agents, security, production deployment, destructive commands, and broad refactors.

## Example Tool Call

```json
{
  "name": "yellowbrick_add_learning",
  "arguments": {
    "path": "/path/to/project",
    "title": "Added the reader export",
    "changed": "The project can now generate a browser-readable manual.",
    "why": "The creator needs to understand the project in a comfortable reading format.",
    "files": [
      "web/reader.html: Kindle-style manual layout",
      "lib/yellowbrick_core.py: export logic"
    ],
    "concept": "A manual export converts build context into a durable artifact.",
    "verify": "Run the export command and open the generated reader HTML."
  }
}
```

## Example Visual Tool Call

```json
{
  "name": "yellowbrick_add_visual",
  "arguments": {
    "path": "/path/to/project",
    "title": "Understanding Load by System Area",
    "type": "bar",
    "description": "Compares which parts of the project need the most explanation.",
    "data": [
      { "label": "Auth", "value": 8 },
      { "label": "Database", "value": 6 },
      { "label": "UI", "value": 4 }
    ],
    "insight": "Authentication should get a checkpoint and a deeper creator lesson before the AI continues."
  }
}
```

# Project Yellowbrick

**A technical road system for building with AI without losing human understanding.**

Project Yellowbrick is a local-first framework for AI-assisted software creation. It helps humans and AI agents build fast while maintaining a readable, exportable project manual that explains the system, the decisions, the risks, the visuals, and the codebase itself.

The core idea is simple:

> When AI builds a project, it should also build the project book.

Project Yellowbrick turns AI build activity into a living manual, a browser reader, a PDF, and a local library of project books.

## Why This Exists

AI tools can move from idea to implementation very quickly. That speed is useful, but it can also disconnect the creator from the codebase.

Project Yellowbrick adds an understanding layer:

- The AI records what changed and why.
- The AI explains important code in plain language.
- The AI writes step-by-step codebase chapters with real code excerpts.
- The AI records decisions, checkpoints, visuals, and risks.
- The creator gets a browser-readable manual and a saved PDF.

This is not just documentation after the fact. It is documentation as part of the build process.

## What It Generates

Every Yellowbrick-enabled project can produce:

- A living project road map
- A decision log
- A learning log
- A full codebase manual
- Focused code explanations
- Human approval checkpoints
- Visual charts, metrics, and flow diagrams
- A browser reader
- A PDF manual
- A local Project Yellowbrick library entry

## Core Artifacts

| Artifact | Purpose |
| --- | --- |
| `YELLOWBRICK.md` | Living project road map and operating manual |
| `CODEBASE_MANUAL.md` | Full step-by-step book of how the codebase works |
| `CODE_EXPLANATIONS.md` | Plain-language explanations of important files, modules, functions, and code paths |
| `LEARNING_LOG.md` | In-the-moment explanations that teach the creator as the project evolves |
| `DECISIONS.md` | Technical decision record with context, tradeoffs, and alternatives |
| `CHECKPOINTS.md` | Human approval gates before high-impact changes |
| `VISUALS.json` | Structured visual data rendered into the reader and PDF |
| `AGENTS.md` | Rules for Claude, Codex, Grok, and other AI builders |

## Features

- **Local-first:** no cloud service required.
- **Dependency-free runtime:** Python standard library only.
- **CLI workflow:** initialize projects, append entries, export manuals.
- **MCP server:** lets AI agents maintain the manual directly.
- **PDF export:** creates a portable project manual.
- **Browser reader:** reads like a project book with navigation and reader controls.
- **Local library:** stores exported project manuals in one bookshelf.
- **Visual manual support:** renders bar charts, line charts, metrics, and flows.
- **Codebase book:** explains actual written code in ordered chapters with real snippets.

## Quick Start

Clone the repo:

```sh
git clone https://github.com/PabloTheThinker/project-yellowbrick.git
cd project-yellowbrick
```

Initialize Yellowbrick inside a project:

```sh
python3 bin/yellowbrick.py --path /path/to/project init
```

Check project coverage:

```sh
python3 bin/yellowbrick.py --path /path/to/project status
```

Export the project manual:

```sh
python3 bin/yellowbrick.py --path /path/to/project export
```

This creates:

```txt
/path/to/project/yellowbrick-export/*-manual.md
/path/to/project/yellowbrick-export/*-reader.html
/path/to/project/yellowbrick-export/*-manual.pdf
/path/to/project/yellowbrick-export/yellowbrick-manifest.json
```

It also saves the latest exported project book into:

```txt
yellowbrick-library/manuals/<project>/
```

Serve the local library:

```sh
cd yellowbrick-library
python3 -m http.server 8080 --bind 127.0.0.1
```

Open:

```txt
http://127.0.0.1:8080/
```

## CLI Commands

```sh
python3 bin/yellowbrick.py --path /path/to/project init
python3 bin/yellowbrick.py --path /path/to/project status
python3 bin/yellowbrick.py --path /path/to/project learn "Added authentication"
python3 bin/yellowbrick.py --path /path/to/project explain-code "Auth middleware" --code-area "src/middleware.ts"
python3 bin/yellowbrick.py --path /path/to/project code-chapter "Request lifecycle" --code-area "src/server.ts"
python3 bin/yellowbrick.py --path /path/to/project decide "Use Postgres"
python3 bin/yellowbrick.py --path /path/to/project checkpoint "Add billing provider"
python3 bin/yellowbrick.py --path /path/to/project visual "Build Complexity" --type bar --data "Auth:8" --data "UI:4"
python3 bin/yellowbrick.py --path /path/to/project export
python3 bin/yellowbrick.py library
```

## Codebase Manual Chapters

Yellowbrick is designed to explain the actual codebase, not just summarize commands.

Use `code-chapter` to write a technical book chapter:

````sh
python3 bin/yellowbrick.py --path /path/to/project code-chapter "Request lifecycle" \
  --code-area "src/server.ts and src/routes/*" \
  --matters "This is how outside requests enter the system." \
  --system-fit "The server receives requests, routes them to handlers, and returns responses." \
  --reading-order "Start with the server entry point." \
  --reading-order "Read the route registration next." \
  --step "The process starts when the server boots." \
  --step "Routes are registered." \
  --step "A request enters a route handler." \
  --piece "server bootstrap: starts the runtime" \
  --piece "route handlers: translate HTTP into project behavior" \
  --excerpt '`src/server.ts:12`

```ts
const app = createServer();
registerRoutes(app);
app.listen(port);
```' \
  --safe-changes "Add new routes by following the existing handler structure." \
  --cautions "Do not bypass validation or permission checks." \
  --takeaway "This chapter teaches how the app receives and answers requests."
````

## MCP Server

Project Yellowbrick includes a minimal MCP stdio server:

```sh
python3 bin/yellowbrick_mcp.py
```

Available tools:

| Tool | Purpose |
| --- | --- |
| `yellowbrick_init_project` | Create Yellowbrick files in a project |
| `yellowbrick_status` | Check required framework files |
| `yellowbrick_add_learning` | Add a creator-facing learning note |
| `yellowbrick_explain_code` | Add a focused code explanation |
| `yellowbrick_code_chapter` | Add a step-by-step codebase book chapter |
| `yellowbrick_add_decision` | Add a technical decision record |
| `yellowbrick_add_checkpoint` | Add a human approval checkpoint |
| `yellowbrick_add_visual` | Add a chart, metric panel, or flow diagram |
| `yellowbrick_export_manual` | Generate Markdown, browser reader, PDF, and manifest |
| `yellowbrick_library` | Rebuild the local Project Yellowbrick library |

Example MCP client config:

```json
{
  "command": "python3",
  "args": ["/absolute/path/to/project-yellowbrick/bin/yellowbrick_mcp.py"]
}
```

## Human Checkpoints

AI agents using Yellowbrick should stop and ask for approval before:

- Architecture changes
- Database setup, migrations, or destructive data operations
- Authentication, authorization, roles, sessions, or identity providers
- Payments, billing, financial, or subscription logic
- External APIs, vendor integrations, or service accounts
- Background jobs, autonomous agents, or scheduled automation
- Security, privacy, permissions, secrets, or production config
- Deployment, DNS, hosting, infrastructure, or production changes
- Destructive commands or irreversible operations
- Broad refactors that affect multiple modules

At each checkpoint, the AI should explain:

- What it is about to do
- Why it matters
- What the tradeoffs are
- What could go wrong
- What the creator should understand first

## Visual Manual

Yellowbrick can render structured visuals into the browser reader and PDF.

Supported visual types:

- `bar`
- `line`
- `metric`
- `flow`

Example:

```sh
python3 bin/yellowbrick.py --path /path/to/project visual "Understanding Load by Area" \
  --type bar \
  --description "Compares which parts of the project need the most explanation." \
  --data "Auth:8" \
  --data "Database:6" \
  --data "UI:4" \
  --insight "Authentication should get the deepest creator explanation."
```

## Repository Layout

```txt
bin/
  yellowbrick.py        Human-facing CLI
  yellowbrick_mcp.py    MCP stdio server for AI agents
lib/
  yellowbrick_core.py   Shared framework engine
web/
  reader.html           Browser reader template
templates/
  *.md / *.json         Files copied into Yellowbrick-enabled projects
docs/
  MCP.md                MCP usage notes
```

Generated output is intentionally ignored by git:

```txt
yellowbrick-export/
yellowbrick-library/
```

## Current Status

Project Yellowbrick is an early local framework prototype. It is usable today as a CLI and MCP toolset, but the interface and file formats may evolve as the framework is tested inside more real projects.

## License

MIT License. See [LICENSE](LICENSE).

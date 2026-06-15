# Code Explanations

This file explains important code in plain language so the creator understands how the project works.

Each entry should connect code to behavior, purpose, and safe places to change it.

## Entry Template

```md
## YYYY-MM-DD - File or Module Name

Code area:
`path/to/file`

What this code does:

How it works:

Important functions, classes, or sections:
- `name`: What it controls

Inputs:

Outputs:

What can safely change:

What to be careful with:

Creator explanation:
```

## 2026-06-14 - Manual export engine

Code area:
`lib/yellowbrick_core.py`

What this code does:
Turns Yellowbrick project files into Markdown, browser-reader HTML, PDF, library copies, and catalog metadata.

How it works:
It reads the required project artifacts, builds one manual document, renders HTML with reader controls, writes a dependency-free PDF, copies the latest export into the central library, and rebuilds the bookshelf index.

Important functions, classes, or sections:
- export_manual: coordinates project export and library save
- markdown_to_reader_html: converts manual markdown into the browser reader page
- write_simple_pdf: writes the portable PDF manual
- save_to_library: stores the project book in the central library

Inputs:
Project path, Yellowbrick markdown files, VISUALS.json, and optional output directory.

Outputs:
Manual Markdown, reader HTML, PDF, manifest, central library reader, central library PDF, and catalog/index files.

What can safely change:
Reader styling, library card metadata, visual rendering details, and manifest fields can evolve carefully.

What to be careful with:
Changing required artifact names or export paths affects every Yellowbrick project and MCP client.

Creator explanation:
This is the framework engine. It takes the understanding captured during the build and turns it into a readable project book.

## 2026-06-14 - Browser reader template

Code area:
`web/reader.html`

What this code does:
Defines the on-screen project-book reading experience.

How it works:
The exporter injects manual HTML into this template, then the template builds a table of contents, stores reader preferences, toggles theme, prints to PDF, and updates reading progress.

Important functions, classes, or sections:
- reader-top: persistent top bar with library and PDF links
- reader-progress: scroll progress indicator
- toc script: builds the clickable contents list
- theme and font controls: save reading preferences locally

Inputs:
Generated manual content, title, PDF link, and optional library link.

Outputs:
A self-contained HTML reader page that can be opened directly or served from localhost.

What can safely change:
CSS spacing, typography, colors, and reader controls can change without affecting project data.

What to be careful with:
Template placeholder names must stay aligned with yellowbrick_core.py.

Creator explanation:
This is the part that makes Yellowbrick feel like a local reading app instead of a static documentation dump.

## 2026-06-14 - Yellowbrick CLI command surface

Code area:
`bin/yellowbrick.py`

What this code does:
Provides the human-facing terminal commands for initializing projects, adding learning entries, explaining code, recording decisions/checkpoints, adding visuals, exporting manuals, and rebuilding the local library.

How it works:
The CLI parses command-line arguments, passes structured data into yellowbrick_core.py, and prints the generated or updated file paths back to the user.

Important functions, classes, or sections:
- cmd_init: creates required Yellowbrick files in a project
- cmd_explain_code: records code explanations in CODE_EXPLANATIONS.md
- cmd_export: generates Markdown
- reader HTML
- PDF
- manifest
- and library copies
- build_parser: defines every available Yellowbrick command

Inputs:
Command-line arguments such as --path, titles, descriptions, file paths, visual data, and export options.

Outputs:
Updated Yellowbrick markdown/json artifacts and generated manual files.

What can safely change:
Adding new commands or options is safe when they call shared core functions and are documented.

What to be careful with:
CLI option names should remain stable because humans and automation may depend on them.

Creator explanation:
This file is the control panel for humans. It lets a creator or AI operator update the project manual without manually editing every Yellowbrick artifact.

## 2026-06-14 - Yellowbrick MCP agent tools

Code area:
`bin/yellowbrick_mcp.py`

What this code does:
Exposes Yellowbrick operations as MCP tools so AI agents can maintain manuals, explanations, visuals, and exports while they build.

How it works:
The server reads JSON-RPC messages from stdin, lists available tools, routes tool calls to yellowbrick_core.py functions, and returns structured text results.

Important functions, classes, or sections:
- TOOL_DEFINITIONS: describes the tools agents can call
- TOOLS: maps tool names to Python functions
- handle: routes initialize
- tools/list
- and tools/call messages
- tool_explain_code: lets agents add code explanations to the manual

Inputs:
MCP JSON-RPC messages from an AI client.

Outputs:
JSON-RPC responses and updates to Yellowbrick project artifacts.

What can safely change:
New MCP tools can be added when they wrap stable core functions and include clear schemas.

What to be careful with:
Tool schemas must stay precise because AI agents rely on them to call the framework correctly.

Creator explanation:
This file is what makes Yellowbrick usable by AI agents directly. It gives the AI a structured way to explain code, record decisions, add visuals, and export the project book.

# Project Yellowbrick

A technical road system for building with AI without losing human understanding.

## Mission

Project Yellowbrick helps creators build with AI while staying connected to the systems being created. It turns AI-assisted development into a guided technical path with manuals, checkpoints, decisions, and in-the-moment teaching.

## Map

Project Yellowbrick has five core pieces:

1. A living project manual
2. A technical decision record
3. A learning log for the creator
4. Human checkpoints before high-impact work
5. Agent instructions for Claude, Codex, Grok, and other builders

## Current Path

Define the framework clearly enough that it can be reused inside any AI-assisted project.

The first usable version should include:

- Brand and positioning
- Agent rules
- Project manual template
- Decision log template
- Learning log template
- Checkpoint template
- A starter prompt for AI coding sessions
- A local CLI for initializing and maintaining Yellowbrick files inside real projects

## Checkpoints

Project Yellowbrick requires human checkpoints before changes involving:

- Architecture
- Databases
- Authentication
- Payments
- External APIs
- Automations and agents
- Security or privacy
- Deployment
- Destructive operations
- Large refactors

## Decisions

Key decisions are tracked in `templates/DECISIONS.md` and should be copied into active projects.

## Lessons

The main lesson of the framework is that AI speed must be paired with human understanding. The manual is not documentation written after the build. It is part of the build itself.

## Risks

- The framework could become too heavy if every small change requires documentation.
- The manual could become stale if agents do not update it consistently.
- The AI could over-explain instead of teaching the most relevant concepts.
- Human checkpoints could become performative if they do not explain real tradeoffs.

## Next Steps

1. Test the framework inside a real AI-assisted build.
2. Refine the templates based on what actually helps the creator stay oriented.
3. Package the framework as a reusable starter kit.
4. Create a public-facing explanation of Project Yellowbrick.

## Local System

The first working system is `bin/yellowbrick.py`.

It supports:

- `init`: create Yellowbrick files inside a project
- `status`: verify required Yellowbrick files exist
- `learn`: append creator-facing learning entries
- `explain-code`: append plain-language code explanations
- `code-chapter`: append a step-by-step codebase manual chapter
- `decide`: append technical decision records
- `checkpoint`: append human approval checkpoints
- `visual`: add bar charts, line charts, metrics, and flow diagrams
- `export`: generate a complete Markdown manual, browser-reader HTML, PDF, and manifest
- `library`: generate the local bookshelf page for saved project manuals

## MCP System

The first MCP server is `bin/yellowbrick_mcp.py`.

It exposes Yellowbrick operations as agent-callable tools:

- `yellowbrick_init_project`
- `yellowbrick_status`
- `yellowbrick_add_learning`
- `yellowbrick_explain_code`
- `yellowbrick_code_chapter`
- `yellowbrick_add_decision`
- `yellowbrick_add_checkpoint`
- `yellowbrick_add_visual`
- `yellowbrick_export_manual`
- `yellowbrick_library`

This allows AI builders to maintain the framework while they work instead of relying on the human to manually update the files.

## Reader System

The first reader template is `web/reader.html`.

When a project is exported, Yellowbrick creates a browser-readable manual with:

- Kindle-style reading layout
- Table of contents
- Font-size controls
- Light and night themes
- Rendered charts, metrics, and flow diagrams from `VISUALS.json`
- Print/PDF button
- Print-friendly CSS

The export also creates a dependency-free PDF. The browser reader is the richer experience; the PDF is the portable artifact. Visuals are drawn into both outputs so the manual can teach with structure, comparison, and flow instead of text alone.

## Local Library

Exported projects are saved into `yellowbrick-library/`.

That folder is the local Project Yellowbrick bookshelf. It contains:

- `index.html`: the localhost Kindle-style shelf
- `catalog.json`: machine-readable list of manuals
- `manuals/<project>/reader.html`: the browser book
- `manuals/<project>/manual.pdf`: the saved project PDF
- `manuals/<project>/manual.md`: the Markdown source manual

Serving `yellowbrick-library/` locally gives the creator a single place to read every project manual.

This makes Project Yellowbrick usable as a repeatable workflow, not only a written framework.

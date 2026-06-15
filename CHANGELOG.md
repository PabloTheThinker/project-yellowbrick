# Changelog

All notable changes to Project Yellowbrick are documented here.

## 2026-06-15

### Added

- Added `CODEBASE_MANUAL.md` as the full step-by-step book of the codebase.
- Added `CODE_EXPLANATIONS.md` for shorter plain-language explanations of important files, modules, functions, and code paths.
- Added actual code excerpts to the codebase manual so the generated reader and PDF show real implementation lines.
- Added `yellowbrick code-chapter` for writing full codebase manual chapters.
- Added `yellowbrick explain-code` for writing focused code explanations.
- Added MCP tools:
  - `yellowbrick_code_chapter`
  - `yellowbrick_explain_code`
  - `yellowbrick_library`
- Added `--excerpt` support to `yellowbrick code-chapter` so chapters can include real code snippets with file and line references.
- Added `CODEBASE_MANUAL.md` and `CODE_EXPLANATIONS.md` to the required Yellowbrick project artifact set.
- Added the `Codebase Manual` and `Code Explanations` sections to generated manuals.
- Added a professional grouped sidebar in the browser reader:
  - Major section categories
  - Nested chapter links
  - Section counts
  - Collapsible navigation groups
  - Active-section highlighting
  - Improved mobile sidebar behavior
- Added Project Yellowbrick local library output:
  - `yellowbrick-library/index.html`
  - `yellowbrick-library/catalog.json`
  - `yellowbrick-library/manuals/<project>/reader.html`
  - `yellowbrick-library/manuals/<project>/manual.pdf`
  - `yellowbrick-library/manuals/<project>/manual.md`
- Added `yellowbrick library` command to rebuild the local project bookshelf.
- Added browser-reader improvements:
  - Top reader bar
  - Library link
  - PDF link
  - Reading progress bar
  - Improved book-like page surface
- Added generated visual manual support through `VISUALS.json`.
- Added `yellowbrick visual` for adding bar charts, line charts, metric panels, and flow diagrams.
- Added `yellowbrick_add_visual` MCP tool.
- Added rendered SVG visuals in the browser reader.
- Added vector chart pages in generated PDFs.
- Added dependency-free PDF generation.
- Added central library copies for exported manuals.
- Added Project Yellowbrick’s own dogfood manual, reader, PDF, visual entries, decisions, checkpoints, code explanations, and codebase chapters.

### Changed

- Renamed visible library branding to simply `Project Yellowbrick`.
- Expanded the framework from documentation templates into a usable local system with CLI, MCP tools, export pipeline, browser reader, PDF output, and project library.
- Changed the reader sidebar from a flat table of contents into a categorized navigation system.
- Changed flow visual rendering so long labels wrap instead of truncating.
- Changed CLI flow-node parsing so repeated `--node` values preserve commas inside labels.
- Changed manual exports so every project is also saved into the central local Yellowbrick library.
- Changed generated reader output so project-local readers and library readers receive correct PDF/library links.
- Changed agent instructions to require codebase manual chapters, code explanations, visuals where useful, human checkpoints, and export/library refreshes.

### Fixed

- Fixed exported manual title detection so headings inside code blocks are not mistaken for project titles.
- Fixed flow diagram labels splitting incorrectly on commas.
- Fixed long flow diagram labels being cut off.
- Fixed reader PDF links for project-local and library contexts.
- Fixed missing codebase-level explanation by introducing `CODEBASE_MANUAL.md`.
- Fixed the manual gap where actual implementation lines were absent by adding code excerpt support.

### Verified

- Verified Yellowbrick initialization and status checks against Project Yellowbrick itself.
- Verified CLI commands:
  - `init`
  - `status`
  - `learn`
  - `explain-code`
  - `code-chapter`
  - `decide`
  - `checkpoint`
  - `visual`
  - `export`
  - `library`
- Verified MCP tool listing includes the current Yellowbrick tool surface.
- Verified generated reader contains actual fenced code blocks.
- Verified generated PDF is valid.
- Verified served local reader returns `200 OK`.
- Verified served local PDF returns `200 OK`.
- Verified Project Yellowbrick status passes with all required artifacts present.

## 2026-06-14

### Added

- Established the name and positioning:
  - `Project Yellowbrick`
  - `A technical road system for building with AI without losing human understanding.`
- Created initial framework files:
  - `README.md`
  - `YELLOWBRICK.md`
  - `AGENTS.md`
  - `templates/YELLOWBRICK.project.md`
  - `templates/DECISIONS.md`
  - `templates/LEARNING_LOG.md`
  - `templates/CHECKPOINTS.md`
- Added the first dependency-free local CLI at `bin/yellowbrick.py`.
- Added initial CLI commands:
  - `init`
  - `status`
  - `learn`
  - `decide`
  - `checkpoint`
  - `export`
- Added shared framework engine at `lib/yellowbrick_core.py`.
- Added first MCP stdio server at `bin/yellowbrick_mcp.py`.
- Added browser reader template at `web/reader.html`.
- Added MCP documentation at `docs/MCP.md`.
- Added manual export outputs:
  - Markdown
  - Browser reader HTML
  - PDF
  - Manifest JSON
- Added human checkpoint rules for architecture, databases, auth, payments, APIs, automations, security, deployment, destructive commands, and large refactors.
- Added Project Yellowbrick to `Products/README.md`.

### Verified

- Verified initial CLI help output.
- Verified project initialization into temporary smoke projects.
- Verified learning, decision, and checkpoint entries append correctly.
- Verified manual export generated Markdown, HTML, PDF, and manifest.
- Verified MCP initialize, tools/list, status, and export calls.
- Verified generated PDF files are recognized as valid PDF documents.

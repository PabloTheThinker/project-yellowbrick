# Learning Log

This file teaches the creator how the project works while it is being built.

Each entry should connect the explanation to real files, real behavior, and real decisions.

## Entry Template

```md
## YYYY-MM-DD - Change Name

What changed:

Why it changed:

Files to understand:
- `path/to/file`: What this file does

Concept to understand:

How this affects the project:

Risks or tradeoffs:

What to verify manually:
```

## 2026-06-14 - Dogfooded Project Yellowbrick on itself

What changed:
Initialized missing Yellowbrick artifacts inside the Project Yellowbrick framework folder.

Why it changed:
The framework should be able to track and explain its own development, not only other projects.

Files to understand:
- YELLOWBRICK.md: living framework manual
- DECISIONS.md: self-tracked technical decisions
- LEARNING_LOG.md: creator-facing lessons from framework work
- VISUALS.json: generated visual manual inputs

Concept to understand:
Dogfooding means using the system on itself so design gaps become visible through real use.

How this affects the project:
Project Yellowbrick now has its own manual trail, exportable reader, and PDF artifact.

Risks or tradeoffs:
If self-tracking becomes noisy, entries should stay milestone-level instead of recording every tiny edit.

What to verify manually:
Run status and export on the Project Yellowbrick folder.

## 2026-06-14 - Found and fixed flow-node parsing issue

What changed:
Changed the visual CLI so repeated --node values preserve commas inside flow labels.

Why it changed:
The dogfood export showed one flow step split into multiple unintended nodes.

Files to understand:
- bin/yellowbrick.py: visual command parsing
- VISUALS.json: corrected self-test flow visual

Concept to understand:
Dogfooding should reveal workflow friction that normal unit checks may miss.

How this affects the project:
Flow diagrams can now use natural language labels with commas.

Risks or tradeoffs:
Comma-separated flow entry is no longer supported through the CLI, but repeated --node arguments are clearer.

What to verify manually:
Re-export and inspect the Creator Understanding Loop visual.

## 2026-06-14 - Improved flow chart label wrapping

What changed:
Flow chart labels now wrap across multiple lines instead of cutting off important text.

Why it changed:
The self-export showed that long natural-language flow steps were truncated in the reader visual.

Files to understand:
- lib/yellowbrick_core.py: flow SVG and PDF rendering

Concept to understand:
Visuals must preserve meaning, not just fit inside the shape.

How this affects the project:
Generated manuals can use clearer workflow labels in browser and PDF visuals.

Risks or tradeoffs:
Very long labels still need concise wording to stay readable.

What to verify manually:
Re-export and inspect the Creator Understanding Loop visual.

## 2026-06-14 - Added local project Kindle library

What changed:
Export now saves each project manual into a central yellowbrick-library folder with a bookshelf index page.

Why it changed:
The framework should feel like a localhost Kindle for projects, not just a one-off HTML export.

Files to understand:
- lib/yellowbrick_core.py: library archive and index generation
- web/reader.html: improved book-like reader screen
- bin/yellowbrick.py: library command

Concept to understand:
A project manual becomes more useful when it is part of a browsable library of project books.

How this affects the project:
Creators can serve one local Yellowbrick library and open any project manual, PDF, or Markdown source from there.

Risks or tradeoffs:
The central library currently stores the latest export per project slug; version history can be added later.

What to verify manually:
Export Project Yellowbrick and serve yellowbrick-library/index.html.

## 2026-06-14 - Added full codebase manual chapters

What changed:
Added CODEBASE_MANUAL.md as the complete step-by-step book of the codebase and wrote full chapters for Project Yellowbrick.

Why it changed:
The manual should explain the written code in order, like a technical book, not only add short explanation entries.

Files to understand:
- CODEBASE_MANUAL.md: full codebase book
- lib/yellowbrick_core.py: export now includes the codebase manual
- bin/yellowbrick.py: code-chapter command
- bin/yellowbrick_mcp.py: yellowbrick_code_chapter tool

Concept to understand:
A complete project manual needs codebase chapters that explain flows across files, not isolated summaries.

How this affects the project:
The generated PDF and reader now teach how the Yellowbrick codebase works step by step.

Risks or tradeoffs:
The codebase manual must be kept current as implementation changes.

What to verify manually:
Export the manual and confirm the Codebase Manual section appears in reader and PDF.

## 2026-06-15 - Added project changelog

What changed:
Created CHANGELOG.md to record notable Project Yellowbrick changes and verification milestones.

Why it changed:
The framework needs a durable release history as it grows from concept into a working local system.

Files to understand:
- CHANGELOG.md: chronological project change history

Concept to understand:
A changelog gives the creator and future AI agents a fast way to understand what changed, when, and why.

How this affects the project:
Project Yellowbrick now has a human-readable change history alongside the living manual and generated book.

Risks or tradeoffs:
The changelog must be maintained when framework behavior changes.

What to verify manually:
Read CHANGELOG.md and re-export the manual.

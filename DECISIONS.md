# Decisions

This file records meaningful technical decisions made during the project.

## Decision Template

```md
## YYYY-MM-DD - Decision Title

Status: Proposed | Accepted | Rejected | Replaced

Context:
What problem are we solving?

Decision:
What did we choose?

Why:
Why does this choice fit the project?

Alternatives:
What else did we consider?

Tradeoffs:
What do we gain and what do we give up?

Creator Explanation:
Explain this decision in the creator's language.

Follow-up:
What should be checked later?
```

## 2026-06-14 - Use dependency-free visuals first

Status: Accepted

Context:
The user wants AI-generated graphs inside manuals and PDFs.

Decision:
Render visuals from structured VISUALS.json data using built-in SVG and PDF drawing code.

Why:
This keeps the framework usable immediately by local agents without installing charting or PDF libraries.

Alternatives:
- Use a full charting library and browser PDF renderer
- Generate static image files for every chart

Tradeoffs:
The current approach is portable and agent-friendly, but advanced chart types and polished layout controls can be added later.

Creator Explanation:
The AI can describe a chart as data, and Yellowbrick turns that data into visuals for the reader and PDF.

Follow-up:
Test the same visual workflow inside a separate real software project.

## 2026-06-14 - Store exported manuals in a central local library

Status: Accepted

Context:
The desired experience is a localhost Kindle for project manuals.

Decision:
Keep project-local exports and also copy the latest manual into Project Yellowbrick/yellowbrick-library/manuals/<project>.

Why:
This preserves each project export while creating one stable local bookshelf for reading.

Alternatives:
- Only serve each project export folder separately
- Only keep a central library and remove project-local exports

Tradeoffs:
The approach duplicates files, but it makes the system easier to browse and keeps each project self-contained.

Creator Explanation:
Each project still owns its manual, and Yellowbrick also keeps a central reading copy for the local library.

Follow-up:
Add versioned manual history when the framework needs snapshots over time.

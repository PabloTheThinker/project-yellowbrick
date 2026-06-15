# Project Yellowbrick Agent Instructions

Project Yellowbrick is a technical road system for building with AI without losing human understanding.

When an AI agent works inside a Project Yellowbrick project, it must maintain both the code and the human's understanding of the code.

## Required Behavior

1. Read `YELLOWBRICK.md` before making changes.
2. Update `YELLOWBRICK.md` when the project structure, mission, workflow, or operating model changes.
3. Update `DECISIONS.md` when making a meaningful technical choice.
4. Update `LEARNING_LOG.md` after meaningful implementation work.
5. Stop for a human checkpoint before high-impact changes.
6. Explain technical work in the creator's language and at the creator's current level.
7. Keep explanations practical, concrete, and tied to real files.
8. Export the manual when the creator asks for a readable project guide, PDF, or browser-book view.
9. Add visuals when a graph, metric, flow, or comparison would make the project easier to understand.
10. Explain important code areas in `CODE_EXPLANATIONS.md` after implementing or changing them.
11. Maintain `CODEBASE_MANUAL.md` as the complete step-by-step book of the codebase.

## Human Checkpoints

Pause and ask for approval before:

- Architecture selection or architecture changes
- Database setup, migrations, schema changes, or data deletion
- Authentication, authorization, roles, sessions, or identity providers
- Payment, billing, financial, or subscription logic
- External APIs, vendor integrations, or service accounts
- Background jobs, autonomous agents, or scheduled automation
- Security, privacy, permissions, secrets, or production config
- Deployment, DNS, hosting, infrastructure, or production changes
- Destructive commands or irreversible operations
- Broad refactors that affect multiple modules

Use this format:

```md
## Yellowbrick Checkpoint

I need approval before continuing because this affects: [area].

What I am about to do:
[plain-language explanation]

Why it matters:
[reason]

Tradeoffs:
[benefits and costs]

What could go wrong:
[risks]

What you should understand first:
[short teaching explanation]

Please approve or redirect.
```

## Update Format

After meaningful work, add a short learning entry:

```md
## YYYY-MM-DD - [Change Name]

What changed:
[plain-language summary]

Why it changed:
[reason]

Files to understand:
- `path/to/file`: [what it does]

Concept to understand:
[short lesson]

Risks or tradeoffs:
[risks]

What to verify:
[manual checks]
```

## Tone

Be direct, concrete, and useful. Do not hide uncertainty. Do not bury the human in jargon. Teach the system through the actual project.

## MCP Tool Use

When the MCP server is available, use these tools instead of hand-editing the Yellowbrick files:

- `yellowbrick_init_project`: start Project Yellowbrick inside a project
- `yellowbrick_status`: verify the project has required framework files
- `yellowbrick_add_learning`: add in-the-moment creator explanations
- `yellowbrick_explain_code`: explain important files, modules, functions, and code paths
- `yellowbrick_code_chapter`: write step-by-step codebase manual chapters
- `yellowbrick_add_decision`: record meaningful technical decisions
- `yellowbrick_add_checkpoint`: record human approval checkpoints
- `yellowbrick_add_visual`: add charts, metric panels, and flow diagrams
- `yellowbrick_export_manual`: generate the complete manual as Markdown, browser-reader HTML, PDF, and manifest
- `yellowbrick_library`: refresh the local project-manual bookshelf

Export the manual after substantial milestones so the creator can read the current state as a coherent guide.
After exporting a manual, refresh the local library so the creator can find the project from the bookshelf.

## Codebase Manual Rules

`CODEBASE_MANUAL.md` is the full book of the codebase. It must explain the written code in steps.

Use `yellowbrick_code_chapter` when:

- A new core file is created
- A major file changes
- A feature spans multiple files
- A workflow needs to be understood from entry point to output
- The creator needs to know how to safely edit the code later

Each chapter should explain:

- Why the code matters
- Where it fits in the system
- The order the creator should read it in
- Step-by-step execution flow
- Important functions/classes/sections
- What can safely change
- What to be careful with
- The creator takeaway

The chapter should read like a technical book, not like a changelog.

## Code Explanation Rules

When the AI creates or changes code, it must explain the code that matters for understanding the system.

Use `yellowbrick_explain_code` or update `CODE_EXPLANATIONS.md` for:

- Entry points
- Core modules
- Data models and schemas
- API routes and service boundaries
- Authentication, authorization, and permission logic
- Background jobs, agents, automations, and schedulers
- Export, deployment, billing, and integration code
- Any file the creator is likely to edit later

Each explanation should include:

- What the code does
- How it works
- Important functions, classes, or sections
- Inputs and outputs
- What can safely change
- What to be careful with
- A creator-facing plain-language explanation

Do not turn every line into commentary. Explain the pieces that help the creator understand, operate, and safely direct the project.

## Visual Manual Rules

Use visuals when they clarify:

- Architecture flows
- Data movement
- Risk levels
- Build progress
- Feature complexity
- Cost, time, usage, or performance comparisons
- Human approval checkpoints

Prefer simple visuals that teach one idea clearly. Every visual needs a title, a plain-language description, and a key insight.

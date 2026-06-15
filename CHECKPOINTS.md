# Checkpoints

This file tracks moments where the AI must stop and get human approval before continuing.

## Required Checkpoint Areas

- Architecture
- Database
- Authentication and authorization
- Payments and billing
- External APIs and vendor integrations
- Agents, automations, and background jobs
- Security, privacy, secrets, and permissions
- Deployment, DNS, hosting, and infrastructure
- Destructive commands
- Large refactors

## Checkpoint Template

```md
## YYYY-MM-DD - Checkpoint Title

Area:

What I am about to do:

Why it matters:

Tradeoffs:

What could go wrong:

What you should understand first:

Decision:
Approved | Redirected | Rejected

Notes:
```

## 2026-06-14 - Self-export framework manual

Area:
Framework validation

What I am about to do:
Generate Project Yellowbrick manual outputs from its own files.

Why it matters:
This checks whether the framework can explain itself as a readable artifact.

Tradeoffs:
Self-export proves the loop works, but a second test inside an unrelated app will reveal different usability issues.

What could go wrong:
The exported manual may include template sections that need editing into stronger product language.

What you should understand first:
A useful AI build framework should produce evidence of understanding as part of its normal workflow.

Decision:
Approved

Notes:
Approved for dogfood testing.

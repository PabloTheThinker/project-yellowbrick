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

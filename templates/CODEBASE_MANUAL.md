# Codebase Manual

This is the book of the codebase.

It explains the project code step by step, in reading order, so the creator can understand how the system works across files instead of only seeing isolated notes.

## How To Read This Codebase

Start here:

1. Read the system map.
2. Read the main execution flows.
3. Read each file chapter.
4. Read the change guide before editing.
5. Read cautions before changing shared behavior.

## Chapter Template

```md
## Chapter Title

Code area:
`path/to/file-or-module`

Why this chapter matters:

Where this fits in the system:

Reading order:
1. First thing to understand
2. Second thing to understand

Step-by-step walkthrough:
1. What happens first
2. What happens next
3. What the code returns or changes

Important code pieces:
- `name`: What it does and why it matters

Code excerpts:
`path/to/file:line`

```language
actual code lines
```

How to safely change this area:

What to be careful with:

Creator takeaway:
```

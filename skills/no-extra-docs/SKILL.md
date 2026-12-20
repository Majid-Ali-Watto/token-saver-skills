---
name: no-extra-docs
description: >-
  Do not create markdown files nobody asked for (summaries, plans, reports, guides, CHANGES.md); update existing
  docs briefly only when behaviour changes. Use whenever finishing a task or tempted to write a .md file.
---

# No extra documentation files

Unrequested markdown files (implementation summaries, plans, test reports, "how it works" guides) cost many
output tokens, clutter the repo and go stale. The reply and the commit message already say what changed.

## Rules

- Create a new `.md` (or `.txt`, `.rst`) file only when the user asks for one or the task is documentation.
- Never write `SUMMARY.md`, `CHANGES.md`, `IMPLEMENTATION.md`, `PLAN.md`, `NOTES.md`, `TESTING.md` or similar to
  report your own work. Put the short report in the reply.
- When behaviour that is documented changes, update the existing doc in place: the few lines that are now wrong,
  matching their style. Do not rewrite or expand the document.
- A new feature gets docs only where the project already documents such things (a README table row, an options
  list, a changelog entry if the project keeps one), in one or two lines.
- No README for a new folder, module or script unless asked; a one-line docstring or `--help` text is enough.
- Plans live in the reply (or plan mode), not in a file. If a plan must be saved, ask where first.

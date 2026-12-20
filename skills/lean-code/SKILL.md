---
name: lean-code
description: >-
  Write the least code that solves the task: no boilerplate, no speculative abstractions, options or defensive
  checks, existing helpers and the standard library first. Use whenever writing new code or a new feature.
---

# Lean code

Code that is not needed still costs tokens to write, read, review and maintain. Write what the task needs today.

## Rules

- Solve the stated problem only. No options, flags, config or extension points nobody asked for.
- Reuse first: search the project for an existing helper, type or pattern before writing one, and follow it.
  Then the standard library, then a dependency the project already has. Add a new dependency only when asked.
- No abstraction for one use: no interface with one implementation, no factory, manager or wrapper class around a
  single function, no base class "for later". Plain functions beat classes when there is no state.
- No defensive code for cases that cannot happen: no `None` checks on values that are never `None`, no
  `try/except` that only logs and re-raises, no validation already done by the caller or the type system.
- Handle errors where something can actually be done about them; let the rest propagate.
- No dead code: no commented-out code, unused parameters, placeholder `TODO` stubs or example usage blocks.
- Prefer the shorter clear form: early returns over nested `if`, a comprehension over a loop that appends, a
  built-in over a hand-written loop. Shorter must not mean cryptic.
- Keep logging to what an operator needs; no log line per step.
- Tests: follow the project's norm. Test the behaviour that changed, not every getter, and do not duplicate cases.

## Before finishing

Re-read the diff once and delete what the task does not need: unused imports, helpers used once that could be
inline, branches that cannot run.

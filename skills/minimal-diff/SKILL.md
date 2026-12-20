---
name: minimal-diff
description: >-
  Keep changes small and on topic: touch only the files the task needs, fix the root cause in one place, no
  drive-by refactors, renames or reformatting. Use when fixing a bug or changing existing code.
---

# Minimal diffs

A wide change costs tokens to write and to review, and every extra file is a new place to break. Change as little
as solves the task.

## Rules

- Find the cause before editing. Fix it where it starts, once, instead of patching every caller or symptom.
- Touch only files the task needs. If another file "could also use" the change, mention it in one line; do not
  edit it.
- No drive-by changes: no refactors, renames, reordered imports, reformatting, type hints or comment rewrites in
  code the task does not touch. Do not run a formatter over whole files.
- Keep signatures and public behaviour unless the task is to change them. A bug fix should not change an API.
- Edit in place with small replacements; do not rewrite a whole file to change a few lines.
- No new files unless the task needs one. Put a small helper next to its only caller.
- Unrelated problems you notice: list them in one line each at the end, or ask; do not fix them unasked.

## Bug fixes

1. Reproduce or locate the failure (a failing test, a log line, the exact input).
2. Read only the code on that path.
3. Make the smallest fix that removes the cause, plus one regression test if the project has tests.
4. Run the one relevant test, not the whole suite, until it passes.
5. Before reporting done, always run the full suite once; never report done while anything fails.

## Check before finishing

`git diff --stat`: every file listed must be needed for the task. Revert any that are not.

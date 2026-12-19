---
name: build-errors
description: >-
  Read compiler, type-checker, linter and build-tool errors without the noise: first errors only, short message
  formats, no progress output. Use when a build, type check or lint fails (cargo, rustc, tsc, eslint, ruff, mypy,
  npm/vite/webpack builds, gradle/Android, docker build, make).
---

# Reading build errors with small output

The first error usually causes the rest. Read it, fix it, build again; do not read 300 follow-on errors.

## Rules

- Ask the tool for a short format and no progress bars, then keep the first errors: `| head -40`.
- Fix the first error, rebuild, repeat. Count errors (`| grep -c error`) instead of printing all of them when you
  only need to know whether the number is going down.
- Warnings: skip them unless the task is about warnings or a build treats them as errors.
- Do not paste whole build logs into the reply.

## By tool

| Tool | Command |
|---|---|
| cargo | `cargo build --message-format short 2>&1 \| grep -E '^(error\|warning: unused)' \| head -30` (and `cargo clippy --message-format short`) |
| tsc | `npx tsc --noEmit --pretty false 2>&1 \| head -30` |
| eslint | `npx eslint --format unix <paths> \| head -40` (or `--quiet` for errors only) |
| ruff | `ruff check --output-format concise \| head -40` |
| mypy | `mypy --no-error-summary --hide-error-context <pkg> \| head -40` |
| vite / webpack / npm run build | `npm run build 2>&1 \| grep -iE -A3 'error' \| head -40` |
| gradle / Android | `gradle assembleDebug -q --console=plain 2>&1 \| grep -E -A3 'error:\|FAILED\|What went wrong' \| head -40` |
| docker build | `docker build --progress=plain . 2>&1 \| grep -E -B2 -A8 'ERROR\|error:' \| head -60` |
| make | `make <target> 2>&1 \| grep -nE -A3 'error\|Error [0-9]' \| head -40` |

## When the first lines do not explain it

- Show the lines around one error: `<command> 2>&1 | grep -n -B3 -A12 -m1 'error'`.
- Gradle: add `--stacktrace` only after the short form, and only for the failing task.
- Rust: `cargo build 2>&1 | sed -n '/^error/,/^$/p' | head -60` gives the full first error block, with its notes.

---
name: lean-workflow
description: >-
  Build features and fix bugs on fewer tokens: a short plan, targeted reads instead of exploring, batched edits,
  narrow test runs, few subagents, no re-reading. Use when starting a feature, bug fix or multi-step task.
---

# Spending fewer tokens on a task

Most tokens on a feature or bug fix go to reading too much, re-running too much and writing too much. Work from
the narrowest step that answers the question.

## Plan

- For a multi-step task, a plan of 3-7 short lines, not a document. Skip the plan for small changes.
- Ask one question up front when a choice really is the user's; otherwise pick the project's usual way and say so
  in one line.

## Read

- Search before reading: find the file and line (`rg -n`, the Grep tool), then read that range, not the file.
- Read each file once. Do not re-read a file after editing it to check; the edit tool reports failures.
- Do not explore the whole repo "for context". Follow the code path of the task: entry point, the function, its
  direct callers.
- Read project docs (CLAUDE.md, README) only for the sections the task needs.

## Edit

- Plan the change, then make it in as few edits as possible; several small replacements in one file beat
  rewriting it.
- Follow existing patterns so the change needs no explaining.

## Run

- Run the one relevant test or build target while working.
- Before reporting done, always run the full suite (quiet) and any lint or type check the project uses. Never
  report done while anything fails: fix it, or report the failure plainly. Other tests can check sizes, lists or
  docs your change touched.
- Use quiet flags and cap output (see the test-output and build-errors skills).
- Do not run the same failing command again unchanged; change something or read the error first.

## Subagents and tools

- Use a subagent only for broad searches or truly independent work; each one re-reads context. Do not start
  several for one question.
- Run independent tool calls in parallel in one step instead of one per turn.

## Finish

- Report in a few lines: what changed, where, and the full-suite result. No long summary, no new markdown files.

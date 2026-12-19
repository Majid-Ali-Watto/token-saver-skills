---
name: git-compact
description: >-
  Inspect git history, diffs, branches and GitHub pull requests with compact output: one-line logs, diff stats
  before diffs, one file at a time, gh with chosen JSON fields. Use when reviewing changes, reading history,
  checking status, comparing branches, or reading PRs, issues and CI runs with gh.
---

# Git and GitHub with small output

A full `git log`, `git diff` or `gh pr view` can be thousands of lines. Get the overview first, then open only the
parts that matter.

## Rules

- Overview before detail: `--stat` / `--name-status` first, then the diff of one file.
- Always limit history: `-n 20`, `--since`, a path, or a range.
- Exclude lockfiles and generated files from diffs unless they are the point.
- `gh`: always `--json <fields>` (with `--jq` when you need one value) instead of the default human output.
- Never use a pager: add `--no-pager` or set `GIT_PAGER=cat` if output would page.

## Status and history

```bash
git status --short --branch
git log --oneline -n 20
git log --oneline --since '2 weeks ago' -- path/
git log -n 5 --format='%h %ad %an %s' --date=short
git log -S 'functionName' --oneline -n 10            # commits that added or removed a string
git blame -L 40,60 --date=short path/file            # only the lines you care about
```

## Diffs

```bash
git diff --stat                                      # what changed, how much
git diff --name-status main...HEAD                   # files changed on this branch
git diff -- path/one/file                            # then one file
git diff -U1 -- path/one/file                        # less context
git diff -- . ':!package-lock.json' ':!*.lock' ':!dist/'
git show --stat <sha>                                # one commit's overview
git show <sha> -- path/one/file
```

## Branches

```bash
git branch -vv --sort=-committerdate | head -15
git log --oneline main..HEAD                         # commits on this branch only
git rev-list --left-right --count main...HEAD        # behind / ahead
```

## GitHub CLI

```bash
gh pr list --json number,title,author,isDraft --jq '.[] | "\(.number) \(.title) @\(.author.login)"'
gh pr view <n> --json title,state,mergeable,reviewDecision,statusCheckRollup \
  --jq '{title,state,mergeable,reviewDecision,checks:[.statusCheckRollup[]|{name,conclusion}]}'
gh pr diff <n> --name-only
gh pr diff <n> | sed -n '/^diff --git a\/path\/file/,/^diff --git/p'   # one file of a PR
gh api repos/{owner}/{repo}/pulls/<n>/comments --jq '.[] | "\(.path):\(.line) \(.body[0:200])"'
gh run list -L 5 --json databaseId,name,conclusion,headBranch
gh run view <id> --log-failed | tail -60              # only the failed steps' logs
gh issue view <n> --json title,state,body --jq '.title, .state, .body[0:1500]'
```

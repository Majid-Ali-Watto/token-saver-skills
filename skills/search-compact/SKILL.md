---
name: search-compact
description: >-
  Search code and files with small output: file lists and counts before matches, type filters, capped matches
  per file, vendored and generated folders skipped. Use with rg, grep or find to locate code, text or files.
---

# Searching code with small output

One broad `grep -r` can print every minified bundle and lockfile in the repo. Find which files match, then read
the matches in the few that matter.

## Rules

- Files first: `rg -l` (or `-c` for counts), then the matches of one or two files.
- Narrow by type or path: `-t py`, `-g '*.ts'`, a folder. Never search `/` or `~` as a whole.
- Skip noise: `rg` already respects `.gitignore`; with `grep` add `--exclude-dir={node_modules,dist,build,.git,venv}`.
- Cap everything: `-m 5` matches per file, `| head -40` overall, `-M 200` to drop minified lines.
- Prefer the dedicated search tool when the harness has one (Grep/Glob); the same rules apply.

## rg (ripgrep)

```bash
rg -l 'pattern' src/                                 # which files
rg -c 'pattern' -t py | sort -t: -k2 -nr | head      # where it is most used
rg -n -m 5 -M 200 'pattern' src/ | head -40          # matches, capped per file and per line
rg -n -C 2 -m 3 'def handle_order' src/orders.py     # a little context in one file
rg -n -w 'userId' -g '!*.test.*' -g '!**/migrations/**'
rg --files -g '*config*' | head -30                   # find files by name
```

## grep and find, when rg is missing

```bash
grep -rlI --exclude-dir={node_modules,dist,build,.git,venv} 'pattern' . | head -30
grep -rnI -m 5 --include='*.py' 'pattern' src/ | cut -c1-200 | head -40
find . -name '*.yml' -not -path '*/node_modules/*' -not -path '*/.git/*' | head -30
find . -type f -size +1M -not -path './.git/*' | head    # big files to avoid reading
```

## Definitions, not every use

Search for the definition form first: `rg -n '^(export )?(async )?function name\b|def name\(|class Name\b'`.
Look for callers only when the task needs them, and count them before listing them.

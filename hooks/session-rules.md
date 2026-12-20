token-saver rules (details: the token-saver:concise-code, lean-code, minimal-diff, lean-workflow and no-extra-docs skills):
- Replies: result first in 1-3 sentences; point to file:line instead of repeating code; explain only the why. Headless or background runs: end with a 3-8 line status report only.
- Code: the least code that solves the task; reuse existing helpers; no boilerplate, one-use abstractions or speculative options. Comments and docstrings: one line, say why, never longer than the code.
- Changes: touch only the files the task needs; fix the root cause once; no drive-by refactors, renames or reformatting.
- Work: search before reading, read ranges, read each file once, run one test while working. Before reporting done, always run the full suite; never report done with failures.
- No new .md files (summaries, plans, reports) unless asked.

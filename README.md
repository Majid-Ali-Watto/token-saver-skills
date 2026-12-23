# Token Saver Skills

Skills for [Claude Code](https://claude.com/claude-code) that keep command output small. Running tests, builds,
`git diff`, `docker logs`, `journalctl`, `curl`, Jira lookups or SQL queries often prints thousands of lines, and
every line the model reads costs tokens and pushes useful context out. These skills teach Claude to ask each tool
for only what the task needs, such as failures instead of the whole test log, the first compiler error, a diff stat
before the diff, chosen JSON fields or a capped log tail, and to widen only when the narrow answer is not enough.

They change nothing in your projects. Each skill is a page of instructions that Claude loads only when the task
matches it, so only its one-line description sits in the context until then.

## The skills

| Skill | Use it for | How it keeps output small |
|---|---|---|
| [`test-output`](skills/test-output/SKILL.md) | Running and fixing tests: pytest, unittest, jest, vitest, cargo, go, gradle, make | Quiet flags, short tracebacks, stop at the first failure, re-run one test |
| [`build-errors`](skills/build-errors/SKILL.md) | Failing builds, type checks and lint: cargo, tsc, eslint, ruff, mypy, npm builds, gradle/Android, docker build | Short message formats, first errors only, no progress output |
| [`git-compact`](skills/git-compact/SKILL.md) | History, diffs, branches, pull requests, CI runs with `gh` | One-line logs, `--stat` before diffs, one file at a time, `gh --json` fields |
| [`docker-debug`](skills/docker-debug/SKILL.md) | Containers that are down, unhealthy or restarting; container logs and config | `--format` fields, capped and filtered logs, env var values never printed |
| [`service-logs`](skills/service-logs/SKILL.md) | systemd services and the journal | `--no-pager`, `-n`, `--since`, `-p warning`, `systemctl show` fields |
| [`api-debug`](skills/api-debug/SKILL.md) | REST, GraphQL, webhook and MCP endpoints with curl | Status and timing first, `jq` fields, capped bodies, tokens never echoed |
| [`jira-compact`](skills/jira-compact/SKILL.md) | Reading and searching Jira via an MCP server, the REST API or a CLI | Chosen fields, small pages, trimmed descriptions and comments |
| [`db-compact`](skills/db-compact/SKILL.md) | SQLite, PostgreSQL, MySQL/MariaDB, SQL Server, database MCP servers | One table's schema, counts first, named columns, row limits, unboxed output |
| [`kafka-grpc-debug`](skills/kafka-grpc-debug/SKILL.md) | Kafka topics, consumer lag and messages; gRPC calls with grpcurl | Only lagging partitions, capped message peeks, one method described, `jq` fields |
| [`search-compact`](skills/search-compact/SKILL.md) | Finding code, text or files with rg, grep or find | File lists and counts before matches, type filters, capped matches, vendored folders skipped |
| [`file-read-compact`](skills/file-read-compact/SKILL.md) | Big source, generated, JSON, CSV or log files | Size first, line ranges, one function, `jq` shape before data |
| [`k8s-debug`](skills/k8s-debug/SKILL.md) | Pods that crash, stay pending or not ready; stalled rollouts; pod logs | Custom columns, capped logs, warning events only, trimmed `describe` |
| [`deps-compact`](skills/deps-compact/SKILL.md) | npm, pnpm, yarn, pip, uv, poetry, cargo, go, gradle dependencies | Top level only, "why" for one package, audit counts then high/critical |
| [`ci-logs`](skills/ci-logs/SKILL.md) | Failed GitLab CI and Jenkins pipelines | Failed jobs only, log tails, ANSI stripped, first error grepped |
| [`web-fetch-compact`](skills/web-fetch-compact/SKILL.md) | Docs, READMEs, changelogs and pages by URL | Raw/text sources first, HTML to text, one section, capped length |
| [`process-net`](skills/process-net/SKILL.md) | Ports in use, busy processes, memory, full disks | `ss`/`ps` with chosen columns, top 10 sorted, `du` one level at a time |
| [`concise-code`](skills/concise-code/SKILL.md) | Writing, changing or explaining code | Replies that point to `file:line` instead of repeating code, one-line why-comments, docstrings no longer than the function |
| [`lean-code`](skills/lean-code/SKILL.md) | Writing new code and features | No boilerplate, no one-use abstractions or speculative options, existing helpers first |
| [`minimal-diff`](skills/minimal-diff/SKILL.md) | Bug fixes and changes to existing code | Only the needed files, root cause fixed once, no drive-by refactors or reformatting |
| [`lean-workflow`](skills/lean-workflow/SKILL.md) | Features, bug fixes, multi-step tasks | Short plan, targeted reads, no re-reading, narrow test runs, few subagents |
| [`no-extra-docs`](skills/no-extra-docs/SKILL.md) | Finishing a task | No unrequested summary/plan/report `.md` files; existing docs updated in a line or two |

The plugin also has a `SessionStart` hook that adds five lines of working rules (short replies, lean code, small
diffs, targeted reads, no unrequested `.md` files) to every session, headless runs included, for about 200 tokens.
Skills load only when a task matches them; the hook makes those rules apply every time. To turn it off, disable
the plugin's hooks or install the skills as personal skills instead of the plugin.

Every skill is read-only by default: it tells Claude to ask before anything that changes state (restarting a
service, deleting a container, writing to a database, calling a non-local API that changes data), and never to
print secrets.

## Does it save tokens?

A small A/B test (December 2026): Claude Code with Sonnet in headless mode on a copy of a small Python project,
without user settings, three tasks run three times each with the plugin on and off.

| Task (average of 3 runs) | Cost, off → on | Total tokens, off → on |
|---|---|---|
| Fix a failing test | $0.130 → $0.114 (12% less) | 395k → 311k (21% less) |
| Summarise git history | $0.081 → $0.066 (18% less) | 135k → 104k (23% less) |
| Explain request size limits | $0.185 → $0.147 (20% less) | 429k → 382k (11% less) |
| **All 9 runs** | **$1.19 → $0.98 (17% less)** | **2.88M → 2.39M (17% less)** |

Read it with care:

- The sample is small and runs varied a lot: the plugin was cheaper in 6 of 9 pairs.
- Claude loaded no skill in any run, so the test says nothing about the skills themselves, only the plugin as a whole
  (most likely its startup rules).
- The bug was fixed in every run. Answers with the plugin on were shorter; the history summaries were not graded.

### With the skill forced, on noisy tasks

A second test used small made-up projects that print a lot of output. The runs with the plugin on started with the
matching skill (`/token-saver:test-output`, `build-errors`, `file-read-compact` or `git-compact`), five runs each.

| Task (average of 5 runs) | Cost, off → on | Total tokens, off → on | Command output read |
|---|---|---|---|
| Fix failing tests | $0.058 → $0.057 (2% less) | 205k → 173k (16% less) | 31% less |
| Fix a broken build | $0.084 → $0.078 (7% less) | 357k → 327k (8% less) | 66% less |
| Find a cause in a log | $0.095 → $0.077 (19% less) | 260k → 204k (22% less) | 36% less |
| Review a large diff | $0.080 → $0.072 (10% less) | 234k → 204k (13% less) | no change |
| **All 20 runs** | **10% less** | **14% less** | **34% less** |

All 40 runs gave the right result, and the plugin was cheaper in 15 of 20 pairs. The saving is modest because Claude
often trims output by itself. The test does not separate the forced skill from the startup rules, and some commands
were blocked by permissions, more often with the plugin off.

## Install

### As a plugin (recommended)

In Claude Code:

```
/plugin marketplace add Majid-Ali-Watto/token-saver-skills
/plugin install token-saver@token-saver-skills
```

The skills then show up as `token-saver:test-output`, `token-saver:git-compact` and so on. Update later with
`/plugin marketplace update token-saver-skills`.

### As personal skills (no plugin)

Copy the skills you want into your personal skills folder, which every project sees:

```bash
git clone https://github.com/Majid-Ali-Watto/token-saver-skills.git
mkdir -p ~/.claude/skills
cp -r token-saver-skills/skills/* ~/.claude/skills/
```

Or link them, so a `git pull` updates them:

```bash
for s in token-saver-skills/skills/*/; do ln -sfn "$(realpath "$s")" ~/.claude/skills/"$(basename "$s")"; done
```

Only some of them: copy or link just those folders, for example
`cp -r token-saver-skills/skills/{test-output,git-compact,search-compact} ~/.claude/skills/`. Copy whole folders:
some skills keep extra files next to `SKILL.md` (such as `kafka-grpc-debug/grpc.md`).

**Updating:** `git pull` updates linked skills, but a release can add new skill folders, which are not linked
yet: run the link loop again after pulling (it is safe to re-run). Copied skills need the `cp` again.
Version 1.1.0 added `search-compact`, `file-read-compact`, `k8s-debug`, `deps-compact`, `ci-logs`,
`web-fetch-compact` and `process-net`.

To use them in one project only, copy them into that project's `.claude/skills/` instead.

Don't install the same skills both ways, or Claude Code will list them twice.

## Pair it with a Stop hook (recommended)

The rules ask Claude to run the full test suite before it reports a task done, but rules are only advice. In an A/B
test on a real project, Claude with the token-saver rules wrote about 30% less code, yet two of three runs reported
"done" with a broken test. A hook enforces what a rule can only ask for.

[`examples/stop-hook/`](examples/stop-hook/) holds a project Stop hook that does this:

- When Claude tries to finish and files other than `.md` and `.claude/` have uncommitted changes, it runs the tests.
  With no changes it does nothing, so questions cost no time.
- If they fail, it blocks once and gives Claude the failures (passing lines dropped) to fix or report.
- If they still fail, it lets Claude stop, so it cannot loop, and shows you a warning.

It is per project because every project's test command differs, so it is not part of the plugin. To add it:

```bash
mkdir -p .claude/hooks
cp token-saver-skills/examples/stop-hook/stop-tests.sh .claude/hooks/ && chmod +x .claude/hooks/stop-tests.sh
cp token-saver-skills/examples/stop-hook/settings.json .claude/settings.json   # or merge its "hooks" into yours
```

Then set `TEST_CMD` at the top of `stop-tests.sh`. Keep the suite fast or narrow it (for example `pytest -q -x`), since
it runs whenever Claude finishes after a code change. Review or disable it with `/hooks`.

## Using them

Nothing to call: Claude picks a skill when your request matches its description, for example *"the tests are
failing"*, *"why is the api container restarting?"*, *"what changed on this branch?"*. You can also name one:
*"use git-compact and review this branch"*, or type `/test-output`.

## Contributing

Issues and pull requests are welcome, especially commands for more tools. Keep each skill:

- **Correct:** run the commands before adding them.
- **Small:** a skill is read in full when it loads, so it should stay short.
- **Read-only by default:** ask before anything that changes state.
- **Free of secrets:** no printed secrets in any example.

Before a pull request, run `scripts/check.sh` (CI runs it too). It checks the manifests, that each skill has a
`name` matching its folder and a `description`, and the token budget: a description of at most 220 characters
(it is always in context) and a `SKILL.md` body of at most 4,000 characters. Move longer details into another
file in the skill's folder and point to it from `SKILL.md`, so it is read only when needed. If you have Claude Code, also run `claude plugin validate .`.

## Author and contact

**Majid Ali**, Full Stack Web Developer (Islamabad, Pakistan).

- Email: [majidaliqau@gmail.com](mailto:majidaliqau@gmail.com)
- Portfolio: [majidev.netlify.app](https://majidev.netlify.app)
- LinkedIn: [majid-ali-074b97245](https://www.linkedin.com/in/majid-ali-074b97245/)
- GitHub: [@Majid-Ali-Watto](https://github.com/Majid-Ali-Watto)

Bug reports and ideas: [open an issue](https://github.com/Majid-Ali-Watto/token-saver-skills/issues).

## License

[MIT](LICENSE). Claude and Claude Code are Anthropic's names; this project is independent and not affiliated with
or endorsed by Anthropic.

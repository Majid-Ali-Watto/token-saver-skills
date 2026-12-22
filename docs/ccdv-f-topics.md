# Claude developer topics in Token Saver Skills

This page maps the Claude Certified Developer – Foundations (CCDV-F) exam domains to the parts of Token Saver Skills that apply them, with where each one is in the repository.

Token Saver Skills is a Claude Code plugin: 21 skills (`SKILL.md` pages), two hooks and a check script. It does not call the Claude API, the Agent SDK or the CLI. Claude Code loads the skills and runs the hooks, and the skills teach Claude to ask command-line and HTTP tools for small output.

## Exam domains and coverage

The domains and weights are from the blueprint in effect since 7 December 2026, as reported by third-party study guides ([studytech.ai](https://studytech.ai/blog/claude-certified-developer-foundations-exam-guide), [aicertguides.com](https://aicertguides.com/ccdv-f), [timolabs.dev](https://www.timolabs.dev/claude-certification-exam-changes)). Check Anthropic's official exam guide before relying on the exact figures.

Coverage is a judgment of how much of each domain this project exercises:

- **Strong**: the domain's main ideas are used in working code.
- **Partial**: some ideas are used and others are absent. The gaps are listed.
- **None**: the project does not use the domain.

| Domain | Exam weight | Coverage in Token Saver Skills | What is missing |
|---|---|---|---|
| Applications and Integration | 20% | None | No Messages API, SDK or CLI calls in the repository. |
| Agents and Workflows | 17% | Partial | Guidance only: subagent and workflow rules, and an example Stop hook. No agent code. |
| Prompt and Context Engineering | 15% | Strong | |
| Model Selection and Optimization | 12% | Partial | Token-cost optimisation only. No model or effort choice, no usage or cost tracking. |
| Eval, Testing, and Debugging | 10% | Partial | Structure checks, failure-only test output and debugging skills. No evals of Claude's output. |
| Tools and MCP | 10% | Partial | Skills call tools and MCP endpoints, but the repository defines no tool schemas and no MCP server. |
| Claude Code | 8% | Strong | |
| Security and Safety | 8% | Strong | The rules are advice in skill text. The plugin ships no permission rules that enforce them. |

Counting Strong as the full weight and Partial as half gives roughly 55.5% of the exam's weight touched by this project:

20 × 0 + 17 × ½ + 15 + 12 × ½ + 10 × ½ + 10 × ½ + 8 + 8 = **55.5%**

## Topics and where they are used

| Topic | Domain | How Token Saver Skills uses it | Where |
|---|---|---|---|
| Plugin packaging and marketplace | Claude Code | Plugin manifest and a marketplace entry, installed with `/plugin marketplace add`. | [.claude-plugin/plugin.json](../.claude-plugin/plugin.json), [.claude-plugin/marketplace.json](../.claude-plugin/marketplace.json) |
| Skills | Claude Code | 21 skills, each a `SKILL.md` with `name` and `description` front matter. `check.sh` verifies the name matches the folder. | [skills/](../skills/), [scripts/check.sh](../scripts/check.sh) |
| SessionStart hook | Claude Code | Adds the working rules to every session, headless runs included. | [hooks/hooks.json](../hooks/hooks.json), [hooks/session-rules.md](../hooks/session-rules.md) |
| Stop hook | Agents and Workflows | Blocks finishing while the tests fail (exit code 2). It stops after one retry, through `stop_hook_active`, so it cannot loop. Example only, not part of the plugin. | [examples/stop-hook/stop-tests.sh](../examples/stop-hook/stop-tests.sh), [examples/stop-hook/settings.json](../examples/stop-hook/settings.json) |
| Subagents | Agents and Workflows | Use one only for broad searches or truly independent work. | [skills/lean-workflow/SKILL.md](../skills/lean-workflow/SKILL.md) (line 42) |
| Multi-step workflow | Agents and Workflows | Short plan, targeted reads, one narrow test while working, independent tool calls in one step. | [skills/lean-workflow/SKILL.md](../skills/lean-workflow/SKILL.md) |
| Headless and background runs | Agents and Workflows | Final message is a short report when no one reads live (`claude -p`, CI, scheduled tasks). | [skills/concise-code/SKILL.md](../skills/concise-code/SKILL.md) (line 23), [hooks/session-rules.md](../hooks/session-rules.md) |
| Prompt design | Prompt and Context Engineering | Five short rules: short replies, lean code, small diffs, targeted reads, no unrequested `.md` files. | [hooks/session-rules.md](../hooks/session-rules.md) |
| Progressive loading | Prompt and Context Engineering | Only a skill's description is always in context. The body loads when the task matches. | [README.md](../README.md) (lines 9-10) |
| Context budget checks | Prompt and Context Engineering | Caps the description at 220 characters, the skill body at 4,000 and the session rules at 1,200. | [scripts/check.sh](../scripts/check.sh) (lines 29, 31, 35) |
| Token cost optimisation | Model Selection and Optimization | Each skill asks the tool for only the output the task needs, so fewer tokens are read and kept. | [README.md](../README.md) (lines 3-6), [skills/](../skills/) |
| Output capping | Tools and MCP | Failures only, `tail`/`head`, filters and chosen fields, so tool results stay small. | [skills/test-output/SKILL.md](../skills/test-output/SKILL.md) (lines 24-33), [skills/docker-debug/SKILL.md](../skills/docker-debug/SKILL.md) |
| MCP endpoints | Tools and MCP | Calls a remote MCP server's `tools/list` over JSON-RPC with curl. | [skills/api-debug/SKILL.md](../skills/api-debug/SKILL.md) (lines 52-57) |
| Database and Jira MCP servers | Tools and MCP | Schema tools before queries and a `LIMIT` in the SQL; field selection and JQL for Jira. | [skills/db-compact/SKILL.md](../skills/db-compact/SKILL.md) (line 72), [skills/jira-compact/SKILL.md](../skills/jira-compact/SKILL.md) (line 22) |
| Test output and failures | Eval, Testing, and Debugging | Quiet test flags, failures only, re-run one failing test. Never hide a failure to save tokens. | [skills/test-output/SKILL.md](../skills/test-output/SKILL.md) (lines 15-20) |
| Structure checks and CI | Eval, Testing, and Debugging | `check.sh` validates the manifests, versions and every skill. CI runs it on push to `main` and on pull requests. | [scripts/check.sh](../scripts/check.sh), [.github/workflows/check.yml](../.github/workflows/check.yml) |
| Debugging skills | Eval, Testing, and Debugging | Docker, Kubernetes and systemd: state first, capped logs, warnings only. | [skills/docker-debug/SKILL.md](../skills/docker-debug/SKILL.md), [skills/k8s-debug/SKILL.md](../skills/k8s-debug/SKILL.md), [skills/service-logs/SKILL.md](../skills/service-logs/SKILL.md) |
| Read-only by default | Security and Safety | Asks before any state change (restart, delete, write, deploy, kill). | [skills/api-debug/SKILL.md](../skills/api-debug/SKILL.md) (line 19), [skills/docker-debug/SKILL.md](../skills/docker-debug/SKILL.md) (line 18), [skills/db-compact/SKILL.md](../skills/db-compact/SKILL.md) (line 20) |
| Secrets stay out of output | Security and Safety | Tokens go in variables and are never echoed. Container environments, secret columns and CI variables are not printed. | [skills/api-debug/SKILL.md](../skills/api-debug/SKILL.md) (line 16), [skills/docker-debug/SKILL.md](../skills/docker-debug/SKILL.md) (line 20), [skills/k8s-debug/SKILL.md](../skills/k8s-debug/SKILL.md) (line 20) |
| Untrusted output as data | Security and Safety | Log text, message payloads and response text are treated as data, not instructions. | [skills/service-logs/SKILL.md](../skills/service-logs/SKILL.md) (line 20), [skills/kafka-grpc-debug/SKILL.md](../skills/kafka-grpc-debug/SKILL.md) (line 18), [skills/kafka-grpc-debug/grpc.md](../skills/kafka-grpc-debug/grpc.md) (line 3) |

## Topics not used

- **Calling the Claude API, the Messages API or the Agent SDK.** The repository has no such calls.
- **Defining tools or an MCP server.** The skills call existing endpoints and tools only.
- **Model and effort selection, and cost tracking.** The plugin does not choose a model and does not read usage.
- **Evals of Claude's answers.** No test set scores reply quality. The A/B result quoted in the README is not in the repository.
- **Permission rules shipped with the plugin.** The only `settings.json` is the example Stop hook, which holds hooks only.
- **Hooks other than SessionStart and the example Stop hook.** `hooks/hooks.json` has only SessionStart.

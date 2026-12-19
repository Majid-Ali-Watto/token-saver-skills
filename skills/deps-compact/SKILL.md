---
name: deps-compact
description: >-
  Inspect dependencies with small output: top-level lists, why one package is installed, outdated and audit
  summaries. Use with npm, pnpm, yarn, pip, uv, poetry, cargo, go or gradle to check versions, conflicts or vulns.
---

# Dependencies with small output

Full dependency trees and audit reports run to thousands of lines. Ask about the one package, or a summary.

## Rules

- Top level only (`--depth=0`) unless the question is about one transitive package; then ask "why" for it.
- Audits: counts by severity first, then only high/critical items with a name, version and fix.
- Never read lockfiles whole; `grep` the one package in them.
- Ask before installing, upgrading or removing packages, or running `audit fix`.

## JavaScript

```bash
npm ls --depth=0 2>/dev/null | head -40
npm ls <pkg>                                         # why it is there, which versions
npm outdated 2>/dev/null | head -30
npm audit --json | jq '.metadata.vulnerabilities'
npm audit --json | jq -r '.vulnerabilities[] | select(.severity=="high" or .severity=="critical") | "\(.name) \(.severity) fix=\(.fixAvailable|tostring)"' | head -20
pnpm why <pkg> | head -30; yarn why <pkg> | tail -20
grep -n '"node_modules/<pkg>"' -A 3 package-lock.json | head
```

## Python

```bash
pip list --not-required --format=freeze | head -40   # top level
pip show <pkg> | grep -E '^(Version|Requires|Required-by)'
pip list --outdated --format=columns | head -30
uv tree --depth 1 | head -40; uv tree --invert --package <pkg>
poetry show --top-level; poetry show --why <pkg>
pip-audit -f json 2>/dev/null | jq -r '.dependencies[] | select(.vulns|length>0) | "\(.name) \(.version) \([.vulns[].id]|join(","))"'
```

## Rust, Go, Gradle

```bash
cargo tree --depth 1; cargo tree -i <crate> | head -20      # who pulls it in
cargo tree -d | head -40                                    # duplicate versions
go list -m all | grep <mod>; go mod why -m <mod>
go list -m -u all 2>/dev/null | grep '\[' | head -30        # updates available
gradle dependencyInsight --dependency <name> --configuration runtimeClasspath -q | head -40
```

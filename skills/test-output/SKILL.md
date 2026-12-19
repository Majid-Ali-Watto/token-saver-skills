---
name: test-output
description: >-
  Run tests so only failures reach the context: quiet flags, short tracebacks, re-run one test. Use whenever
  running tests (pytest, unittest, jest, vitest, cargo, go, gradle, make test) or checking a failure.
---

# Running tests with small output

A passing suite needs one line of output; a failing one needs the failures, not the hundreds of passing names,
progress dots, warnings and coverage tables around them.

## Rules

- Use the project's own test command (Makefile, package.json, CLAUDE.md) and add quiet flags to it; do not invent
  a different runner.
- First run: quiet, stop early or show failures only. Then re-run **only the failing test** while fixing it.
- Cut what is left: `2>&1 | tail -40` on the first run. Widen only if the failure is not in it.
- Do not paste a whole log into the reply: give the failing test, the assertion and the few lines that show why.
- Never hide a failure to save tokens: if the summary line says something failed, find it.

## By runner

| Runner | Whole suite, quiet | One test while fixing |
|---|---|---|
| pytest | `pytest -q --tb=short -x -p no:warnings 2>&1 \| tail -40` | `pytest -q --tb=short "tests/test_x.py::test_name"` |
| unittest | `python -m unittest -q 2>&1 \| tail -40` | `python -m unittest -q tests.test_x.Case.test_name` |
| jest | `npx jest --silent 2>&1 \| tail -60` | `npx jest --silent path/to/file -t "test name"` |
| vitest | `npx vitest run --reporter=dot 2>&1 \| tail -60` | `npx vitest run path/to/file -t "test name"` |
| cargo | `cargo test -q 2>&1 \| grep -vE '^test .* ok$' \| tail -60` | `cargo test -q test_name -- --nocapture` |
| go | `go test ./... 2>&1 \| grep -vE '^(ok\|\?) ' \| tail -60` | `go test -run 'TestName$' ./pkg/...` |
| gradle | `gradle test --console=plain 2>&1 \| grep -E 'FAILED\|tests completed\|Exception\|at .*Test' \| head -40` | `gradle test --console=plain --tests 'com.x.ClassTest.method' 2>&1 \| tail -40` |
| make | `make test 2>&1 \| tail -40` | the runner's own one-test form |

Inside Docker (`docker compose run`, `make test` that wraps it), the same flags apply to the command inside.

## Finding the failure in a long log

```bash
<test command> 2>&1 | grep -nE 'FAIL|FAILED|Error|error\[|panicked|AssertionError|✕|●' | head -30
<test command> 2>&1 | grep -n -A15 -m3 -E 'FAILED|panicked|●'     # the first three failures with context
```

## Coverage

Skip coverage unless asked. When asked, print only the total (`pytest --cov=pkg --cov-report=term | tail -3`,
`npx jest --coverage --coverageReporters=text-summary`).

---
name: ci-logs
description: >-
  Read CI pipeline results with small output: failed jobs only, the last lines of each failed step, errors
  grepped from long logs. Use with GitLab CI (glab), Jenkins or other CI APIs when a pipeline or build job fails.
---

# CI logs with small output

A CI job log is often tens of thousands of lines of setup. Find the failed job, then read the end of its log.
(GitHub Actions: use the git-compact skill, `gh run view --log-failed`.)

## Rules

- Job list with status first; open only failed jobs.
- Read the tail of a failed log (`tail -80`), then grep for the error; never read a whole job log.
- Strip ANSI colour codes and timestamps before grepping: `sed 's/\x1b\[[0-9;]*m//g'`.
- Ask before retrying, cancelling or triggering pipelines. Never print CI variables or tokens.

## GitLab (glab)

```bash
glab ci list -P 5                                    # recent pipelines
glab ci get -p <pipeline-id> -F json | jq -r '.jobs[] | select(.status=="failed") | "\(.id) \(.stage) \(.name)"'
glab ci trace <job-id> 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | tail -80
glab ci trace <job-id> 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | grep -nE -m 10 -A 5 'error|Error|FAILED|exit code'
```

GitLab API: `curl -sS -H "PRIVATE-TOKEN: $GITLAB_TOKEN" "$GL/api/v4/projects/<id>/pipelines/<p>/jobs?scope[]=failed" | jq -r '.[] | "\(.id) \(.name)"'`, then `.../jobs/<job>/trace | tail -80`.

## Jenkins

```bash
J="$JENKINS_URL/job/<name>"                           # auth: -u "$JENKINS_USER:$JENKINS_TOKEN"
curl -sS -u "$JENKINS_USER:$JENKINS_TOKEN" "$J/lastBuild/api/json?tree=number,result,duration,url" | jq -c .
curl -sS -u "$JENKINS_USER:$JENKINS_TOKEN" "$J/lastBuild/consoleText" | tail -80
curl -sS -u "$JENKINS_USER:$JENKINS_TOKEN" "$J/lastBuild/consoleText" | grep -nE -m 10 -B 2 -A 8 'ERROR|FAILURE|Exception'
# Pipeline stages and their status
curl -sS -u "$JENKINS_USER:$JENKINS_TOKEN" "$J/lastBuild/wfapi/describe" | jq -r '.stages[] | "\(.name) \(.status)"'
```

## Any CI

Look for the first error, not the last line: the final "exit code 1" only says that something failed earlier.
When the failure is a test or build, apply the test-output or build-errors skill to the command it ran, locally.

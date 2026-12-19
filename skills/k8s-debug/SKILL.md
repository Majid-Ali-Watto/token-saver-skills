---
name: k8s-debug
description: >-
  Debug Kubernetes with small output: custom columns, capped logs, warning events only, trimmed describe. Use
  when a pod crashes, is pending or not ready, a rollout stalls, or to read pod logs.
---

# Kubernetes with small output

`kubectl describe`, `get -o yaml` and `logs` on a busy pod print thousands of lines. Ask for the fields you need.

## Rules

- Always name the namespace (`-n <ns>`) and the context when there is more than one; check it first with
  `kubectl config current-context`.
- Never `get -o yaml`/`-o json` whole objects: use `-o custom-columns`, `-o jsonpath` or `jq` with fields.
- Logs: always `--tail` and often `--since`; never `-f`. Add `--previous` for a container that restarted.
- Read-only by default. Ask before `apply`, `delete`, `edit`, `scale`, `rollout restart/undo`, `exec` that writes,
  `port-forward` that stays running, and any change in a production context.
- Never print Secrets or env values: `kubectl get secret` data is only base64.

## What is wrong

```bash
kubectl get pods -n <ns> --no-headers | awk '$3!="Completed" && ($3!="Running" || split($2,r,"/") && r[1]!=r[2])' | head -30
kubectl get pods -n <ns> -o custom-columns=NAME:.metadata.name,PHASE:.status.phase,RESTARTS:.status.containerStatuses[0].restartCount,REASON:.status.containerStatuses[0].state.waiting.reason
kubectl get events -n <ns> --field-selector type=Warning --sort-by=.lastTimestamp | tail -20
```

## One pod

```bash
kubectl describe pod <p> -n <ns> | sed -n '/^Containers:/,/^Volumes:/p;/^Events:/,$p' | head -80
kubectl get pod <p> -n <ns> -o jsonpath='{range .status.containerStatuses[*]}{.name} ready={.ready} restarts={.restartCount} last={.lastState.terminated.reason} exit={.lastState.terminated.exitCode}{"\n"}{end}'
kubectl logs <p> -n <ns> --tail 50                    # add -c <container> if there are several
kubectl logs <p> -n <ns> --previous --tail 50         # why the last run died
kubectl logs <p> -n <ns> --since 10m | grep -iE 'error|exception|fatal' | tail -30
```

## Deployments and services

```bash
kubectl rollout status deploy/<d> -n <ns> --timeout 10s
kubectl get deploy <d> -n <ns> -o jsonpath='{.spec.template.spec.containers[*].image}{"\n"}'
kubectl get endpoints <svc> -n <ns>                   # no addresses = selector matches no ready pod
kubectl top pods -n <ns> --sort-by=memory | head -10
```

## Reading the reason

`CrashLoopBackOff`: read `--previous` logs. `ImagePullBackOff`: wrong image/tag or missing pull secret.
`Pending`: check Warning events (no node fits: CPU, memory, taints, volume). `OOMKilled` / exit 137: memory limit.
`CreateContainerConfigError`: a missing ConfigMap or Secret key.

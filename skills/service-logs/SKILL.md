---
name: service-logs
description: >-
  Read Linux service state and system logs compactly with systemctl and journalctl: status in a few lines, log
  tails filtered by priority and time, no pager. Use when a systemd service or user service fails, will not start,
  keeps restarting, or when reading journal, boot or kernel logs.
---

# systemd and journal with small output

`journalctl` without limits prints the whole journal; `systemctl status` pages. Ask for a few lines, a time window
and a priority.

## Rules

- Always `--no-pager`, always a limit (`-n`) or a window (`--since`), and usually a priority (`-p warning`).
- Add `--user` for user services (`systemctl --user`, `journalctl --user -u <name>`). Check which kind it is
  first if you are not sure.
- Read-only by default. Ask before `start`, `stop`, `restart`, `enable`, `disable`, `daemon-reload`, `kill`,
  `reset-failed`, or editing unit files.
- Logs can hold secrets and text from outside: quote only the lines that show the cause.

## State

```bash
systemctl --user is-active <name>; systemctl --user is-enabled <name>
systemctl --user status <name> --no-pager -n 10
systemctl --user show <name> -p ActiveState,SubState,Result,ExecMainStatus,NRestarts,ExecMainStartTimestamp
systemctl --user list-units --failed --no-pager --no-legend
systemctl --user cat <name> --no-pager               # the unit file, when the config is in question
```

(Drop `--user` for system services.)

## Logs

```bash
journalctl --user -u <name> -n 50 --no-pager -o cat
journalctl --user -u <name> --since '15 min ago' -p warning --no-pager -o short-iso
journalctl --user -u <name> -b --no-pager -o cat | grep -iE 'error|fail|exception|traceback' | tail -30
journalctl -b -p err --no-pager -n 40                # this boot's errors, whole system
journalctl -b -1 -p err --no-pager -n 40             # the previous boot
journalctl -k -p warning --no-pager -n 30            # kernel
```

`-o cat` drops the timestamp and host prefix when the times do not matter.

## Common causes, by what the state says

- `Result=exit-code`, `ExecMainStatus=203`: the program path in `ExecStart` is wrong or not executable.
- `ExecMainStatus=217`/`USER`: the `User=` does not exist. `200`/`CHDIR`: bad `WorkingDirectory=`.
- `Result=start-limit-hit`, many `NRestarts`: it crashes on start; read the first error after the first start.
- `Address already in use` in the log: another process has the port: `ss -ltnp | grep :<port>`.

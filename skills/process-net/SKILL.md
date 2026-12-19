---
name: process-net
description: >-
  Check processes, ports, disk and memory with chosen columns: ss, lsof, ps, df, du, free. Use for "port already
  in use", a process using too much CPU or memory, a full disk, or what is listening or running on a host.
---

# Processes, ports and disk with small output

`ps aux`, `lsof` and `du /` print thousands of lines. Ask about one port, one process or the top few.

## Rules

- Always filter or sort and cap: `| head`, `--sort`, `grep :<port>`.
- Ask before `kill`, `pkill`, `fuser -k`, deleting files to free space, or `sudo`.
- Command lines can hold passwords and tokens: cut them (`cut -c1-150`) and do not quote secrets.

## Ports

```bash
ss -ltnp | grep ':<port>\b'                          # who listens on a port (TCP); -u for UDP
ss -ltnp | awk 'NR>1 {print $4, $6}' | head -30      # all listeners, address and process
lsof -nP -iTCP:<port> -sTCP:LISTEN                   # same, with the PID and user
ss -tn state established '( dport = :5432 )' | wc -l # how many connections to a port
```

## Processes

```bash
ps -eo pid,ppid,pcpu,pmem,etime,comm --sort=-pcpu | head -10
ps -eo pid,pmem,rss,comm --sort=-rss | head -10
ps -o pid,etime,args -p <pid> | cut -c1-150
pgrep -af <name> | cut -c1-150
top -b -n 1 -o %CPU | head -15
```

## Memory

```bash
free -h
grep -E 'MemAvailable|SwapFree' /proc/meminfo
journalctl -k --no-pager -n 20 | grep -i 'out of memory\|killed process'    # OOM kills
```

## Disk

```bash
df -h -x tmpfs -x devtmpfs -x squashfs
du -xh --max-depth=1 <dir> 2>/dev/null | sort -rh | head -10    # biggest folders, one level at a time
find <dir> -xdev -type f -size +200M -printf '%s\t%p\n' 2>/dev/null | sort -rn | head -10
df -i | sort -k5 -rh | head -5                       # out of inodes, not space
```

Go down one level at a time with `du` rather than listing every file.

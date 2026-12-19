---
name: file-read-compact
description: >-
  Read large files in parts: size first, line ranges, one function, jq or head on big JSON, logs and CSV, never
  minified or binary files whole. Use before opening a big, generated, data or log file.
---

# Reading big files with small output

A whole 5,000-line file, a 2 MB JSON or a minified bundle fills the context with what the task does not need.
Check the size, then read only the part you need.

## Rules

- Size first: `wc -lc file`. Over about 500 lines or 50 KB, read a range, not the whole file.
- Find the place, then read around it: `grep -n` for the line, then that range (the Read tool's offset/limit,
  or `sed -n`).
- Never read minified files, lockfiles, binaries, build output or source maps unless they are the point.
- Structured data: ask for its shape (`jq 'keys'`, a header row), then the fields you need.
- Do not read a file again after you edited it just to check; read only the changed range if you must.

## Text and code

```bash
wc -lc path/file
grep -n 'def process_order\|class Order' path/file   # where things are
sed -n '120,180p' path/file                          # one range
sed -n '/^def process_order/,/^def /p' path/file | head -80    # one function, up to the next def
head -40 path/file; tail -40 path/file
```

## JSON, YAML, CSV

```bash
jq 'keys' big.json; jq '.items | length' big.json
jq '.items[0]' big.json                               # one example element
jq -c '.items[] | {id, status}' big.json | head -20
yq '.services | keys' docker-compose.yml             # if yq exists
head -5 data.csv; wc -l data.csv
python3 -c 'import csv,sys; r=csv.reader(open(sys.argv[1])); print(next(r))' data.csv   # header only
```

## Logs

```bash
tail -100 app.log | grep -iE 'error|exception|warn'
grep -n -m 5 -A 10 'Traceback' app.log
grep -c 'ERROR' app.log                              # how many, before reading them
```

## Is it worth reading at all

`file path` says binary or text; `head -c 300 path` shows whether lines are minified (one huge line).

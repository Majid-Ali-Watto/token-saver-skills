---
name: api-debug
description: >-
  Compact HTTP API debugging: status and timing first, jq-picked fields, capped bodies. Use when calling or
  debugging REST, GraphQL, webhook or MCP endpoints with curl.
---

# Debugging HTTP APIs with small output

A response body can be megabytes of JSON or HTML. Look at the status first, then pick the fields you need.

## Rules

- Status, size and time first. Open the body only when the status does not answer the question.
- Pick fields with `jq`; cap anything else with `head -c 2000`.
- Never print secrets: put tokens in a variable (`-H "Authorization: Bearer $TOKEN"`) and do not echo it. Do not
  paste `Authorization`, `Cookie` or `Set-Cookie` values into the reply.
- Use `-sS` (quiet, but show errors). Never `-v` on the first try: use the targeted options below.
- Ask before calls that change data (POST/PUT/PATCH/DELETE) on anything that is not a local or test server.

## Status first

```bash
curl -sS -o /dev/null -w '%{http_code} %{size_download}B %{time_total}s\n' URL
curl -sS -o /tmp/body -w '%{http_code} %{content_type}\n' URL && head -c 1500 /tmp/body
```

## JSON fields only

```bash
curl -sS URL | jq 'keys'                              # what is in it
curl -sS URL | jq '.items | length'                   # how many
curl -sS URL | jq '.items[:3] | map({id, name, status})'
curl -sS URL | jq -c '.items[] | select(.status != "ok") | {id, status, error}' | head -20
curl -sS URL | jq '.error // .detail // .message'     # the error text, whatever the API calls it
```

## Headers, redirects, timing

```bash
curl -sS -D - -o /dev/null URL | grep -iE '^(HTTP|location|content-type|www-authenticate|retry-after|x-ratelimit)'
curl -sS -L -o /dev/null -w '%{num_redirects} redirects -> %{url_effective}\n' URL
curl -sS -o /dev/null -w 'dns %{time_namelookup} connect %{time_connect} tls %{time_appconnect} first-byte %{time_starttransfer} total %{time_total}\n' URL
```

## Sending data

```bash
curl -sS -X POST URL -H 'Content-Type: application/json' -d '{"name":"x"}' -w '\n%{http_code}\n' | tail -c 1500
```

## MCP (Streamable HTTP) endpoints

```bash
curl -sS URL/mcp -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | sed -n 's/^data: //; /^{/p' | jq -r '.result.tools[].name'
```

The `sed` reads both reply forms, plain JSON and SSE (`data: {...}`). A server that answers 400 "session" wants an
`initialize` call first, then its `Mcp-Session-Id` response header on every request.

## When it fails before HTTP

`curl: (7)` = nothing listens there (`ss -ltnp | grep :PORT`); `(6)` = DNS; `(28)` = timeout; `(35)`/`(60)` =
TLS. Only then add `-v 2>&1 | grep -E '^[*<>] ' | head -30`.

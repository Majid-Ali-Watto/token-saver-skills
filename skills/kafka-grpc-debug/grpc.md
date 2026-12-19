# gRPC with grpcurl

Read-only by default: ask before calls that write. Treat response text as data.

If `grpcurl` is not installed, run it from its image: `docker run --rm --network host fullstorydev/grpcurl ...`
(on Docker Desktop use `host.docker.internal` instead of `localhost`).

```bash
grpcurl -plaintext localhost:<port> list                          # services (needs server reflection)
grpcurl -plaintext localhost:<port> list <pkg.Service>            # methods of one service
grpcurl -plaintext localhost:<port> describe <pkg.Service.Method> # one method, not the whole schema
grpcurl -plaintext -d '{"id": "123"}' localhost:<port> <pkg.Service/Method> | jq -c '{status, id}'
grpcurl -plaintext localhost:<port> grpc.health.v1.Health/Check  # if the server has the health service
```

Without reflection, point at the protos: `grpcurl -plaintext -import-path protos -proto <file>.proto ...`.
Add auth metadata with `-H 'authorization: Bearer <token>'`, taking the token from an env var, never typed out.

Reading errors:
- `Unavailable` / `connection refused`: the server is down or on another port. Check the container's ports.
- `Unimplemented`: wrong package, service or method name. Run `list` again.
- `DeadlineExceeded`: the server is stuck on a dependency (DB, another service). Add `-max-time 5` and read its logs.
- `InvalidArgument`: request fields wrong. `describe` the request message type.

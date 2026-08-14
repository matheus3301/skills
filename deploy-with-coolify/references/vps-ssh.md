# VPS SSH Operations

Use SSH only for operations that Coolify MCP and REST API do not expose, especially container-local PostgreSQL or Redis administration and scoped server diagnostics. Prefer MCP for discovery, status, logs, deployment, and lifecycle actions; prefer the API for supported create and update operations.

## Connection defaults

- VPS public IPv4: `5.161.189.216`
- SSH user: `root`
- SSH target: `root@5.161.189.216`
- Authentication: the existing locally configured SSH key

Do not hard-code a password, private key, key contents, or guessed identity-file path. Do not change authentication methods unless the user directs it.

## Preflight

Verify non-interactive access before doing any server work:

```sh
ssh -o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=accept-new root@5.161.189.216 'printf SSH_OK'
```

Proceed only when the exact output is `SSH_OK`. If authentication fails, report the failure without prompting for or attempting to discover a password.

## Resource and container discovery

First resolve the resource through Coolify MCP or API and obtain its current UUID. Then discover its running container on the VPS:

```sh
ssh -o BatchMode=yes -o ConnectTimeout=8 root@5.161.189.216 \
  "docker ps --filter name=<resource-uuid> --format '{{.ID}}'"
```

Require exactly one expected running container before executing an administrative command. Never hard-code container IDs or assume a generated name remains stable. If discovery is ambiguous, inspect labels and image names read-only before proceeding.

## PostgreSQL administration

For the shared PostgreSQL resource, prefer the container's Unix socket and the `postgres` operating-system user. This avoids transporting or printing the administrator password:

```sh
docker exec -i -u postgres <validated-container-id> \
  psql --set ON_ERROR_STOP=1 --dbname postgres
```

Send SQL over standard input. Use quoted identifiers and literals safely, create one database and login role per application, revoke cross-database access, and verify isolation as described in `shared-data-services.md`.

Retrieve Coolify-managed administrator credentials only when socket authentication cannot perform the required operation or when application connection metadata is needed. Keep retrieved secrets in memory and never print them.

## Redis administration

Use the same runtime UUID discovery and exact-container validation before invoking `redis-cli`. Shared Redis separation is prefix-based, not a security boundary. Do not flush Redis, enumerate unrelated application keys, or change global configuration unless explicitly requested.

## Secret handling

- Disable shell tracing before handling secrets.
- Do not place passwords in shell command literals, process arguments, logs, or deployment summaries. A dedicated application credential may be returned once when the user explicitly requests it.
- Pass sensitive SQL or values through standard input or a permission-restricted temporary file, and remove the file immediately after use.
- Store credentials for real applications directly as Coolify runtime environment secrets as soon as the application resource exists; do not echo them afterward.
- Keep standalone demo credentials in the active task and return them once to the user. Do not require macOS Keychain.

## Safety boundaries

SSH access does not authorize broad host maintenance. Resolve and validate the exact Coolify resource and container before acting. Do not prune Docker, delete volumes, restart unrelated containers, change firewall or SSH configuration, or perform host upgrades unless the user explicitly requests that work.

Use read-only diagnostics first. Report only non-sensitive outcomes: the target resource, action category, success or failure, and verification results.

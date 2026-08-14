# Shared administration tools

## Inventory

The Coolify project `shared`, environment `production`, contains two administration services in addition to `shared-postgres` and `shared-redis`:

- `shared-pgadmin`: `dpage/pgadmin4:latest`, domain `https://pgadmin.mmonteiro.dev`, internal port 80.
- `shared-redisinsight`: `redis/redisinsight:latest`, domain `https://redisinsight.mmonteiro.dev`, internal port 5540.

Discover all service and storage UUIDs at runtime. Do not encode the currently generated UUIDs in instructions or automation.

## Authentication and networking

Both public domains are protected by Cloudflare Access. RedisInsight has no application-layer login. pgAdmin runs in single-user desktop mode so it opens without its own login after Cloudflare authentication. Preserve these pgAdmin settings when updating its Compose definition:

- `PGADMIN_CONFIG_SERVER_MODE=False`
- `PGADMIN_CONFIG_MASTER_PASSWORD_REQUIRED=False`
- `PGADMIN_CONFIG_DESKTOP_USER` mapped to its initialized local administrator account

Do not publish the UI container ports directly. Keep `connect_to_docker_network: true` so the tools can reach the shared data resources over Coolify's predefined network.

## Persistence

Preserve these named-volume mount paths on every update:

- pgAdmin: `/var/lib/pgadmin`
- RedisInsight: `/data`

Saved connections survive restarts, redeployments, image updates, and VPS reboots while these volumes exist. They are not guaranteed against service deletion with volume deletion, manual Docker pruning, disk loss, or migration without volume transfer. Never delete either volume unless the user explicitly requests loss of the saved UI configuration.

Before changing a service Compose definition, read its live details and storage list, retain its domain, predefined-network flag, and volume, then verify the UI data remains after redeployment.

## Verification

- pgAdmin direct origin `/` should redirect to `/browser/`, and `/browser/` should return 200 without `/login` or 401.
- RedisInsight direct origin `/` should return 200 without an application login.
- Unauthenticated public requests to both root URLs should redirect to Cloudflare Access.
- A Coolify status of `running:unknown` is expected when the vendor image has no Docker healthcheck; supplement it with direct HTTP checks.

Do not preconfigure either UI by writing its internal database. The user may add connections in the UI; persistence belongs to the named volumes above.

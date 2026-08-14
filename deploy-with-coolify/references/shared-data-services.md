# Shared data services

## Resources and defaults

Use the private managed resources in Coolify project `shared` unless the user explicitly requires dedicated infrastructure:

- `shared-postgres`: PostgreSQL 18, one database and login role per application.
- `shared-redis`: Redis 8, one ACL user and key namespace per application.

Discover resource UUIDs by project and name every time. Never hard-code UUIDs, admin credentials, internal hostnames, or generated passwords in this skill.

Keep both resources private. Applications must connect through Coolify's predefined network using connection metadata discovered from the live resource. Do not open PostgreSQL port 5432 or Redis port 6379 publicly for application access.

## PostgreSQL provisioning

### 1. Establish identifiers

Derive a stable lowercase slug from the Coolify application name. Allow only `[a-z][a-z0-9_]*`; normalize hyphens to underscores. Use:

- database: `<slug>`
- login role: `<slug>_app`
- application secret: `DATABASE_URL` or the framework's discrete connection variables

Check whether the role and database already exist before creating anything. If both exist, verify ownership and privileges and reuse the stored application credential. Never rotate an existing password merely because provisioning is retried.

### 2. Retrieve admin connection data safely

Resolve the shared PostgreSQL UUID through MCP, then fetch its details with the Coolify API. The API may return `postgres_user`, `postgres_password`, `postgres_db`, and `internal_db_url`.

- Capture required fields directly into memory or a permission-restricted temporary secret file.
- Never print shared administrator credentials, full API responses, or shell-expanded commands.
- Disable shell tracing before retrieval and execution.
- Never place credentials in source files, commits, command transcripts, commentary, deployment logs, or MCP calls.
- Delete temporary secret files immediately after provisioning.

The Coolify MCP does not provide SQL execution. Use the VPS SSH/container workflow in `vps-ssh.md`, or the Coolify database terminal when SSH is unavailable. If no such surface is available, stop and request access; do not make the database public and do not invent a workaround.

Resolve the current `shared-postgres` resource UUID through Coolify before connecting. Use that UUID to discover the running container on the VPS; never retain a container ID as durable configuration.

### 3. Generate the application password

Generate at least 32 random bytes with a cryptographically secure generator. Keep the value in the active task until it is delivered or injected into the target resource. Do not interpolate untrusted identifiers or passwords into raw SQL strings.

Use `psql` variables or another parameter-safe mechanism for values. Quote identifiers with PostgreSQL identifier quoting after validating the slug. Execute with `ON_ERROR_STOP=1` and avoid logging expanded SQL.

### 4. Create the role and database

Create a login role with least privilege:

```sql
CREATE ROLE app_role
  LOGIN
  NOSUPERUSER
  NOCREATEDB
  NOCREATEROLE
  NOREPLICATION
  NOBYPASSRLS
  CONNECTION LIMIT 20
  PASSWORD 'generated-secret';

CREATE DATABASE app_database OWNER app_role;
REVOKE ALL ON DATABASE app_database FROM PUBLIC;
GRANT CONNECT, TEMPORARY ON DATABASE app_database TO app_role;
```

Run the database-level statements from an admin database because `CREATE DATABASE` cannot run inside a transaction block. Then connect to the new database and apply:

```sql
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT USAGE, CREATE ON SCHEMA public TO app_role;
```

The symbolic names above are explanatory. Substitute only validated, correctly quoted identifiers and pass the password through a secret-safe variable mechanism.

### 5. Enforce cross-database isolation

PostgreSQL grants `CONNECT` and `TEMPORARY` on new databases to `PUBLIC` by default. Revoke `PUBLIC` access on every application database as it is created. Ensure the administrative `postgres` database and any other non-application databases do not grant application roles access through `PUBLIC` or group membership.

Do not grant application roles membership in shared roles. Do not grant `CREATEDB`, `CREATEROLE`, superuser, replication, bypass-RLS, or privileges on other application databases.

### 6. Store application credentials

Construct the private connection configuration without exposing shared administrator credentials. For a real deployment, save the dedicated application credential directly in the target application's Coolify environment through a current documented secret-setting API or approved UI. Never give the application the shared PostgreSQL admin password.

Prefer one runtime-only secret such as `DATABASE_URL` when the framework supports it. Mark it non-build-time unless the build genuinely needs database access. Do not return the value in the final response.

For a standalone demo, manual database request, or when the user explicitly asks to receive the credentials, return the dedicated database name, username, and generated password once in the current task. Session delivery is sufficient; macOS Keychain is not required. Clearly distinguish private/internal connection coordinates from any public endpoint, and do not make the database public merely to provide credentials.

### 7. Verify

Connect as the dedicated application role and verify:

1. connection to its database succeeds;
2. schema/table creation succeeds where intended;
3. connection to every other application and administrative database fails;
4. the role is not superuser and cannot create databases or roles;
5. the target application's runtime can connect after deployment;
6. no credential appears in logs or tool output.

For real deployments, report identifiers, status, and isolation results without echoing injected secrets. For explicit demo/manual requests, include the dedicated credentials once after successful verification.

## Redis provisioning

Do not use numbered Redis databases as a security boundary.

1. Derive the validated application slug and use ACL username `<slug>_app` with key pattern `<slug>:*`.
2. Resolve `shared-redis` through MCP and discover its running container through `vps-ssh.md`.
3. Check whether the ACL user already exists. Reuse it and its stored credential when provisioning is retried; do not silently rotate it.
4. Generate a cryptographically secure password of at least 32 random bytes.
5. Create the ACL user as enabled, require that password, restrict keys to `<slug>:*`, allow only the connection/read/write/pub-sub commands the application needs, and explicitly deny administrative or destructive commands such as `ACL`, `CONFIG`, `FLUSHALL`, `FLUSHDB`, `SHUTDOWN`, and persistence controls.
6. Store the dedicated Redis URL/password in the target application's Coolify runtime environment. Never give the application the default/admin Redis credential.
7. Verify authentication, allowed namespaced reads/writes, denial outside the namespace, and denial of administrative commands.

Execute Redis administration inside the validated Redis container without placing the admin password in local arguments or output. If no safe CLI surface is available, stop rather than sharing the admin credential.

## Application integration order

Provision shared data before the first production deployment, then inject runtime variables and deploy:

1. create or resolve the Coolify application;
2. create/reuse its PostgreSQL database/role and Redis ACL user as required;
3. discover current private connection coordinates;
4. set `DATABASE_URL`, `REDIS_URL`, or framework-specific variables through the Coolify API;
5. deploy/redeploy the application;
6. verify connectivity from the running application and retain no admin credential in application configuration.

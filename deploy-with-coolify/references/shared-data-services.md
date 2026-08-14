# Shared data services

## Resources and defaults

Use the private managed resources in Coolify project `shared` unless the user explicitly requires dedicated infrastructure:

- `shared-postgres`: PostgreSQL 18, one database and login role per application.
- `shared-redis`: Redis 8, one ACL user and key namespace per application.

Discover resource UUIDs by project and name every time. Never hard-code UUIDs, admin credentials, internal hostnames, or generated passwords in this skill.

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

Do not use numbered Redis databases as a security boundary. Provision a dedicated ACL user and enforce a unique key pattern such as `<slug>:*`, along with only the command categories the application needs. Store the dedicated Redis URL/password as a runtime-only Coolify secret. If the current Coolify/MCP/API surfaces cannot safely administer ACLs, stop and request an approved Redis CLI execution surface rather than sharing the admin credential.

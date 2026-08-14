---
name: deploy-with-coolify
description: Deploy and migrate GitHub applications to Matheus's VPS through Coolify using its MCP, REST API, and scoped SSH operations. Use for creating Coolify projects or applications, preparing repositories for VPS deployment, enforcing Dockerfile-only builds, selecting the matheus3301 GitHub App, provisioning isolated databases or Redis access on shared resources, injecting runtime secrets, configuring domains and Cloudflare Access, operating the shared pgAdmin and RedisInsight tools, monitoring rollouts, and diagnosing failed deployments or origin TLS errors.
---

# Deploy with Coolify

Deploy applications through a repeatable, health-gated workflow. This infrastructure is Coolify on a single VPS, not Kubernetes. Prefer Coolify MCP for discovery, status, logs, lifecycle actions, and deployment monitoring. Use the REST API for creation or updates not exposed by MCP and SSH only for the documented container-local operations.

## Load references

- Read `references/deployment-policy.md` before modifying a repository or choosing a Docker runtime.
- Read `references/coolify-operations.md` before creating, migrating, or updating a Coolify resource through the API.
- Read `references/shared-data-services.md` whenever an application needs PostgreSQL or Redis.
- Read `references/shared-admin-tools.md` when operating pgAdmin, RedisInsight, their domains, or their persistent volumes.
- Read `references/cloudflare-access.md` when adding an Access-protected hostname, diagnosing TLS error 526, or validating origin certificates.
- Read `references/vps-ssh.md` before using SSH, Docker commands on the VPS, or a container-local administrative client such as `psql` or `redis-cli`.
- Use `scripts/coolify-api` for authenticated API calls when it is available. Never print its token.

## Workflow

1. Establish the target.
   - Resolve the repository, branch, desired project name, domain, service port, health endpoint, and required environment keys.
   - Treat `matheus3301` as the required GitHub owner/installation unless the user explicitly overrides it.
   - Inspect the repository and existing Coolify resources before mutating either.
   - Confirm Coolify MCP can read the current team/infrastructure, `COOLIFY_API_KEY` is present before API work, and SSH batch access works before any SSH-dependent operation.
   - Search by project, application, domain, and repository before creation. Reuse an exact match; never create a duplicate merely because a UUID is unknown.

2. Verify current documentation.
   - Invoke the `find-docs` skill and use Context7 for current Coolify API fields and endpoints before create/update calls.
   - Resolve `Coolify` with `npx ctx7@latest library` first, then query `/coollabsio/coolify-docs` or the best official result.
   - Limit Context7 to three commands and never include credentials in queries.
   - Treat the live instance version as authoritative when it rejects fields documented by a newer API.

3. Resolve the GitHub App by access, not display name.
   - List all non-public GitHub Apps with MCP.
   - Query repositories for each candidate.
   - Select the installation that can see the exact `owner/repository`; for this VPS that should be the app serving `matheus3301` repositories.
   - Create GitHub-App-backed applications with `/api/v1/applications/private-github-app`. Do not use `/applications/public` merely because a repository is public.
   - Confirm the saved resource reports `source_type: App\\Models\\GithubApp` or that a push triggers an authenticated GitHub webhook deployment.

4. Enforce the Dockerfile gate.
   - Require a repository Dockerfile. Never deploy a GitHub application with Nixpacks, a static build pack, or Docker Compose. Custom Compose is reserved for explicitly managed third-party service stacks such as the shared administration tools.
   - Determine the actual start command, port, build artifacts, native dependencies, persistence needs, and health route from source.
   - Create or improve the Dockerfile according to `references/deployment-policy.md`.
   - Add a `.dockerignore` that excludes development-only and sensitive material without excluding runtime inputs.
   - For Python applications and helper scripts, use `uv` exclusively for environment creation, dependency management, tool execution, tests, and Python execution.

5. Validate before pushing.
   - Update vulnerable dependencies conservatively and preserve the lockfile.
   - Run the repository's tests and realistic smoke tests.
   - Build the image locally with a fresh base pull.
   - Run it with the production command and verify non-root execution, exposed port, Docker health, application health, and representative traffic.
   - Run the applicable package audit and image scanner when available. Report any residual finding; do not silently accept it.
   - Compare final image size when optimizing an existing Dockerfile.

6. Commit and push repository changes.
   - Review the diff and preserve unrelated user changes.
   - Commit only deployment-related files and necessary dependency updates.
   - Push the intended branch. Confirm GitHub App webhook delivery later by checking `is_webhook: true` on the resulting deployment.

7. Create or reuse Coolify resources idempotently.
   - Search projects and applications before creating duplicates.
   - Create the project if absent, then resolve its environment UUID and the usable server UUID.
   - Create the application with the correct GitHub App UUID, `build_pack: dockerfile`, repository/branch, Dockerfile path, exposed port, domain, auto-deploy, and an explicit health check.
   - Use `127.0.0.1`, not `localhost`, for an IPv4 container health-check host unless the application listens on IPv6.
   - Never send environment values through MCP. Use an approved secret-setting surface and avoid exposing values in logs or command output.
   - Use `PATCH /api/v1/applications/{uuid}/envs/bulk` for runtime environment values not exposed by MCP. Send the request through `scripts/coolify-api`, mark secrets shown-once where supported, and never log the request body.
   - When PostgreSQL is needed, use the shared PostgreSQL resource and provision one dedicated database plus one dedicated login role according to `references/shared-data-services.md`; do not create another PostgreSQL container by default.
   - When Redis is needed, use the shared Redis resource with a dedicated ACL user and key namespace; do not treat Redis logical database numbers as security isolation.
   - Use Coolify's predefined network and current internal connection metadata for shared resources. Never publish PostgreSQL or Redis ports and never hard-code a container name, UUID, or internal hostname.

8. Deploy and gate the rollout.
   - Let the GitHub webhook deploy after a push when configured; otherwise deploy through MCP or the API.
   - Poll deployment status with MCP and inspect the redacted log summary on failure.
   - Do not switch production traffic until the new container is healthy and its temporary or target HTTPS endpoint returns the expected response.
   - For migrations, deploy under a temporary domain, verify it, move the production domain, verify again, then stop the old resource. Preserve the old record as rollback unless deletion is explicitly requested.

9. Verify and report.
   - Confirm application status, deployment commit, health endpoint, homepage/API behavior, TLS route, build pack, Dockerfile path, and GitHub App source.
   - Report the live URL, project/application names, commit, test results, image size change, deployment result, and rollback state.
   - Do not claim success from a queued deployment; require a finished deployment plus an external check.
   - If the hostname is protected by Cloudflare Access, verify both the unauthenticated Access redirect and the TLS-valid origin path described in `references/cloudflare-access.md`.

## Safety rules

- Keep API tokens in `COOLIFY_API_KEY`; never paste, echo, log, or commit them.
- Use read-only MCP/API discovery before writes.
- Require explicit user intent before deleting resources, databases, volumes, or persistent data.
- Treat stop/restart/deploy as authorized only when they are required by the requested deployment workflow.
- Preserve a working production resource until its replacement passes health and external checks.
- Never expose full deployment logs, environment values, webhook secrets, or configuration snapshots.
- SSH is an approved execution surface only under `references/vps-ssh.md`. Use the documented host and user, verify non-interactive key authentication first, discover containers from the current Coolify resource UUID, and never hard-code container IDs.
- Run Python only through `uv` (`uv run`, `uv sync`, `uv tool run`/`uvx`, or `uv python`). Do not invoke `pip`, `python`, `python3`, or `python -m pip` directly. If `uv` is unavailable, install or enable it; ask before using a fallback.

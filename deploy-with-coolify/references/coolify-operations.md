# Coolify operations

## Instance defaults

- Base URL: `https://coolify.mmonteiro.dev`
- API prefix: `/api/v1`
- API credential variable: `COOLIFY_API_KEY`
- VPS public IPv4: `5.161.189.216`
- SSH target: `root@5.161.189.216`
- Required GitHub owner: `matheus3301`
- Preferred source: authenticated GitHub App, even for public repositories
- Required build pack: `dockerfile`

Discover UUIDs every time. Do not hard-code server, GitHub App, project, environment, destination, application, or deployment UUIDs in the skill.

The VPS address and SSH user are stable instance configuration. Authentication uses the locally configured SSH key; never put a password, private-key contents, or a guessed key path in this skill. Follow `vps-ssh.md` for preflight and safety rules.

## Tool selection

Prefer Coolify MCP for:

- infrastructure overview and health samples;
- project, server, GitHub App, repository, and resource discovery;
- deployment history and redacted deployment summaries;
- application/container logs when authorized;
- deploy, restart, start, stop, and cancel operations.

Use the REST API when MCP lacks:

- project creation;
- GitHub-App application creation;
- application configuration updates;
- other documented create/update operations.

## API sequence

Verify exact schemas with current official documentation before writes. Common v4 endpoints include:

- `GET /api/v1/projects`
- `POST /api/v1/projects`
- `GET /api/v1/projects/{project_uuid}/environments`
- `GET /api/v1/servers`
- `POST /api/v1/applications/private-github-app`
- `GET /api/v1/applications/{application_uuid}`
- `PATCH /api/v1/applications/{application_uuid}`

A GitHub-App Dockerfile create request normally needs:

```json
{
  "project_uuid": "resolved-project-uuid",
  "server_uuid": "resolved-server-uuid",
  "environment_uuid": "resolved-environment-uuid",
  "github_app_uuid": "resolved-app-uuid",
  "git_repository": "owner/repository",
  "git_branch": "main",
  "build_pack": "dockerfile",
  "dockerfile_location": "/Dockerfile",
  "ports_exposes": "application-port",
  "name": "application-name",
  "domains": "https://application.example.com",
  "is_auto_deploy_enabled": true,
  "health_check_enabled": true,
  "health_check_path": "/health",
  "health_check_host": "127.0.0.1",
  "health_check_port": "application-port",
  "health_check_method": "GET",
  "health_check_return_code": 200,
  "health_check_scheme": "http",
  "instant_deploy": true
}
```

Some Coolify releases reject fields on `PATCH` that newer docs allow. If an existing public-source application cannot accept `github_app_uuid`, create a new application through `private-github-app`, validate it on a temporary domain, then cut over the domain. Do not mutate repeatedly after a validation error.

## Source verification

Do not select a GitHub App by its generated display name. List repositories for every non-public candidate and select the one containing the exact repository. After creation, verify one or more of:

- API response contains `source_type: App\\Models\\GithubApp`;
- API response contains a non-null source relationship;
- a pushed commit creates a deployment with `is_webhook: true` and the expected commit SHA.

Public API serializers may omit or null `github_app_uuid` even when the polymorphic source relationship is correctly saved. Use the source relationship and webhook behavior as evidence.

## Health and cutover

Use `127.0.0.1` when the service binds IPv4. `localhost` may resolve to IPv6 and cause false connection refusals. Require all of:

- Coolify deployment status `finished`;
- application status running/healthy;
- target commit SHA;
- expected external HTTPS response;
- health endpoint success through the public route.

For replacement deployments, keep the old domain/resource until the replacement passes under a temporary domain. Move the old resource to a rollback hostname, move production to the new resource, verify, and stop the legacy resource. Delete only when explicitly requested.

# Deployment and Dockerfile policy

## Required defaults

- Deploy from a GitHub App installation that can access the exact repository.
- Require a repository Dockerfile and a lockfile-based deterministic install.
- Set Coolify `build_pack` to `dockerfile`. Do not fall back to Nixpacks, a static build pack, or Docker Compose for GitHub applications.
- Use a multi-stage build when it excludes build tools, installers, caches, or development dependencies from runtime.
- Use a current minimal official runtime compatible with the application and Coolify health probes.
- Run as a dedicated non-root user with stable UID/GID where practical.
- Bind the service to `0.0.0.0`; expose only the application port.
- Provide an inexpensive health endpoint that checks process readiness without leaking state or secrets.
- Add a Docker `HEALTHCHECK` and configure the matching Coolify health check.
- Use exec-form `CMD`/`ENTRYPOINT` so signals reach the application.
- Copy dependency manifests before source files to preserve build cache.
- Copy only runtime inputs into the final stage and use `.dockerignore` for everything else.

## Image selection

Choose the smallest runtime that preserves operability. Prefer Alpine or slim variants when dependencies support them. Do not use distroless if Coolify's configured in-container health check requires `/bin/sh`, `curl`, or `wget`, unless the Coolify health mechanism is deliberately changed and verified.

For interpreted applications, install dependencies in a builder/dependency stage and copy only production dependencies plus the runtime artifacts. If the official runtime base includes large package-manager tooling that production never uses, consider a matching minimal OS runtime plus the runtime binary and required shared libraries. Validate architecture portability and shared-library requirements through a real build on both the local machine and Coolify.

## Security checks

- Use exact lockfile installs such as `npm ci`, not unconstrained installs.
- Install production dependencies only in the final dependency set.
- Avoid build arguments or layers containing secrets.
- Avoid privileged users, host networking, broad capabilities, and writable host mounts.
- Do not bake `.env`, SSH keys, Git metadata, tests, docs, or local caches into the image.
- Run ecosystem audit tools and an image scanner when available.
- Fix reportable dependency vulnerabilities before deployment when compatible fixes exist.
- Do not add a shell solely for debugging. Retain one only when required for application operation or verified health checks.

## Python and uv policy

Use `uv` for every Python operation in repositories, validation helpers, CI examples, and Docker builds.

- Run project commands and scripts with `uv run ...`.
- Create or synchronize environments with `uv sync --locked`; use `uv sync --frozen` only when the lockfile must be consumed exactly as-is without checking whether project metadata changed.
- Exclude development dependencies in production with `uv sync --locked --no-dev` or the current documented equivalent.
- Execute standalone Python tools with `uv tool run ...` or `uvx ...`.
- Manage interpreters with `uv python ...` and environments with `uv venv` when an explicit environment is needed.
- Require `pyproject.toml` and `uv.lock` for deployable Python projects. Convert legacy `requirements.txt`/pip workflows to a uv-managed project before deployment unless the user explicitly requires compatibility files.
- Never run `pip`, `pip3`, `python`, `python3`, `python -m pip`, or `python3 -m pip` directly. If `uv` is unavailable, install or enable uv; request user approval before falling back.

For Docker, copy a pinned `uv` binary from an official `ghcr.io/astral-sh/uv` image or use another current official installation pattern verified through Context7. Copy dependency metadata before application source, install from `uv.lock`, and keep uv/build tooling out of the final runtime stage when the application does not need it. Run the final application directly with the virtual environment interpreter or entry point while preserving non-root execution and health checks.

## Validation checklist

1. Run unit/integration tests.
2. Build with a fresh base pull.
3. Start a disposable container and guarantee cleanup.
4. Confirm the configured runtime user is non-root.
5. Confirm the expected exposed port.
6. Wait for Docker health to become healthy.
7. Exercise the health endpoint and representative application behavior.
8. Check logs for startup errors.
9. Run dependency audit and an available image scanner.
10. Compare image size/history against the prior version when optimizing.

Do not equate a successful image build with a deployable application; require runtime and network validation.

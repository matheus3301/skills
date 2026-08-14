# Cloudflare Access and origin TLS

## Protected hostnames

Administrative interfaces may use Cloudflare Access as their primary authentication boundary. Verify Access is already configured before enabling a passwordless application UI or weak internal bootstrap credential.

The current shared UIs are protected at:

- `pgadmin.mmonteiro.dev`
- `redisinsight.mmonteiro.dev`

## ACME exception

Cloudflare Access otherwise intercepts Traefik's Let's Encrypt HTTP-01 request. Keep the self-hosted Access application `ACME Challenge Bypass` with policy `Allow ACME challenges`, action `Bypass`, selector `Everyone`, scoped only to:

- `pgadmin.mmonteiro.dev/.well-known/acme-challenge/*`
- `redisinsight.mmonteiro.dev/.well-known/acme-challenge/*`

The more-specific path application takes precedence over each hostname's normal Access application. Keep this exception for certificate renewal. Do not broaden it to `/`, disable the main Access applications, or change Cloudflare SSL mode to Flexible/Full to hide a certificate problem.

For any new Access-protected Coolify hostname using Traefik HTTP-01, create an equivalent path-only bypass before certificate issuance, or choose another documented certificate strategy.

## Error 526 recovery

Cloudflare error 526 with Full (Strict) means the origin certificate is invalid for the hostname. Diagnose the origin directly with SNI:

```sh
printf '' | openssl s_client \
  -connect 5.161.189.216:443 \
  -servername <hostname> 2>/dev/null |
  openssl x509 -noout -subject -issuer -dates -ext subjectAltName
```

`TRAEFIK DEFAULT CERT` means issuance did not complete. Check scoped `coolify-proxy` logs for the hostname. If the ACME response is a Cloudflare Access login page, verify the path-only bypass, confirm an unauthenticated HTTP probe to `/.well-known/acme-challenge/<probe>` reaches the origin (404 is acceptable), and restart/redeploy the exact Coolify resource to trigger issuance.

Require a publicly trusted certificate whose SAN contains the hostname. Then verify:

1. the origin HTTPS route succeeds under direct-IP/SNI testing;
2. the normal public root returns a Cloudflare Access redirect for an unauthenticated client;
3. the ACME-only path remains bypassed and no broader path is public.

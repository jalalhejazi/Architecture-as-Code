# Control-as-Service: HTTP policy validation

The repository includes a minimal **Python standard-library HTTP adapter** for the same validator used by the CLI. This is a local demonstration service, **not** a production-ready public API.

## Start the service

From the repository root:

```bash
python -m scripts.control_service --host 127.0.0.1 --port 8080
```

In another terminal:

```bash
curl -i -X POST http://127.0.0.1:8080/controls/architecture/validate \
  -H 'Content-Type: application/json' \
  --data-binary @examples/hello-world/Hello-World.json
```

Expected response (HTTP 200):

```json
{"compliant": true, "violations": []}
```

Try an intentionally invalid model:

```bash
curl -i -X POST http://127.0.0.1:8080/controls/architecture/validate \
  -H 'Content-Type: application/json' \
  --data-binary @examples/hello-world/architecture.invalid.json
```

Returns HTTP 200 with `compliant: false` and an array of policy violations. **HTTP 200 means the validation request was processed**, not that the architecture is compliant.

Other responses: `GET /health` → 200; malformed JSON → 400; unsupported media type → 415; body over 1 MiB → 413; unknown route → 404.

## Scope and security

- The service runs the **existing** `scripts.validate.validate` policy checks, not a second policy implementation.
- Default binding is loopback-only (`127.0.0.1`); HTTP is unencrypted and there is no authentication, authorization, rate limiting, audit trail or request timeout hardening.
- Do not expose this example directly to the internet. Add a hardened gateway, TLS, authentication, rate limiting, observability and deployment controls before production use.
- Policy compliance concerns the submitted **declared architecture**; it does not attest that deployed infrastructure matches the declaration.
- The API accepts a JSON architecture model, not an arbitrary source code repository.

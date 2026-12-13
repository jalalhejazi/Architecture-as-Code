# Hello World: Angular → Node.js REST API → JSON file

This is a **policy-validation example**, not a generated or runnable Angular/Node.js application. It describes an intended architecture compatible with current Angular and supported Node.js releases, without pinning a version that may become stale.

- `angular-frontend` represents the browser UI in the public zone.
- `node-api` represents a Node.js REST service in the private zone; the illustrative endpoint is `GET /api/hello`.
- `hello-json` represents a local `hello.json` file read by the Node.js service. The JSON file is **example data**, not a deployed database server.
- `https` models the encrypted cross-zone frontend-to-API connection.
- `file` models local file I/O inside the same private zone; `encrypted: false` describes the relationship metadata, **not** a claim about at-rest encryption. The validator does not verify filesystem permissions or encryption at rest.

## Hello-World.json: control-as-service input

[Hello-World.json](Hello-World.json) is a standalone, schema-compatible architecture payload that a future **control-as-service** endpoint could accept. It models the Angular UI, Node.js REST API and local JSON datastore. The existing repository currently provides a **CLI validator**, not an HTTP control service; no API endpoint is implemented or claimed here.

Validate the exact same payload using the implemented control:

```bash
python scripts/validate.py examples/hello-world/Hello-World.json
```

Expected output: `PASS: architecture model conforms to the rules` (exit code 0).

**Illustrative service contract (not implemented):** `POST /controls/architecture/validate` with `Content-Type: application/json` and the contents of `Hello-World.json` as the request body. A future adapter could call `scripts.validate.validate(model)` and return `{"compliant":true,"violations":[]}` or `{"compliant":false,"violations":["..."]}`. This is a proposed integration pattern, not an available endpoint.

## Run policy checks

From the repository root:

```bash
python scripts/validate.py examples/hello-world/architecture.valid.json
python scripts/validate.py examples/hello-world/architecture.invalid.json
```

The first command exits 0 and prints `PASS`. The second exits 1 and reports multiple independent violations: restricted data in a public zone, unencrypted cross-zone communication, unapproved protocol, and a circular dependency.

## JSON model explained

The architecture JSON is a **declaration**, not a running application. `components` defines the logical tiers and zones; `relationships` declares communication or file access. The policy engine checks IDs, endpoint references, protocol allowlisting, cross-zone encryption, restricted-data placement and cycles.

The intentionally invalid model illustrates why the validator can catch multiple errors in a single pass. No deployed runtime or application version is verified by these checks.

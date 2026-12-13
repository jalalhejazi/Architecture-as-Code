# Architecture policies

The standard-library validator in `scripts/validate.py` enforces unique component IDs, known dependency endpoints, approved protocols, encryption across security zones, and separation of restricted data from public zones. Add a Given / When / Then test for every new rule. This is model-level validation, not proof of deployed security configuration.

## Circular dependency prevention

**Rule:** The directed graph formed by architecture relationships must be acyclic. A component cannot depend on itself, directly or indirectly.

- **Allowed:** `api → orders → orders-db`.
- **Rejected:** `api → orders → orders-db → api`, `api → orders → api`, and `orders → orders`.
- **Detection:** Iterative depth-first traversal over declared component relationships; reports a reproducible cycle path.
- **Scope:** Only relationships whose source and target are declared components participate. Unknown endpoints are reported separately.
- **Verification:** Unit tests, executable Gherkin scenarios, black-box CLI E2E tests, and CI on pull requests.

This policy applies to **all declared relationship types**. If the project later needs permitted feedback relationships, they should be modeled explicitly and governed by a separately reviewed rule.

## Local file access

The approved `file` protocol represents local filesystem access (for example, a Node.js service reading a JSON data file). It is **not** a network protocol and must not be used to represent HTTP or database connections. The current policy permits `file` relationships within the same zone; the validator still enforces encryption on **all** cross-zone relationships, regardless of protocol. This metadata does not establish filesystem security or encryption at rest. See [Hello World example](../examples/hello-world/README.md).

# Architecture as Code

![Learning-only Architecture as Code demonstration: ChatGPT GPT-6.2 and GitHub](docs/images/learning-purpose-banner.svg)

> **Learning and demonstration only — NOT FOR PRODUCTION USE.** This repository is an educational experiment. It is not a production-ready system and must not be used or relied upon in real-world production environments.

> **AI-generated repository — GPT-6.2.** All repository content presented here—including the README, documentation, architecture models, JSON examples, policies, Python code, tests, workflows, diagrams, and GitHub-related changes—was created using the GPT-6.2 large language model through ChatGPT. This project intentionally demonstrates what an LLM can produce and manage through GitHub interactions. AI-generated content is not a guarantee of correctness, security, completeness, or suitability for production; independently verify any example before reuse.

A conceptual approach to defining, managing, validating, and governing software architecture as code.

**Purpose:** Explore and demonstrate the capabilities of ChatGPT using model GPT-6.2 to interact with GitHub—creating and updating files, generating code, working with commits and pull requests, reviewing CI results, and iterating on feedback. The architecture models, policies, tests, and local Control-as-Service API are teaching examples for observing this AI-assisted workflow, not a complete architecture management platform. Capabilities and outcomes shown here are specific to this experiment and should be independently reviewed and verified.

## Conceptual overview

![Architecture as Code conceptual overview](docs/images/architecture-as-code-overview.svg)

Architecture principles, policies, decisions, and requirements guide machine-readable models. The repository demonstrates how those models can be checked using policy validation, executable BDD/Gherkin acceptance tests, and CI/CD. Agent profiles provide examples of architecture review, governance, and testing roles; their presence does not mean they run automatically.

## Policy framework

![Architecture as Code policy framework](docs/images/policy-framework.svg)

The example validator checks declared architecture models against six governance rules: unique component identifiers, known dependency endpoints, approved communication protocols, encryption across security zones, restricted-data placement, and prevention of circular dependencies. A compliant model passes validation; violations produce actionable diagnostics, including a dependency-cycle path when relevant.

These rules are implemented in `scripts/validate.py` and exercised through unit tests, executable Gherkin scenarios, end-to-end CLI tests, and GitHub Actions. See [architecture policies](policies/README.md) for rule details. Validation checks the declared model; it does not independently verify deployed infrastructure.

## Hello World policy example

An illustrative [Angular frontend → Node.js REST API → JSON file architecture](examples/hello-world/README.md) demonstrates compliant and noncompliant architecture JSON. The example uses an explicitly approved local `file` relationship for the Node.js service to read `hello.json`, alongside encrypted HTTPS for the browser-to-API connection.

```bash
python scripts/validate.py examples/hello-world/architecture.valid.json
python scripts/validate.py examples/hello-world/architecture.invalid.json
```

The first command passes; the second intentionally fails with multiple policy violations. These files model the architecture and do not implement a running Angular or Node.js application.

## Control-as-Service API (local demo)

The same validation logic is exposed through a local demonstration HTTP service:

```bash
python -m scripts.control_service --host 127.0.0.1 --port 8080
```

Submit [Hello-World.json](examples/hello-world/Hello-World.json) to `POST /controls/architecture/validate` and receive `{"compliant":true,"violations":[]}` for a compliant architecture. See the [Control-as-Service guide](docs/control-as-service.md) for a complete curl example, error responses, and security limitations. This is a local demo without authentication or TLS, **not a production service**.

## Repository contents

- `schemas/` — architecture model schema.
- `examples/` — valid and intentionally invalid architecture models.
- `scripts/validate.py` — architecture validation and policy checks.
- `policies/` — policy guidance.
- `tests/` — Python unit tests.
- `features/` — executable Gherkin scenarios and Behave step definitions.
- `e2e/` — black-box end-to-end CLI verification (exit codes, output, error handling, and policy enforcement).
- `docs/` — principles, governance, decisions, and testing guidance.
- `.github/agents/` — custom architecture review, governance, and BDD test agent profiles.
- `.github/workflows/` — CI checks.

## Getting started

Requires Python 3.11 or later.

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python -m behave features --format progress
python -m unittest discover -s e2e -p 'test_*.py' -v
python scripts/validate.py examples/valid-architecture.json
```

The intentionally invalid example demonstrates enforcement:

```bash
python scripts/validate.py examples/invalid-architecture.json
```

This last command is expected to exit with an error.

## End-to-end (E2E) verification

The E2E suite launches `scripts/validate.py` as a **separate process** to verify the complete command-line workflow, rather than only testing the validator function in isolation. It covers seven scenarios:

| Scenario | Expected behavior |
| --- | --- |
| Valid architecture | Exit code `0`; prints `PASS` |
| Invalid architecture | Exit code `1`; reports policy violations |
| Malformed JSON | Exit code `2`; reports input error |
| Missing file | Exit code `2`; reports input error |
| Insecure architecture change | Exit code `1`; rejects unencrypted cross-zone traffic |
| Corrected architecture | Exit code `0`; accepts remediated model |
| Missing CLI arguments | Exit code `2`; prints usage |

Run E2E independently (Python 3.11+; no third-party packages required):

```bash
python -m unittest discover -s e2e -p 'test_*.py' -v
```

GitHub Actions is configured to run **unit tests, executable Gherkin scenarios, E2E CLI tests, Control-as-Service HTTP tests, and architecture validation** on pushes and pull requests. Check the [latest workflow runs](https://github.com/jalalhejazi/Architecture-as-Code/actions/workflows/architecture-tests.yml) for current results.

See [E2E testing documentation](docs/end-to-end-testing.md) for acceptance criteria and limitations. These checks verify repository behavior, not deployed-system compliance or execution of the custom AI agents.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New validation rules should include focused unit tests and executable Gherkin acceptance scenarios.

## License

MIT. See [LICENSE](LICENSE).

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

## Behavior-Driven Development (BDD) with Gherkin

BDD helps business stakeholders, architects, developers, and testers agree on **observable behavior** through concrete examples. Gherkin records these examples as **Given–When–Then** scenarios. In this learning repository, Behave executes the scenarios against the Python architecture validator.

**Agentic AI can help draft scenarios, implement code, run tests, and analyze GitHub CI feedback—but business acceptance criteria and approval still require independent human judgment.** Passing tests does not establish production compliance.

**[Read BDD.md — Aligning Business and Technology with Gherkin and Agentic AI](BDD.md)** for the illustrated guide, real repository examples, the Three Amigos collaboration practice, execution commands, limitations, and original references including Dan North and Cucumber.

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

## What would be required for production readiness?

![Production readiness roadmap: twelve engineering and governance requirements](docs/images/production-readiness.svg)

**This is a future-work checklist, not a claim that the repository is production-ready.** The current repository remains an AI-generated learning demonstration. Any real deployment would require a separately scoped engineering project, independent expert review, and evidence that the controls work in the target environment.

- [ ] **Define the production use case and ownership.** Specify supported users, architecture-model boundaries, environments, availability targets, service-level objectives, maintainers, incident ownership, and an explicit threat model.
- [ ] **Independently review all AI-generated content.** Have qualified engineers and security specialists review the source, policies, schemas, tests, diagrams, workflows, and licensing assumptions; establish human approval and change-control processes.
- [ ] **Harden the Control-as-Service API.** Replace or properly harden the demonstration HTTP server; require TLS, authentication, authorization, request timeouts, rate limiting, payload limits, secure error handling, and safe network exposure.
- [ ] **Make policy enforcement complete and predictable.** Establish a versioned policy catalog, formal rule definitions, clear applicability and exception handling, stable decision codes, and fail-closed behavior where appropriate. Address policy gaps such as restricting local `file` relationships to appropriate same-host contexts.
- [ ] **Validate models against a maintained schema.** Enforce the full JSON schema at the service boundary; define versioning, migration, input normalization, and backward-compatibility guarantees. Add adversarial and malformed-input tests.
- [ ] **Verify real deployed architecture.** Integrate with trustworthy infrastructure, configuration, and runtime evidence; detect drift between declared architecture and actual systems. A passing JSON model alone does **not** establish deployed compliance.
- [ ] **Expand automated quality and security checks.** Add API integration and contract tests, property-based and fuzz testing, concurrency and load tests, dependency and secret scanning, static analysis, and independent penetration testing. Require passing protected-branch CI before merging.
- [ ] **Secure the software supply chain.** Pin and regularly update dependencies and GitHub Actions, apply least-privilege CI permissions, protect branches, review third-party components, and produce traceable builds, provenance, and software bills of materials where appropriate.
- [ ] **Engineer operations and reliability.** Add structured logs, metrics, tracing, audit trails, health/readiness probes, deployment automation, rollback procedures, backups where state is introduced, disaster-recovery planning, and incident-response runbooks.
- [ ] **Address privacy, compliance, and governance.** Classify architecture metadata, establish retention and access rules, review applicable legal and regulatory requirements, define policy exceptions and approvals, and document who is accountable for control decisions.
- [ ] **Publish a supported product contract.** Define supported Python/runtime versions, API versioning and OpenAPI specification, error semantics, installation and upgrade guides, compatibility policy, security reporting, and maintenance commitments.
- [ ] **Complete a formal go-live assessment.** Run a pilot in an isolated environment, measure performance and false-positive/false-negative behavior, resolve critical findings, document residual risks, and obtain accountable human sign-off.

**Production-readiness gate:** Do not remove the learning-only warning or deploy this repository to production based on passing tests alone. Production use would require all applicable controls above to be implemented, independently verified, and approved for a specific deployment context.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New validation rules should include focused unit tests and executable Gherkin acceptance scenarios.

## License

MIT. See [LICENSE](LICENSE).

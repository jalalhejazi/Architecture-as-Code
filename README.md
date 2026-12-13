# Architecture as Code

A vendor-neutral, practical repository for expressing software architecture as version-controlled data, validating architectural rules, and keeping architectural decisions close to delivery.

## Conceptual overview

![Architecture as Code conceptual overview](docs/images/architecture-as-code-overview.svg)

Architecture principles, policies, decisions, and requirements inform machine-readable architecture models. The repository applies automated validation, executable BDD/Gherkin acceptance tests, and governance checks. Three repository agents support architecture review, governance, and testing. CI/CD runs checks on changes before merge.

## Repository contents

- `schemas/` — architecture model schema.
- `examples/` — valid and intentionally invalid architecture models.
- `scripts/validate.py` — architecture validation and policy checks.
- `policies/` — policy guidance.
- `tests/` — Python unit tests.
- `features/` — executable Gherkin scenarios and Behave step definitions.
- `docs/` — principles, governance, decisions, and testing guidance.
- `.github/agents/` — custom architecture review, governance, and BDD test agent profiles.
- `.github/workflows/` — CI checks.

## Getting started

Requires Python 3.11 or later.

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python -m behave features --format progress
python scripts/validate.py examples/valid-architecture.json
```

The intentionally invalid example demonstrates enforcement:

```bash
python scripts/validate.py examples/invalid-architecture.json
```

This last command is expected to exit with an error.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New validation rules should include focused unit tests and executable Gherkin acceptance scenarios.

## License

MIT. See [LICENSE](LICENSE).

# Architecture as Code

A vendor-neutral, practical repository for expressing software architecture as version-controlled data, validating architectural rules, and keeping architectural decisions close to delivery.

## What is included

- **Architecture model:** JSON descriptions of components and dependencies.
- **Schema:** JSON Schema for structural validation.
- **Policies:** Automated rules for architectural boundaries and security requirements.
- **Tests:** BDD-style scenarios written with Given / When / Then using Python unittest.
- **CI:** GitHub Actions executes tests for pushes and pull requests.
- **Documentation:** Architecture principles, governance guidance, and decision records.

## Quick start

Requires Python 3.11+; no third-party packages are needed for the built-in tests.

```bash
python -m unittest discover -s tests -v
python scripts/validate.py examples/valid-architecture.json
python scripts/validate.py examples/invalid-architecture.json
```

The final command intentionally fails to demonstrate policy enforcement.

## Model conventions

Each architecture has a `name`, `components` and `relationships`. Every component has an `id`, `type`, `zone` and `data_classification`. Relationships identify a source and target component, a protocol, and whether traffic is encrypted.

The validator checks model structure, references, unique IDs, approved protocols, encryption for cross-zone traffic, and restricted-data placement. The JSON Schema documents the expected shape; the Python validator enforces the schema-equivalent structural checks and additional policies without external dependencies.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Changes to validation behavior should include a Given / When / Then test and a matching example when appropriate.

## License

MIT. See [LICENSE](LICENSE).

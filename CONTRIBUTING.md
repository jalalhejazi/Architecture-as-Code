# Contributing

Open a pull request describing the architectural change, the affected boundary, and the expected behavior. Add a test named `test_given_..._when_..._then_...` for each new validation rule. Run `python -m unittest discover -s tests -v` and `python scripts/validate.py examples/valid-architecture.json` locally. Keep examples minimal and avoid vendor-specific dependencies.

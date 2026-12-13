# Executable Gherkin

The `features/` directory contains business-readable Given / When / Then acceptance criteria. The [Behave](https://behave.readthedocs.io/) step definitions invoke the same production validator used by the unit tests.

```bash
python -m pip install -r requirements-dev.txt
python -m behave features --format progress
python -m unittest discover -s tests -v
```

Add a scenario or scenario-outline row for each new architecture policy. The tests validate architecture declarations, not deployed infrastructure.

# End-to-end verification

The E2E suite runs the actual architecture validation command in a separate Python process. Unlike in-process unit tests or Behave steps, it checks command-line behavior, exit codes, stdout, stderr, file loading, and architecture policy enforcement.

## Run locally

Requires Python 3.11+. The E2E suite uses only the standard library.

```bash
python -m unittest discover -s e2e -p 'test_*.py' -v
```

For the full verification pipeline:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python -m behave features --format progress
python -m unittest discover -s e2e -p 'test_*.py' -v
```

## Acceptance criteria

- A valid architecture exits 0 and prints PASS.
- An invalid architecture exits 1 and explains violated policies.
- Invalid JSON and missing files exit 2 with input errors.
- An insecure change to a valid architecture is rejected.
- Fixing all known violations in the invalid example makes it pass.
- Missing CLI arguments exit 2 and show usage.

GitHub Actions runs all three test layers on push and pull request. A passing run demonstrates the repository's model validation and test pipeline work together. It does **not** prove compliance of any deployed system or confirm that repository agent profiles execute.

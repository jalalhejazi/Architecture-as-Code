"""Behave step definitions backed by the production validator."""
import json
from pathlib import Path
from behave import given, when, then
from scripts.validate import validate

ROOT = Path(__file__).resolve().parents[2]

@given('the "{kind}" architecture example')
def load_example(context, kind):
    assert kind in ("valid", "invalid")
    filename = "valid-architecture.json" if kind == "valid" else "invalid-architecture.json"
    context.model = json.loads((ROOT / "examples" / filename).read_text(encoding="utf-8"))

@given('I introduce "{violation}"')
def introduce_violation(context, violation):
    model = context.model
    changes = {
        "duplicate id": lambda: model["components"].append(dict(model["components"][0])),
        "unknown dependency": lambda: model["relationships"][0].update(target="missing"),
        "unencrypted flow": lambda: model["relationships"][0].update(encrypted=False),
        "restricted public": lambda: model["components"][0].update(data_classification="restricted"),
        "unapproved protocol": lambda: model["relationships"][0].update(protocol="http"),
        "malformed model": lambda: model.update(components="invalid"),
        "self dependency": lambda: model["relationships"].append(
            {"source": "orders", "target": "orders", "protocol": "https", "encrypted": True}
        ),
        "two component cycle": lambda: model["relationships"].append(
            {"source": "orders", "target": "api", "protocol": "https", "encrypted": True}
        ),
        "three component cycle": lambda: model["relationships"].append(
            {"source": "orders-db", "target": "api", "protocol": "https", "encrypted": True}
        ),
        "acyclic dependency chain": lambda: None,
    }
    assert violation in changes, f"Unknown violation: {violation}"
    changes[violation]()

@when("the architecture is validated")
def run_validation(context):
    context.errors = validate(context.model)

@then("validation succeeds")
def expect_success(context):
    assert not context.errors, f"Unexpected errors: {context.errors}"

@then("validation fails")
def expect_failure(context):
    assert context.errors, "Expected validation to fail"

@then('validation fails with "{message}"')
def expect_failure_message(context, message):
    assert any(message in error for error in context.errors), (
        f"Expected {message!r}, got {context.errors}"
    )

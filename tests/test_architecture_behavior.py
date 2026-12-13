"""BDD-style unit tests: Given / When / Then without external dependencies."""
import copy
import json
import unittest
from pathlib import Path
from scripts.validate import validate

ROOT = Path(__file__).resolve().parents[1]

class ArchitectureBehaviorTests(unittest.TestCase):
    def setUp(self):
        # Given a valid baseline architecture
        self.model = json.loads((ROOT / "examples/valid-architecture.json").read_text())

    def test_given_valid_model_when_validated_then_no_violations(self):
        # When the model is validated
        errors = validate(self.model)
        # Then it is compliant
        self.assertEqual([], errors)

    def test_given_duplicate_ids_when_validated_then_rejected(self):
        self.model["components"].append(copy.deepcopy(self.model["components"][0]))
        self.assertTrue(any("duplicate component id" in e for e in validate(self.model)))

    def test_given_unknown_dependency_when_validated_then_rejected(self):
        self.model["relationships"][0]["target"] = "missing"
        self.assertTrue(any("unknown component" in e for e in validate(self.model)))

    def test_given_unencrypted_cross_zone_flow_when_validated_then_rejected(self):
        self.model["relationships"][0]["encrypted"] = False
        self.assertTrue(any("cross-zone relationship" in e for e in validate(self.model)))

    def test_given_restricted_data_in_public_zone_when_validated_then_rejected(self):
        self.model["components"][0]["data_classification"] = "restricted"
        self.assertTrue(any("restricted data" in e for e in validate(self.model)))

    def test_given_unapproved_protocol_when_validated_then_rejected(self):
        self.model["relationships"][0]["protocol"] = "http"
        self.assertTrue(any("unapproved protocol" in e for e in validate(self.model)))

    def test_given_invalid_structure_when_validated_then_rejected(self):
        self.model["components"] = "not-a-list"
        self.assertTrue(any("components must be an array" in e for e in validate(self.model)))

    def test_given_invalid_example_when_validated_then_violations_exist(self):
        invalid = json.loads((ROOT / "examples/invalid-architecture.json").read_text())
        self.assertGreater(len(validate(invalid)), 0)

    def test_given_self_dependency_when_validated_then_cycle_is_rejected(self):
        self.model["relationships"].append(
            {"source": "orders", "target": "orders", "protocol": "https", "encrypted": True}
        )
        self.assertIn("circular dependency detected: orders -> orders", validate(self.model))

    def test_given_two_node_cycle_when_validated_then_cycle_path_is_reported(self):
        self.model["relationships"].append(
            {"source": "orders", "target": "api", "protocol": "https", "encrypted": True}
        )
        self.assertTrue(any("api -> orders -> api" in e for e in validate(self.model)))

    def test_given_three_node_cycle_when_validated_then_rejected(self):
        self.model["relationships"].append(
            {"source": "orders-db", "target": "api", "protocol": "https", "encrypted": True}
        )
        self.assertTrue(any("circular dependency detected" in e for e in validate(self.model)))

    def test_given_acyclic_chain_when_validated_then_accepted(self):
        self.assertEqual([], validate(self.model))

    def test_given_disconnected_acyclic_components_when_validated_then_accepted(self):
        self.model["components"].append(
            {"id": "audit", "type": "service", "zone": "private", "data_classification": "internal"}
        )
        self.assertEqual([], validate(self.model))

    def test_given_unknown_endpoint_when_validated_then_no_false_cycle(self):
        self.model["relationships"].append(
            {"source": "orders-db", "target": "missing", "protocol": "https", "encrypted": True}
        )
        errors = validate(self.model)
        self.assertTrue(any("unknown component" in e for e in errors))
        self.assertFalse(any("circular dependency" in e for e in errors))

    def test_given_hello_world_file_access_when_validated_then_accepted(self):
        model = json.loads((ROOT / "examples/hello-world/architecture.valid.json").read_text())
        self.assertEqual([], validate(model))

    def test_given_hello_world_policy_violations_when_validated_then_rejected(self):
        model = json.loads((ROOT / "examples/hello-world/architecture.invalid.json").read_text())
        errors = validate(model)
        for expected in ("restricted data", "cross-zone relationship", "unapproved protocol", "circular dependency"):
            self.assertTrue(any(expected in error for error in errors), errors)

if __name__ == "__main__":
    unittest.main()

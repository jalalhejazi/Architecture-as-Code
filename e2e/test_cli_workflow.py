"""Black-box end-to-end checks for the architecture validation CLI."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts" / "validate.py"
EXAMPLES = ROOT / "examples"

class ArchitectureCliEndToEndTests(unittest.TestCase):
    def run_cli(self, path):
        return subprocess.run(
            [sys.executable, str(CLI), str(path)],
            cwd=ROOT, capture_output=True, text=True, timeout=15, check=False,
        )

    def test_given_compliant_example_when_cli_runs_then_succeeds(self):
        result = self.run_cli(EXAMPLES / "valid-architecture.json")
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("PASS: architecture model conforms", result.stdout)

    def test_given_noncompliant_example_when_cli_runs_then_fails_with_policies(self):
        result = self.run_cli(EXAMPLES / "invalid-architecture.json")
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("restricted data", result.stdout)
        self.assertIn("unapproved protocol", result.stdout)
        self.assertIn("cross-zone relationship", result.stdout)

    def test_given_malformed_json_when_cli_runs_then_returns_input_error(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "malformed.json"
            path.write_text('{"components":', encoding="utf-8")
            result = self.run_cli(path)
        self.assertEqual(2, result.returncode)
        self.assertIn("Unable to load model", result.stderr)

    def test_given_missing_file_when_cli_runs_then_returns_input_error(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_cli(Path(directory) / "missing.json")
        self.assertEqual(2, result.returncode)
        self.assertIn("Unable to load model", result.stderr)

    def test_given_valid_model_changed_to_insecure_when_cli_runs_then_rejects(self):
        model = json.loads((EXAMPLES / "valid-architecture.json").read_text(encoding="utf-8"))
        model["relationships"][0]["encrypted"] = False
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "changed.json"
            path.write_text(json.dumps(model), encoding="utf-8")
            result = self.run_cli(path)
        self.assertEqual(1, result.returncode)
        self.assertIn("cross-zone relationship", result.stdout)

    def test_given_corrected_model_when_cli_runs_then_accepts(self):
        model = json.loads((EXAMPLES / "invalid-architecture.json").read_text(encoding="utf-8"))
        model["components"][0]["data_classification"] = "public"
        model["relationships"][0]["protocol"] = "https"
        model["relationships"][0]["encrypted"] = True
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "corrected.json"
            path.write_text(json.dumps(model), encoding="utf-8")
            result = self.run_cli(path)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)

    def test_given_no_cli_argument_when_cli_runs_then_returns_usage_error(self):
        result = subprocess.run(
            [sys.executable, str(CLI)], cwd=ROOT,
            capture_output=True, text=True, timeout=15, check=False,
        )
        self.assertEqual(2, result.returncode)
        self.assertIn("Usage:", result.stderr)

    def test_given_circular_architecture_when_cli_runs_then_exits_one_with_cycle_path(self):
        model = json.loads((EXAMPLES / "valid-architecture.json").read_text(encoding="utf-8"))
        model["relationships"].append(
            {"source": "orders-db", "target": "api", "protocol": "https", "encrypted": True}
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "circular.json"
            path.write_text(json.dumps(model), encoding="utf-8")
            result = self.run_cli(path)
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("circular dependency detected:", result.stdout)
        self.assertIn("api -> orders -> orders-db -> api", result.stdout)

    def test_given_self_dependency_when_cli_runs_then_exits_one(self):
        model = json.loads((EXAMPLES / "valid-architecture.json").read_text(encoding="utf-8"))
        model["relationships"].append(
            {"source": "orders", "target": "orders", "protocol": "https", "encrypted": True}
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "self.json"
            path.write_text(json.dumps(model), encoding="utf-8")
            result = self.run_cli(path)
        self.assertEqual(1, result.returncode)
        self.assertIn("orders -> orders", result.stdout)

    def test_given_acyclic_model_when_cli_runs_then_exits_zero(self):
        result = self.run_cli(EXAMPLES / "valid-architecture.json")
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)

if __name__ == "__main__":
    unittest.main()

"""HTTP integration tests against the real stdlib control service."""
import http.client
import json
import threading
import unittest
from pathlib import Path
from http.server import ThreadingHTTPServer

from scripts.control_service import ControlHandler

ROOT = Path(__file__).resolve().parents[1]


class ControlServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), ControlHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def request(self, method, path, body=None, content_type="application/json"):
        conn = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        headers = {"Content-Type": content_type}
        conn.request(method, path, body=body, headers=headers)
        response = conn.getresponse()
        status = response.status
        payload = json.loads(response.read())
        conn.close()
        return status, payload

    def test_valid_hello_world_passes(self):
        body = (ROOT / "examples/hello-world/Hello-World.json").read_bytes()
        status, result = self.request("POST", "/controls/architecture/validate", body)
        self.assertEqual(200, status)
        self.assertEqual({"compliant": True, "violations": []}, result)

    def test_invalid_architecture_returns_policy_violations(self):
        body = (ROOT / "examples/hello-world/architecture.invalid.json").read_bytes()
        status, result = self.request("POST", "/controls/architecture/validate", body)
        self.assertEqual(200, status)
        self.assertFalse(result["compliant"])
        self.assertTrue(any("circular dependency" in e for e in result["violations"]))

    def test_invalid_json_returns_400(self):
        status, result = self.request("POST", "/controls/architecture/validate", b"{bad")
        self.assertEqual(400, status)
        self.assertIn("error", result)

    def test_wrong_content_type_returns_415(self):
        status, _ = self.request("POST", "/controls/architecture/validate", b"{}", "text/plain")
        self.assertEqual(415, status)

    def test_oversized_body_returns_413(self):
        # Send only headers declaring an oversized body. The server must reject
        # based on Content-Length before reading the body. Sending a full >1 MiB
        # payload races the early rejection and can cause BrokenPipeError.
        conn = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        try:
            conn.putrequest("POST", "/controls/architecture/validate")
            conn.putheader("Content-Type", "application/json")
            conn.putheader("Content-Length", str(1024 * 1024 + 1))
            conn.endheaders()
            response = conn.getresponse()
            self.assertEqual(413, response.status)
            self.assertIn("error", json.loads(response.read()))
        finally:
            conn.close()

    def test_health(self):
        status, result = self.request("GET", "/health")
        self.assertEqual(200, status)
        self.assertEqual({"status": "ok"}, result)

    def test_unknown_path_returns_404(self):
        status, _ = self.request("GET", "/missing")
        self.assertEqual(404, status)

    def test_malformed_structure_returns_400_not_500(self):
        status, result = self.request("POST", "/controls/architecture/validate",
                                      b'{"name":"x","components":[],"relationships":[{"source":[],"target":"x"}]}')
        self.assertEqual(400, status)
        self.assertIn("error", result)


if __name__ == "__main__":
    unittest.main()

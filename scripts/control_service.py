"""Local HTTP adapter for the existing architecture policy validator.

Development/demo service: no authentication or TLS termination is provided.
Bind to loopback by default; deploy only behind appropriate security controls.
"""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from scripts.validate import validate

MAX_BODY_BYTES = 1024 * 1024


class ControlHandler(BaseHTTPRequestHandler):
    def respond(self, status, payload):
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/health":
            self.respond(200, {"status": "ok"})
        else:
            self.respond(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/controls/architecture/validate":
            self.respond(404, {"error": "not found"})
            return
        if self.headers.get_content_type() != "application/json":
            self.respond(415, {"error": "Content-Type must be application/json"})
            return
        try:
            length = int(self.headers.get("Content-Length", ""))
        except ValueError:
            self.respond(400, {"error": "valid Content-Length required"})
            return
        if not 0 < length <= MAX_BODY_BYTES:
            self.respond(413 if length > MAX_BODY_BYTES else 400,
                         {"error": "request body size invalid"})
            return
        try:
            model = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            self.respond(400, {"error": "invalid JSON request body"})
            return
        if not isinstance(model, dict):
            self.respond(400, {"error": "architecture must be a JSON object"})
            return
        try:
            errors = validate(model)
        except (TypeError, KeyError, ValueError):
            self.respond(400, {"error": "malformed architecture structure"})
            return
        self.respond(200, {"compliant": not bool(errors), "violations": errors})


def main():
    parser = argparse.ArgumentParser(description="Local architecture control service")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), ControlHandler)
    print(f"Control service listening at http://{args.host}:{server.server_port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Minimal static file server with health check for the contiguity graph."""

from http.server import SimpleHTTPRequestHandler, HTTPServer
from pathlib import Path
import json
import sys

PORT = 8080
ROOT = Path(__file__).resolve().parent

class ContiguityHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        if self.path in ("/health", "/healthz"):
            body = json.dumps({"status": "ok", "service": "contiguity-graph"}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        return super().do_GET()

    def log_message(self, format, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), format % args))

def main():
    server = HTTPServer(("0.0.0.0", PORT), ContiguityHandler)
    print(f"Serving National Contiguity at http://localhost:{PORT}")
    print("Ctrl+C to stop")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")
        server.server_close()

if __name__ == "__main__":
    main()

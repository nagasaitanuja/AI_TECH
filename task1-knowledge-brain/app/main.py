"""
Task 1: Knowledge Brain API Server
Runs as a clean REST API service.
Falls back to Python standard library http.server for zero external dependencies.
"""

import sys
import os
import json
from http.server import HTTPServer, BaseHTTPRequestHandler

TASK1_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if TASK1_DIR not in sys.path:
    sys.path.insert(0, TASK1_DIR)

from app.api_routes import (
    handle_query,
    handle_sync,
    handle_feedback,
    handle_pending_tasks,
    handle_health
)

class KnowledgeBrainHTTPHandler(BaseHTTPRequestHandler):
    def _send_json_response(self, status_code, data):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=2).encode("utf-8"))

    def do_GET(self):
        if self.path == "/health":
            self._send_json_response(200, handle_health())
        elif self.path == "/pending-tasks":
            self._send_json_response(200, handle_pending_tasks())
        else:
            self._send_json_response(404, {"error": "Not found"})

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length) if content_length > 0 else b"{}"
        try:
            payload = json.loads(post_data.decode("utf-8"))
        except Exception:
            payload = {}

        if self.path == "/query":
            response_data = handle_query(payload)
            self._send_json_response(200, response_data)
        elif self.path == "/sync":
            response_data = handle_sync(payload)
            self._send_json_response(200, response_data)
        elif self.path == "/feedback":
            response_data = handle_feedback(payload)
            self._send_json_response(200, response_data)
        else:
            self._send_json_response(404, {"error": "Endpoint not found"})

    def log_message(self, format, *args):
        return

def start_server(host="127.0.0.1", port=8000):
    server = HTTPServer((host, port), KnowledgeBrainHTTPHandler)
    print("==================================================")
    print(f" Knowledge Brain API Server Running at http://{host}:{port}")
    print(" Endpoints: POST /query, POST /sync, POST /feedback, GET /health")
    print("==================================================")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        server.server_close()

if __name__ == "__main__":
    start_server()

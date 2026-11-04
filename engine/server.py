"""
Living Local Application Server for TELEOS
Serves the interactive cockpit on localhost with REST endpoints for live scanning and project scaffolding.
"""

import http.server
import socketserver
import json
import urllib.parse
from pathlib import Path
from storage.db import TeleosDB
from engine.scaffolder import ProjectScaffolder

PORT = 8765
PROJECT_DIR = Path(__file__).parent.parent
HTML_PATH = PROJECT_DIR / "teleos_substrate.html"

class TeleosHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/" or parsed.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            if HTML_PATH.exists():
                with open(HTML_PATH, "rb") as f:
                    self.wfile.write(f.read())
            else:
                self.wfile.write(b"<h1>TELEOS Substrate not found. Run 'teleos.py scan' first.</h1>")
        elif parsed.path == "/api/clusters":
            db = TeleosDB()
            clusters = db.get_clusters(limit=50)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(clusters).encode("utf-8"))
        else:
            super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/scaffold":
            query = urllib.parse.parse_qs(parsed.query)
            cluster_id = query.get("id", [None])[0]
            if not cluster_id:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(b'{"error": "Missing cluster id"}')
                return

            db = TeleosDB()
            clusters = db.get_clusters(limit=200)
            target = next((c for c in clusters if c["id"] == cluster_id), None)
            if not target:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'{"error": "Cluster not found"}')
                return

            scaffolder = ProjectScaffolder()
            scaffold_dir = scaffolder.scaffold_solution(target)

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            res = {
                "status": "success",
                "message": f"Scaffolded solution for {target['title']}",
                "directory": str(scaffold_dir)
            }
            self.wfile.write(json.dumps(res).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

def run_server(port: int = PORT):
    # Allow address reuse
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", port), TeleosHandler) as httpd:
        print(f"\n=======================================================================")
        print(f"  TELEOS Living Application Server Active")
        print(f"  Cockpit URL:   http://localhost:{port}")
        print(f"  API Endpoints: http://localhost:{port}/api/clusters")
        print(f"=======================================================================\n")
        print("Press Ctrl+C to stop the server.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server.")

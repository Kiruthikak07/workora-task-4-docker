
import os
import json
from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(
                json.dumps({"status": "healthy"}).encode()
            )

        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"""
                <html>
                <head><title>Workora Cloud App</title></head>
                <body>
                    <h1>My Docker App is Live!</h1>
                    <p>Successfully deployed using Docker.</p>
                </body>
                </html>
            """)

port = int(os.environ.get("PORT", 8000))
server = HTTPServer(("0.0.0.0", port), MyHandler)

print(f"Server running on port {port}")
server.serve_forever()


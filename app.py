from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        page = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My Docker Web App</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 720px; margin: 10vh auto; padding: 24px; }
    main { background: #f2f5f8; padding: 28px; border-radius: 14px; }
  </style>
</head>
<body>
  <main>
    <h1>Hello from Docker!</h1>
    <p>This small Python web app is running inside a container.</p>
  </main>
</body>
</html>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode("utf-8"))

if __name__ == "__main__":
    print("Server listening on 0.0.0.0:8000")
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()

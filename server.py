import http.server
import socketserver
import os

PORT = int(os.environ.get("PORT", 8792))

Handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    print(f"Serving HTTP on 0.0.0.0 port {PORT}")
    httpd.serve_forever()

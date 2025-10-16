from http.server import BaseHTTPRequestHandler, HTTPServer
import json

data = [
    {
        "name": "John Jones",
        "track": "AI Developer"
    }
]

class BasicAPI(BaseHTTPRequestHandler):
    def send_data(self, userData, status=200):
        self.send_response(status)
        
        # ✅ Add CORS headers
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(userData).encode())

    def do_GET(self):
        self.send_data(data)

    # ✅ Handle preflight (OPTIONS) requests
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.end_headers()

def run():
    server = HTTPServer(('localhost', 8000), BasicAPI)
    print('Server running on http://localhost:8000')
    server.serve_forever()

run()

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

data = [
    {
        "name": "Sam Larry",
        "track": "AI Developer"
    }
]


class BasicAPI(BaseHTTPRequestHandler):
    def send_data(self, payload, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode())

    def do_POST(self):
        content_size = int(self.headers.get("Content-Length", 0))
        parsed_data = self.rfile.read(content_size)
        post_data = json.loads(parsed_data)

        data.append(post_data)  # saving to database
        self.send_data({
            "message": "Data Received",
            "data": post_data
        }, 201)

    def do_DELETE(self):
        # Read the request body (the item to delete)
        content_size = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_size)
        delete_data = json.loads(body)

        name_to_delete = delete_data.get("name")

        # Find item
        global data
        for item in data:
            if item.get("name") == name_to_delete:
                data.remove(item)
                self.send_data({
                    "message": f"Record for '{name_to_delete}' deleted successfully"
                }, 200)
                return

        # If not found
        self.send_data({
            "error": f"No record found with name '{name_to_delete}'"
        }, 404)


def run():
    print("Application is running on http://localhost:7000")
    HTTPServer(('localhost', 7000), BasicAPI).serve_forever()


run()

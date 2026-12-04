import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

APP_NAME = "container-trust-verification-lab"
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
PORT = 8080


class RequestHandler(BaseHTTPRequestHandler):

    def send_json(self, status_code, payload):
        response = json.dumps(payload).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def do_GET(self):
        if self.path == "/":
            self.send_json(200, {
                "application": APP_NAME,
                "version": APP_VERSION,
                "status": "running"
            })

        elif self.path == "/health":
            self.send_json(200, {
                "status": "healthy"
            })

        elif self.path == "/version":
            self.send_json(200, {
                "version": APP_VERSION
            })

        else:
            self.send_json(404, {
                "error": "Not found"
            })


def main():
    server = ThreadingHTTPServer(("0.0.0.0", PORT), RequestHandler)

    print(
        f"{APP_NAME} version {APP_VERSION} listening on port {PORT}",
        flush=True
    )

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

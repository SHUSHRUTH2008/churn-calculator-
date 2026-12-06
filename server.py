# Customer Churn Rate Calculator - simple Python server (no installs needed)
# Run:  python server.py     then open  http://127.0.0.1:5000
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
import os

HOST, PORT = "127.0.0.1", 5000
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates", "index.html")


def render(cstart="", clost="", churn=""):
    with open(TEMPLATE, "r", encoding="utf-8") as f:
        html = f.read()
    return (html.replace("{{ cstart }}", str(cstart))
                .replace("{{ clost }}", str(clost))
                .replace("{{ churn }}", str(churn)))


class Handler(BaseHTTPRequestHandler):
    def _send(self, html, code=200):
        data = html.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self._send(render())

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        form = parse_qs(self.rfile.read(length).decode("utf-8"))
        try:
            cstart = float(form.get("cstart", ["0"])[0])
            clost = float(form.get("clost", ["0"])[0])
            churn = round((clost / cstart) * 100, 2)
            fmt = lambda x: int(x) if x == int(x) else x
            self._send(render(fmt(cstart), fmt(clost), churn))
        except (ValueError, ZeroDivisionError):
            self._send(render("Invalid", "Invalid", "Invalid"))


if __name__ == "__main__":
    print(f"Server running at http://{HOST}:{PORT}  (Ctrl+C to stop)")
    HTTPServer((HOST, PORT), Handler).serve_forever()

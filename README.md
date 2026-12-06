# EX.No: 03 
## Date:6/12/26
## Aim

To develop a web application using Python that calculates the Customer Churn Rate from the total number of customers at the start of a period and the number of customers lost. The application is served by a Python server (server.py) and renders the results on an HTML page.

## Algorithm

Step 1: Start.

Step 2: Run server.py. It starts an HTTP server at 127.0.0.1:5000.

Step 3: When the user opens the URL, the server receives a GET request. It loads templates/index.html and shows the page with empty results.

Step 4: The user enters:

Total Customers at Start (cstart)
Customers Lost (clost)

Step 5: The user clicks Calculate. The browser sends the form data to the server as a POST request.

Step 6: The server reads cstart and clost from the request and converts them to numbers.

Step 7: The server calculates the churn rate:

Churn Rate (%) = (Customers Lost / Customers at Start) × 100

Step 8: The server rounds the result to 2 decimal places.

Step 9: If the input is invalid or cstart is 0 (division by zero), the server shows "Invalid" in the results.

Step 10: The server replaces the placeholders {{ cstart }}, {{ clost }} and {{ churn }} in the HTML template with the actual values.

Step 11: The server sends the completed page back to the browser, which displays the Results section.



## PROGRAM

```
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Customer Churn Rate Calculator</title>
</head>
<body>
    <h2>Customer Churn Rate Calculator</h2>
    <h3>Created by:  SHUSHRUTH M</h3>
    <hr>

    <form method="POST" action="/">
        <label>Total Customers at Start:</label><br>
        <input type="number" name="cstart" min="1" step="any" required><br><br>

        <label>Customers Lost:</label><br>
        <input type="number" name="clost" min="0" step="any" required><br><br>

        <button type="submit">Calculate</button>
    </form>
    <hr>

    <h3>Results</h3>
    <p>Customers at Start: {{ cstart }}</p>
    <p>Customers Lost: {{ clost }}</p>
    <p>Customer Churn Rate: {{ churn }}%</p>
    <hr>

    <p>Created by:SHUSHRUTH M</p>
</body>
</html>


sever.py 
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




```



## OUTPUT
<img width="720" height="163" alt="Screenshot 2026-12-06 202837" src="https://github.com/user-attachments/assets/d136eb0d-43ff-4b36-90e5-27110c786f42" />
<img width="1917" height="803" alt="Screenshot 2026-12-06 202729" src="https://github.com/user-attachments/assets/adf75694-750a-47d3-a4b2-28e59e352868" />




## RESULT
To develop a web application using Python that calculates the Customer Churn Rate from the total number of customers at the start of a period and the number of customers lost. The application is served by a Python server (server.py) and renders the results on an HTML page.
as created successfully


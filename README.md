# EX.No: 03 
## Date:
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



## OUTPUT
To develop a web application using Python that calculates the Customer Churn Rate from the total number of customers at the start of a period and the number of customers lost. The application is served by a Python server (server.py) and renders the results on an HTML page.
as created suceessfully


## RESULT
To develop a web application using Python that calculates the Customer Churn Rate from the total number of customers at the start of a period and the number of customers lost. The application is served by a Python server (server.py) and renders the results on an HTML page.
as created successfully


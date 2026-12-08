# API Performance Monitor

A Python-based web application to monitor API performance, track response times, check HTTP status codes, and store monitoring results using SQLite. Grafana is used to visualize API performance metrics.

## Features

- Monitor APIs using HTTP GET requests.
- Measure API response time in milliseconds.
- Track HTTP status codes.
- Identify successful and failed API requests.
- Handle timeout and connection errors.
- Store monitoring results in SQLite.
- Display API monitoring history through a Flask dashboard.
- Provide a JSON endpoint for Grafana integration.
- Visualize API performance metrics using Grafana.

## Technologies Used

- Python
- Flask
- Requests
- SQLite
- HTML and CSS
- Grafana
- Infinity Data Source Plugin
- Pytest

## Project Structure

\\\
API-Performance-Monitor/
¦
+-- app/
¦   +-- __init__.py
¦   +-- monitor.py
¦   +-- database.py
¦
+-- templates/
¦   +-- index.html
¦
+-- static/
¦
+-- tests/
¦   +-- test_monitor.py
¦   +-- test_database.py
¦
+-- run.py
+-- requirements.txt
+-- .gitignore
+-- README.md
\\\

## Installation

1. Clone the repository:

   git clone <repository-url>

2. Navigate to the project directory:

   cd API-Performance-Monitor

3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment:

   .\venv\Scripts\Activate.ps1

5. Install dependencies:

   pip install -r requirements.txt

## Run the Application

Start the Flask application:

   python run.py

Open the dashboard in your browser:

   http://127.0.0.1:5000

Enter an API URL to monitor its performance.

## API Metrics Endpoint

The application provides a JSON endpoint:

   http://127.0.0.1:5000/api/metrics

This endpoint returns stored API monitoring records in JSON format and is used for Grafana integration.

## Grafana Integration

1. Start the Flask application.
2. Open Grafana at http://localhost:3000.
3. Configure the Infinity data source plugin.
4. Connect to the JSON endpoint:

   http://127.0.0.1:5000/api/metrics

5. Create dashboard panels to visualize:
   - API Monitoring History
   - Average API Response Time
   - Successful API Checks

## Run Tests

Execute the test suite using:

   python -m pytest -v

## Database

SQLite is used to store API monitoring records, including:

- API URL
- HTTP method
- Status code
- Response time
- Success status
- Error details
- Check timestamp

## Project Objective

The objective of this project is to build a simple API monitoring system that measures API performance, records monitoring data, and provides visual insights through Grafana.

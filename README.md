# Data Processing and Visualization

Fetches students' test scores from a REST API, calculates the average, and draws a bar chart with the average marked as a reference line.

## Run
    pip install requests matplotlib
    python scores.py <scores-api-url>

The API is expected to return JSON objects with `name` and `score`.

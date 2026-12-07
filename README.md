# Job Feed API

A Python-based job feed that cleans job listings, identifies fresher-friendly opportunities, and provides searchable JSON results through a REST API.

## Features

- Normalizes city names and aliases.
- Identifies fresher-friendly jobs using minimum accepted experience.
- Removes duplicate job listings case-insensitively.
- Searches jobs by city and role.
- Returns results sorted by newest posting first.
- Exposes the search functionality through a Flask API.

## Setup

Clone the repository and navigate into the project directory.

Create and activate a virtual environment:

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

## Run the API

    python app.py

The API runs at http://127.0.0.1:5000.

## API Endpoint

### GET /jobs

Returns fresher-friendly jobs by default.

Optional query parameters:

- `city`: Filter by city.
- `q`: Search within job titles.

Example:

    GET http://127.0.0.1:5000/jobs?city=Pune&q=analyst

Returns a JSON array sorted newest first.

## Run Tests

    python -m pytest -q

## Data

Job listings are provided in `data/jobs.json` and are fictional sample data.

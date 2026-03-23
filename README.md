# FastAPI + FDA Assignment

## Overview
This project has two parts:
1. Experimenting with the openFDA API with Python requests
2. Building a simple FastAPI app with accounts and notes

## User Stories

### FastAPI App
- As a user, I can create an account with a username.
- As a user, I can retrieve my account by id.
- If a username already exists, the API returns 409.
- As a user, I can add text notes.
- As a user, I can read my text notes.

### openFDA
- As a user, I can search FDA drug event reports by reaction term and view useful fields from the results.

## Requirements

Before trying any commands first install all requirements:

```
pip install -r requirements.txt
```

## openFDA Practice (`src/fda_practice.py`)

This script makes real requests to the openFDA drug event API.

Thorugh experimenting it is shown:
- basic GET requests
- using query params (`search`, `limit`, `skip`)
- pagination with `skip`
- handling empty results
- pulling useful fields from JSON

## FastAPI App (`src/main.py`)

The newly created API does the following:
- create account with username
- get account by id
- prevent duplicate usernames (409)
- add notes to account
- get notes for account

Uses simple in-memory dictionaries (no database)

The server can be started with:
```
uvicorn src.main:app --reload
```

Docs:
    http://127.0.0.1:8000/docs

## Integration combining FDA experiments with API

The openFDA script was extended to connect to the FastAPI app.

When `fda_practice.py` runs:
- it also creates a user in the FastAPI app
- it fetches FDA reports
- it saves each report as a note for that user via the API

## Tests (`tests/test_main.py`)

Covers:
- account creation
- duplicate username
- get account
- add notes
- get notes

Run:
    pytest

## Linting

This project uses Flake8 for static code analysis to enforce PEP 8 style. Formatting is handled using autopep8.

Run linting from repo root with:

`flake8 src tests`

To format, run the following from repo root:

`autopep8 --in-place --recursive src tests`

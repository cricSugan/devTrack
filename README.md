# DevTrack Backend API

## Project Overview

DevTrack is a Django backend API used for tracking engineering issues. Reporters can create issues, assign priorities, and manage issue statuses.

---

## How to Run the Project

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

```bash
venv\Scripts\activate
```

### Install Django

```bash
pip install django
```

### Run the Server

```bash
python manage.py runserver
```

API URL:

```text
http://127.0.0.1:8000/api/
```

---

## Endpoints

### Reporter APIs

#### POST /api/reporters/

Creates a new reporter.

Sample Fields:

```json
{
  "id": 1,
  "name": "Suganthan",
  "email": "suganthan@gmail.com",
  "team": "backend"
}
```

#### GET /api/reporters/

Returns all reporters.

#### GET /api/reporters/?id=1

Returns a reporter by ID.

---

### Issue APIs

#### POST /api/issues/

Creates a new issue.

Sample Fields:

```json
{
  "id": 1,
  "title": "Login Issue",
  "description": "Login button not working",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1
}
```

#### GET /api/issues/

Returns all issues.

#### GET /api/issues/?id=1

Returns an issue by ID.

#### GET /api/issues/?status=open

Returns all issues with status = open.

---

## Design Decision

I used JSON files (reporters.json and issues.json) instead of a database because the assignment required file-based storage. This kept the project lightweight and allowed me to focus on OOP concepts, API routing, validation, and request handling.

---

## Postman Screenshots

### Success Response
screenshots/issue-success.png

### Failure Response
screenshots/issue-failure.png
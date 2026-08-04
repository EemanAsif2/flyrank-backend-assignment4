# FlyRank Backend Engineering Assignment

A simple Task Management REST API built with **FastAPI** and **SQLite**. This project demonstrates a complete CRUD API where tasks are stored in a SQLite database, allowing data to persist even after the server is restarted.

---

## Features

- RESTful CRUD API
- SQLite database persistence
- Automatic database and table creation
- Health check endpoint
- Automatic Swagger documentation
- Request validation using SQLModel

---

## Tech Stack

- Python 3.9+
- FastAPI
- SQLModel
- SQLAlchemy
- SQLite
- Uvicorn

---

## Requirements

- Python 3.9 or higher

---

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Run the API

```bash
uvicorn main:app --reload
```

The server will start at:

```
http://127.0.0.1:8000
```

---

## Swagger Documentation

Open the interactive API documentation in your browser:

```
http://127.0.0.1:8000/docs
```

---

## Database

This project uses **SQLite** as its database.

- The database file is stored as `tasks.db`
- The database is created automatically on the first run.
- The `task` table is created automatically if it does not already exist.
- Three sample tasks are inserted only the first time the application starts.

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get a task by ID |
| POST | `/tasks` | Create a new task |
| PUT | `/tasks/{id}` | Update an existing task |
| DELETE | `/tasks/{id}` | Delete a task |

---

## Example POST Request

```json
{
  "title": "Buy groceries"
}
```

---

## Example Response

```json
{
  "id": 4,
  "title": "Buy groceries",
  "done": false
}
```

---

## Example SQL Query

```sql
SELECT * FROM task;
```

---

## Database Screenshot

![Database Screenshot](database.png)
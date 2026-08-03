# FlyRank Backend Engineering Assignment

A simple Task Management REST API built with **FastAPI**.

## Features

- RESTful CRUD API
- In-memory task storage
- Health check endpoint
- Automatic Swagger documentation
- Request validation using Pydantic

## Tech Stack

- Python 3
- FastAPI
- Uvicorn
- Pydantic

## Requirements

- Python 3.9+

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn main:app --reload
```

## Swagger Documentation

Open:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get task by ID |
| POST | `/tasks` | Create task |
| PUT | `/tasks/{id}` | Update task |
| DELETE | `/tasks/{id}` | Delete task |

## Example POST Request

```json
{
  "title": "Buy milk"
}
```

## Example Response

```json
{
  "id": 4,
  "title": "Buy milk",
  "done": false
}
```
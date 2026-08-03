# FlyRank Backend Engineering Assignment

A simple Task Management REST API built with FastAPI.

## Features

- Get API information
- Health check endpoint
- Get all tasks
- Get a task by ID
- Create a task
- Update a task
- Delete a task

## Tech Stack

- Python 3
- FastAPI
- Uvicorn

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

## Swagger Documentation

Visit:

```
http://127.0.0.1:8000/docs
```

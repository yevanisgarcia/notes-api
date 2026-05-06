# Notes API - FastAPI + SQLite

A RESTful Notes API built with FastAPI, SQLite, and SQLAlchemy.

## Features

- Create notes
- Read all notes
- Read single note
- Update notes
- Delete notes
- Archive notes
- Search notes
- Pagination
- SQLite database
- Swagger API documentation

## Technologies

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Uvicorn

## Installation

### Clone repository

```bash
git clone https://github.com/YOUR_USERNAME/notes-api-fastapi.git
```

### Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run API

```bash
uvicorn app.main:app --reload
```

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Example Request

POST /notes

```json
{
  "title": "FastAPI Notes",
  "content": "Learning SQLAlchemy",
  "tags": ["python", "fastapi"]
}
```

## Future Improvements

- JWT Authentication
- Docker support
- PostgreSQL
- Alembic migrations
- Unit testing
- CI/CD
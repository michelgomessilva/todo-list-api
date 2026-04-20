# Todo List API

This project is a small educational backend built with FastAPI.
It is designed for mentoring sessions focused on backend fundamentals, clean code, validation, middleware, exception handling, and database integration.

## Folder Structure

```text
.
|-- app
|   |-- core
|   |   |-- exceptions.py
|   |   |-- handlers.py
|   |   `-- middleware.py
|   |-- models
|   |   |-- common.py
|   |   |-- todo.py
|   |   `-- todo_table.py
|   |-- routes
|   |   `-- todo_routes.py
|   |-- services
|   |   `-- todo_service.py
|   |-- database.py
|   `-- main.py
|-- main.py
|-- pyproject.toml
|-- .env.example
`-- README.md
```

## Requirements

- Python >= 3.11
- [uv](https://docs.astral.sh/uv/) package manager
- PostgreSQL database

## Setup

### 1. Install dependencies

```bash
uv sync
```

### 2. Configure environment variables

Copy `.env.example` to `.env` and fill in your database credentials:

```bash
cp .env.example .env
```

```env
DATABASE_URL=postgresql://user:password@localhost:5432/db_name
```

### 3. Run the application

```bash
uv run uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.
Interactive docs at `http://localhost:8000/docs`.

## Main Features

- PostgreSQL persistence with SQLAlchemy ORM
- Request and response validation with Pydantic v2
- Standardized success and error responses (`ApiResponse`, `ErrorResponse`)
- Custom exceptions and global exception handlers
- Request timing middleware (`X-Process-Time` header)
- Service layer for business logic
- Versioned routes under `/api/v1`

## API Endpoints

All routes are prefixed with `/api/v1`.

| Method | Path | Description |
| ------ | ---- | ----------- |
| `POST` | `/api/v1/tasks` | Create a new task |
| `GET` | `/api/v1/tasks` | List all tasks |
| `GET` | `/api/v1/tasks/{task_id}` | Get a task by ID |
| `PUT` | `/api/v1/tasks/{task_id}` | Update a task |
| `PATCH` | `/api/v1/tasks/{task_id}/completion` | Update completion status |
| `DELETE` | `/api/v1/tasks/{task_id}` | Delete a task |

## Response Format

All endpoints return a consistent wrapper:

```json
{
  "success": true,
  "message": "...",
  "data": { ... }
}
```

Errors follow:

```json
{
  "success": false,
  "message": "...",
  "details": {
    "errors": ["..."]
  }
}
```

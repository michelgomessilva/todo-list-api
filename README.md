# Todo List API

This project is a small educational backend built with FastAPI.
It is designed for mentoring sessions focused on backend fundamentals, clean code, validation, middleware, and exception handling.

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
|   |   `-- todo.py
|   |-- routes
|   |   `-- todo_routes.py
|   |-- main.py
|   `-- services
|       `-- todo_service.py
|-- main.py
|-- pyproject.toml
`-- README.md
```

## Setup With uv

```bash
uv init
uv venv
uv add fastapi uvicorn pydantic
uv run uvicorn app.main:app --reload
```

## Main Features

- In-memory CRUD for tasks
- Request and response validation with Pydantic
- Standardized success and error responses
- Custom exceptions and global exception handlers
- Request timing middleware
- Service layer for business logic

## API Endpoints

- `POST /tasks`
- `GET /tasks`
- `GET /tasks/{task_id}`
- `PUT /tasks/{task_id}`
- `PATCH /tasks/{task_id}/completion`
- `DELETE /tasks/{task_id}`

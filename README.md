# Learning Litestar - Sample REST API

A sample REST API built with Python, uv, and Litestar framework. This project demonstrates a simple task management API with CRUD operations.

## Features

- **Modern Python Stack**: Built with Python 3.11+, uv package manager, and Litestar framework
- **REST API**: Full CRUD operations for task management
- **Type Safety**: Uses Python dataclasses and type hints
- **Fast Development**: Hot reload enabled for rapid development
- **In-Memory Storage**: Simple storage for demonstration purposes

## Project Structure

```
learning_litestar/
├── app/
│   ├── __init__.py
│   ├── main.py          # Main application and route handlers
│   ├── models.py        # Data models and DTOs
│   └── storage.py       # In-memory storage
├── pyproject.toml       # Project configuration and dependencies
└── README.md
```

## Prerequisites

- Python 3.11 or higher
- [uv](https://github.com/astral-sh/uv) - Fast Python package manager

### Installing uv

```bash
# On macOS and Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Getting Started

### 1. Install Dependencies

```bash
uv sync
```

### 2. Run the Server

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Health Check

```bash
GET /
```

Returns the health status of the API.

### List All Tasks

```bash
GET /tasks
```

Returns a list of all tasks.

### Get a Specific Task

```bash
GET /tasks/{task_id}
```

Returns a specific task by ID.

### Create a New Task

```bash
POST /tasks
Content-Type: application/json

{
  "title": "Learn Litestar",
  "description": "Build a REST API with Litestar framework",
  "status": "todo"
}
```

Status can be: `todo`, `in_progress`, or `done`

### Update a Task

```bash
PUT /tasks/{task_id}
Content-Type: application/json

{
  "title": "Updated title",
  "status": "in_progress"
}
```

All fields are optional. Only provided fields will be updated.

### Delete a Task

```bash
DELETE /tasks/{task_id}
```

## Example Usage with curl

```bash
# Health check
curl http://localhost:8000/

# Create a task
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "My First Task", "description": "Testing the API"}'

# List all tasks
curl http://localhost:8000/tasks

# Get a specific task (replace {task_id} with actual UUID)
curl http://localhost:8000/tasks/{task_id}

# Update a task
curl -X PUT http://localhost:8000/tasks/{task_id} \
  -H "Content-Type: application/json" \
  -d '{"status": "done"}'

# Delete a task
curl -X DELETE http://localhost:8000/tasks/{task_id}
```

## Interactive API Documentation

Litestar provides automatic API documentation:

- **OpenAPI Schema**: http://localhost:8000/schema
- **Swagger UI**: Available via the schema endpoint

## Development

### Running Tests

```bash
uv run pytest
```

### Code Structure

- **models.py**: Contains data models (`Task`) and DTOs (`CreateTaskDTO`, `UpdateTaskDTO`)
- **storage.py**: Simple in-memory storage implementation
- **main.py**: Route handlers and application configuration

## Task Model

```python
{
  "id": "uuid",
  "title": "string",
  "description": "string | null",
  "status": "todo | in_progress | done",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

## Next Steps

This is a learning project. Here are some ideas for extension:

- Add database persistence (SQLAlchemy, PostgreSQL)
- Add authentication and authorization
- Add filtering and pagination
- Add tests
- Add Docker support
- Add logging and monitoring
- Add data validation with Pydantic

## Resources

- [Litestar Documentation](https://docs.litestar.dev/)
- [uv Documentation](https://github.com/astral-sh/uv)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)

## License

MIT

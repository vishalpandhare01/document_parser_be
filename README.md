# Backend API

A FastAPI backend service with SQLAlchemy ORM, Pydantic validation, and Alembic database migrations.

## Tech Stack

- **Framework:** FastAPI
- **ASGI Server:** Uvicorn
- **ORM:** SQLAlchemy 2.0
- **Migrations:** Alembic
- **Validation & Settings:** Pydantic v2, `pydantic-settings`, `python-dotenv`

## Project Structure

```text
backend/
├── alembic/
│   ├── versions/
│   │   └── 56822ad3fdc1_create_items_table.py
│   ├── env.py
│   ├── script.py.mako
│   └── README
├── app/
│   ├── document_parser/
│   │   ├── controller/
│   │   │   └── document_controller.py
│   │   ├── model/
│   │   │   └── document_model.py
│   │   ├── routes/
│   │   │   └── documents_routes.py
│   │   ├── schema/
│   │   │   └── document_schema.py
│   │   └── utils.py
│   ├── __init__.py
│   └── main.py
├── config/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   └── settings.py
├── alembic.ini
└── README.md
```

## Getting Started

### 1. Navigate to the backend directory

```bash
cd backend
```

### 2. Configure Environment Variables

Create a `.env` file in `backend/` with the following variables:

| Variable | Required | Default | Description |
| --- | :---: | --- | --- |
| `DATABASE_URL` | Yes | — | SQLAlchemy database connection string |
| `APP_NAME` | No | `None` | Application name |
| `DEBUG` | No | `None` | Debug mode flag |
| `SECRET_KEY` | No | `None` | Secret key for the application |
| `HOST` | No | `0.0.0.0` | Server bind host |
| `PORT` | No | `8000` | Server bind port |

Example `.env`:

```env
DATABASE_URL=postgresql+psycopg://user:password@localhost:5432/dbname
APP_NAME=aiml-backend
DEBUG=true
SECRET_KEY=change-me
HOST=0.0.0.0
PORT=8000
```

### 3. Apply Database Migrations

```bash
alembic upgrade head
```

## Running the Server

Development (auto-reload):

```bash
uvicorn app.main:app --reload
```

Production:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Production with multiple workers:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers <num_workers>
```

Once running, interactive API documentation is available at:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## API Endpoints

| Method | Path | Description | Request Body | Response |
| --- | --- | --- | --- | --- |
| `GET` | `/` | Root health/welcome endpoint | — | `200 OK` `{"message": "Hello World"}` |
| `POST` | `/items/` | Create a new item | `{"name": "string"}` (length 1–100) | `201 Created` `{"id": 1, "name": "string"}` |

### Example Request

```bash
curl -X POST http://localhost:8000/items/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Sample Document"}'
```

## Database Migrations (Alembic)

### Registering New Models

Before autogenerating a migration for a new SQLAlchemy model, import it in [`alembic/env.py`](alembic/env.py) so that Alembic detects it via `Base.metadata`:

```python
from app.document_parser.model.document_model import Item  # noqa: F401
```

### Creating and Applying Migrations

```bash
# Generate a new migration from model changes
alembic revision --autogenerate -m "describe your change"

# Apply all pending migrations
alembic upgrade head
```

### Handling Multiple Migration Heads

If parallel branches create diverging migration heads, create a merge revision to tie them together:

```bash
alembic merge heads -m "merge migrations"
alembic upgrade head
```

> **Tip:** If both branches modify the same table or column, review the merged order carefully (or rebase and regenerate your migration before merging the PR). Running `alembic check` or `alembic heads` in CI catches multiple-head conflicts before they reach production.

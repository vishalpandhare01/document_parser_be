# Backend API

A FastAPI backend service for document upload, parsing, and Retrieval-Augmented Generation (RAG) chat powered by Ollama, pgvector, SQLAlchemy ORM, Pydantic v2, and Alembic migrations.

## Tech Stack

- **Framework:** FastAPI
- **ASGI Server:** Uvicorn
- **ORM & Database:** SQLAlchemy 2.0, PostgreSQL with `pgvector`
- **Migrations:** Alembic
- **Validation & Settings:** Pydantic v2, `pydantic-settings`, `python-dotenv`
- **LLM & Embeddings:** Ollama (`ollama`)
- **Vector Search:** pgvector (`pgvector`, HNSW cosine similarity index)
- **Document Processing:** PyMuPDF (`fitz`), `langchain-text-splitters`, `aiofiles`, `numpy`

## Project Structure

```text
backend/
├── alembic/
│   ├── versions/
│   │   ├── 56822ad3fdc1_create_items_table.py
│   │   ├── 76d314578a2f_file_details_added.py
│   │   ├── a1b2c3d4e5f6_add_document_chunks_pgvector.py
│   │   └── edb3b5ca3796_merge_migrations.py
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
│   │   └── utlis/
│   │       └── file_extractor.py
│   ├── ollama_llm/
│   │   ├── gen_context.py
│   │   ├── gen_embbedings.py
│   │   ├── index.py
│   │   └── text_splitters.py
│   ├── __init__.py
│   └── main.py
├── config/
│   ├── storage/
│   │   ├── base.py
│   │   └── local.py
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── logging_config.py
│   └── settings.py
├── alembic.ini
└── README.md
```

## Prerequisites

- Python 3.10+
- PostgreSQL with the [`pgvector`](https://github.com/pgvector/pgvector) extension available (enabled automatically via `CREATE EXTENSION IF NOT EXISTS vector` during migrations)
- [Ollama](https://ollama.com/) running locally with your chosen embedding and chat models pulled (for example: `ollama pull all-minilm` and `ollama pull qwen2.5-coder:1.5b-base`)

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
| `EMBEDDING_OLLAMA_MODEL` | Yes | — | Ollama model used for generating embeddings (e.g. `all-minilm`) |
| `EMBEDDING_DIMENSION` | No | `384` | Vector dimension matching your embedding model (used by `pgvector`) |
| `CHAT_OLLAMA_MODEL` | Yes | — | Ollama model used for chat responses (e.g. `qwen2.5-coder:1.5b-base`) |
| `APP_NAME` | No | `None` | Application name |
| `DEBUG` | No | `None` | Debug mode flag |
| `SECRET_KEY` | No | `None` | Secret key for the application |
| `HOST` | No | `0.0.0.0` | Server bind host |
| `PORT` | No | `8000` | Server bind port |

Example `.env`:

```env
APP_NAME="FastAPI AI ML App"
HOST=0.0.0.0
PORT=8000
DEBUG=True
SECRET_KEY="change-me"
DATABASE_URL=postgresql+psycopg2://postgres:postgres@localhost:5432/aiml_db
EMBEDDING_OLLAMA_MODEL=all-minilm
EMBEDDING_DIMENSION=384
CHAT_OLLAMA_MODEL=qwen2.5-coder:1.5b-base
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

| Method | Path | Description | Request | Response |
| --- | --- | --- | --- | --- |
| `GET` | `/` | Root health/welcome endpoint | — | `200 OK` `{"message": "Hello World"}` |
| `POST` | `/files/` | Upload a document to local storage (`uploads/`), save metadata, and index PDF chunks into `pgvector` | `multipart/form-data` (`file`) | `201 Created` `FileResponse` |
| `POST` | `/chat/` | Ask a question against an uploaded PDF document using Ollama + `pgvector` | `{"file_id": "uuid", "user_message": "string"}` | `200 OK` `{"id": 1, "bot_message": "string"}` |

### Example Requests

Upload a file:

```bash
curl -X POST http://localhost:8000/files/ \
  -F "file=@/path/to/document.pdf"
```

Chat with an uploaded document:

```bash
curl -X POST http://localhost:8000/chat/ \
  -H "Content-Type: application/json" \
  -d '{"file_id": "<file-uuid>", "user_message": "Summarize this document."}'
```

## Database Migrations (Alembic)

### Registering New Models

Before autogenerating a migration for a new SQLAlchemy model, import it in [`alembic/env.py`](alembic/env.py) so that Alembic detects it via `Base.metadata`:

```python
from app.document_parser.model.document_model import Item, FileDetail, DocumentChunk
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

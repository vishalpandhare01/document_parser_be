from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import config
from app.document_parser.routes.documents_routes import chat_management, file_management

app = FastAPI(title="DocuMind AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.get("/")(lambda: {"message": "Hello World", "status": "ok"})
app.include_router(file_management)
app.include_router(chat_management)



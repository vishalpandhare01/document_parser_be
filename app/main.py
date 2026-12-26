from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.config import (
    allow_credentials , 
    allow_headers , 
    allow_methods , 
    allow_origins 
    )

from app.document_parser.routes.documents_routes import chat_management, file_management

app = FastAPI(title="DocuMind AI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=allow_credentials,
    allow_methods=allow_methods,
    allow_headers=allow_headers,
)

app.get("/")(lambda: {"message": "Hello World", "status": "ok"})
app.include_router(file_management)
app.include_router(chat_management)



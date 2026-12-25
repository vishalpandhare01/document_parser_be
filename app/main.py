from fastapi import FastAPI
from config import config
from app.document_parser.routes.documents_routes import  chat_management , file_management

app = FastAPI()


app.get("/")(lambda: {"message": "Hello World"})
app.include_router(file_management)
app.include_router(chat_management)



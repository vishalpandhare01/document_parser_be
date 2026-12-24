from fastapi import FastAPI
from config import config
from app.document_parser.routes.documents_routes import  items_router

app = FastAPI()


app.get("/")(lambda: {"message": "Hello World"})
app.include_router(items_router)



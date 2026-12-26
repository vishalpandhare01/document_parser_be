from dotenv import load_dotenv
import os
load_dotenv()



app_name = os.getenv("APP_NAME")
debug = os.getenv("DEBUG")
secret_key = os.getenv("SECRET_KEY")
database_url = os.getenv("DATABASE_URL")
host = os.getenv("HOST", "0.0.0.0")
port = int(os.getenv("PORT", 8000))
embedding_ollama_model = os.getenv("EMBEDDING_OLLAMA_MODEL")
embedding_dimension = int(os.getenv("EMBEDDING_DIMENSION", "384"))
chat_ollama_model = os.getenv("CHAT_OLLAMA_MODEL")


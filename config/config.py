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
def _parse_csv_env(key: str, default: str = "") -> list[str]:
    value = os.getenv(key, default)
    return [item.strip() for item in value.split(",") if item.strip()]


allow_origins = _parse_csv_env("ALLOW_ORIGINS")
allow_credentials = os.getenv("ALLOW_CREDENTIALS", "False").strip().lower() in (
    "true",
    "1",
    "yes",
)
allow_methods = _parse_csv_env("ALLOW_METHODS", "*")
allow_headers = _parse_csv_env("ALLOW_HEADERS", "*")

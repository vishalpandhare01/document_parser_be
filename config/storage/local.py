from pathlib import Path
import aiofiles
from config.storage.base import StorageBackend

UPLOAD_DIR = Path(__file__).resolve().parents[2] / "uploads"


class LocalStorage(StorageBackend):

    def __init__(self):
        UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    async def save(self, file, storage_key: str):
        path = UPLOAD_DIR / storage_key
        path.parent.mkdir(parents=True, exist_ok=True)

        async with aiofiles.open(path, "wb") as f:
            while chunk := await file.read(1024 * 1024):
                await f.write(chunk)

        return str(path)

    async def delete(self, storage_key: str):
        path = UPLOAD_DIR / storage_key

        if path.exists():
            path.unlink()

        return "delete successfully"

    async def get(self, storage_key: str):
        path = UPLOAD_DIR / storage_key
        if not path.exists():
            return None
        return path

    
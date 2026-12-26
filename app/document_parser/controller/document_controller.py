from fastapi import Depends , HTTPException , UploadFile, File
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from config.database import get_db
from app.document_parser.model.document_model import FileDetail
from app.document_parser.schema.document_schema import (
    ChatRequest ,
    ChatResponse
)
from pathlib import Path
import uuid
from config.storage.local import LocalStorage
from app.ollama_llm.index import generate_response, ingest_file_embeddings


storage = LocalStorage()


async def upload_file_controller(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_id = str(uuid.uuid4())

    extension = Path(file.filename or "").suffix

    storage_key = f"{file_id}{extension}"

    try:
        saved_path = await storage.save(file, storage_key)

        file_size = (await file.seek(0)) or 0


        db_file = FileDetail(
            id=file_id,
            file_name=file.filename or "unnamed",
            storage_key=storage_key,
            storage_type="local",
            content_type=file.content_type,
            file_size=file_size
        )

        db.add(db_file)
        db.commit()

        if extension.lower() == ".pdf" or file.content_type == "application/pdf":
            ingest_file_embeddings(file_id, saved_path, db)

        return db_file

    except Exception:
        await storage.delete(storage_key)
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="File upload failed"
        )
    

async def boat_chat_controller(payload:ChatRequest ,db: Session = Depends(get_db) ):
        try:
            response = await generate_response(
                payload.file_id,
                prompt=payload.user_message,
                db=db,
            )

            if response == "file not found":
                  raise HTTPException(
                        status_code=404,
                        detail="File Not Found"
                    )

            if not response:
                raise HTTPException(
                    status_code=500,
                    detail="Something went wrong"
                )

            return ChatResponse(
                id=1,
                bot_message=str(response)
            )

        except HTTPException:
            raise

        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=str(e)
            )

            

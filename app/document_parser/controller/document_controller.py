from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from config.database import get_db
from app.document_parser.model.document_model import Item
from app.document_parser.schema.document_schema import ItemCreate, ItemRead

def create_item_controller(payload: ItemCreate, db: Session = Depends(get_db)):
    db_item = Item(name=payload.name)
    try:
        db.add(db_item)
        db.commit()
        db.refresh(db_item)
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database error") from exc
    return db_item


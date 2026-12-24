from fastapi import APIRouter ,status ,Depends
from app.document_parser.controller.document_controller import create_item_controller

items_router = APIRouter(prefix="/items", tags=["Items"])
from app.document_parser.schema.document_schema import ItemCreate ,ItemRead


@items_router.post("/", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_item(result: ItemRead = Depends(create_item_controller)):
    return result


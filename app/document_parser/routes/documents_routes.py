from fastapi import APIRouter, status, Depends
from app.document_parser.controller.document_controller import (
    upload_file_controller,
    list_files_controller,
    delete_file_controller,
    boat_chat_controller,
)

from app.document_parser.schema.document_schema import (
    FileResponse,
    ChatRequest,
    ChatResponse,
)


# =========================== file manager ========================================
file_management = APIRouter(prefix="/files", tags=["File_Manager"])


# file upload api
@file_management.post("/", response_model=FileResponse, status_code=status.HTTP_201_CREATED)
def upload_file(result: FileResponse = Depends(upload_file_controller)):
    return result


# get file list and search
@file_management.get("/", response_model=list[FileResponse], status_code=status.HTTP_200_OK)
def list_files(result: list[FileResponse] = Depends(list_files_controller)):
    return result


# delete file
@file_management.delete("/{file_id}", status_code=status.HTTP_200_OK)
def delete_file(result: dict = Depends(delete_file_controller)):
    return result


# =========================== chat manager ======================================== 
chat_management = APIRouter(prefix="/chat", tags=["Chat_Manager"])

# start chat 
@chat_management.post("/", response_model=ChatResponse, status_code=status.HTTP_200_OK)
def boat_chat(result: ChatResponse = Depends(boat_chat_controller)):
    return result



# upload_file_controller


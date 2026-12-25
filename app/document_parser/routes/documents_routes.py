from fastapi import APIRouter ,status ,Depends
from app.document_parser.controller.document_controller import (
    upload_file_controller,
    boat_chat_controller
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

# get file by id 
# get file list and search
# delete file 


# =========================== chat manager ======================================== 
chat_management = APIRouter(prefix="/chat", tags=["Chat_Manager"])

# start chat 
@chat_management.post("/", response_model=ChatResponse, status_code=status.HTTP_200_OK)
def boat_chat(result: ChatResponse = Depends(boat_chat_controller)):
    return result



# upload_file_controller


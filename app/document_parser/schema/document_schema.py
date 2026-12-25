from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)

class ItemRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str

class FileResponse(BaseModel):
    id: str
    file_name: str
    file_size: int
    storage_type: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)



class ChatResponse(BaseModel):
    id:int
    bot_message:str

class ChatRequest(BaseModel):
    user_message:str
    file_id:str 





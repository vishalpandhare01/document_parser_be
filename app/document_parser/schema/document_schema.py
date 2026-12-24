from pydantic import BaseModel, ConfigDict, Field

class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)

class ItemRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str

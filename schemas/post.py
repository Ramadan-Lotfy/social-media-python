from pydantic import BaseModel, Field

class PostCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=100)

class PostResponse(BaseModel):
    id: int
    content: str
    owner_id: int

    class Config:
        from_attributes = True
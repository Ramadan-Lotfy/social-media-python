from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    email: EmailStr
    username: str= Field(..., min_length=3, max_length=50)
    password: str= Field(..., min_length=6, max_length=12, regex=r'^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{6,12}$')

class UserResponse(BaseModel):
    id: int
    email: str
    username: str

    class Config:
        from_attributes = True
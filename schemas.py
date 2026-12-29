from pydantic import BaseModel, Field
from typing import Optional


class CategoryCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)

class CategoryResponse(BaseModel):
    id: int
    name: str

class Config:
    from_attributes = True


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    price: float = Field(gt=0)
    category_id: Optional [int] = None


class ItemResponse(BaseModel):
    id: int
    name: str
    price:float
    category_id: Optional[int] = None
    owner_id: int
    category: Optional[CategoryResponse] = None
    
    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    username: str
    email: str
    password:str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str




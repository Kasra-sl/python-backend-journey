from pydantic import BaseModel, Field
from typing import Optional


class CategoryCreate(BaseModel):
    name: str = Field(min_length=2, nax_length=50)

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
    category: Optional[CategoryResponse] = None

    class Config:
        from_attributes = True
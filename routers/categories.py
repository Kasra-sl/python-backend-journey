from typing import List
from database import get_db
from fastapi import APIRouter, Depends, status
import models
import schemas
from sqlalchemy.orm import Session

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post(
    "/",
    response_model=schemas.CategoryResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_category(
    category: schemas.CategoryCreate, db: Session = Depends(get_db)
):
    db_category = models.Category(name=category.name)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

@router.get("/", response_model=List[schemas.CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    categories = db.query(models.Category).all()
    return categories
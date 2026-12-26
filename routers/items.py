from typing import List
from database import get_db
from fastapi import APIRouter, Depends, HTTPException, status
import models
import schemas
from sqlalchemy.orm import Session

router = APIRouter(prefix="/items", tags=["Items"])

@router.post(
    "/", response_model=schemas.ItemResponse, status_code=status.HTTP_201_CREATED
)
def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    if item.category_id is not None:
        category= (
            db.query(models.Category)
            .filter(models.Category.id == item.category_id)
            .first()
        )
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"category with id {item.category_id} not found"
            )
    db_item = models.Item(
        name=item.name, price=item.price, category_id=item.category_id
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/", response_model=List[schemas.ItemResponse])
def get_all_items(db: Session = Depends(get_db)):
    items = db.query(models.Item).all()
    return items

@router.get("/{item_id}", response_model=schemas.ItemResponse)
def get_single_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found",
        )
    return item

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found",
        )
    db.delete(item)
    db.commit()
    return None

@router.put("/{item_id}", response_model=schemas.ItemResponse)
def update_item(
    item_id: int, updated_item: schemas.ItemCreate, db: Session = Depends(get_db)
):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id}not found",
        )
    if updated_item.category_id is not None:
        category = (db.query(models.Category).filter(models.Category.id == updated_item.category_id).first()
        )
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail=f"Category with id {updated_item.category_id} not found",)
    item.name = updated_item.name
    item.price = updated_item.price
    item.category_id = updated_item.category_id

    db.commit()
    db.refresh(item)
    return item




            
            
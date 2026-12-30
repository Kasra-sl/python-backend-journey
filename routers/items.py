from typing import List, Optional
from database import get_db
from fastapi import APIRouter, Depends, HTTPException, status, Query
import models
import schemas
from sqlalchemy.orm import Session
from security import get_current_user


router = APIRouter(prefix="/items", tags=["Items"])

@router.post(
    "/",
    response_model=schemas.ItemResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_item(
    item: schemas.ItemCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    if item.category_id is not None:
        category = (
            db.query(models.Category)
            .filter(models.Category.id == item.category_id)
            .first()
        )

        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found",
            )

    db_item = models.Item(
        name=item.name,
        price=item.price,
        category_id=item.category_id,
        owner_id=current_user.id,
    )

    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    return db_item


@router.get("/", response_model=List[schemas.ItemResponse])
def get_all_items(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
    limit: int = Query(default=10, ge= 1, le=100),
    skip: int = Query(default=0, ge=0),
    search: Optional[str] = None,
    min_price: Optional[float] = Query(default=None, ge=0),
    max_price: Optional[float] = Query(default=None, ge=0),
):
    query = db.query(models.Item).filter(models.Item.owner_id == current_user.id)
    if search:
        query = query.filter(models.Item.name.ilike(f"%{search}%"))
    if min_price is not None:
        query = query.filter(models.Item.price >= min_price)
    if max_price is not None:
        query = query.filter(models.Item.price <= max_price)


    items = query.offset(skip).limit(limit).all()
    return items

@router.get("/{item_id}", response_model=schemas.ItemResponse)
def get_single_item(item_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user),):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found",
        )
    if item.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this item",
        )
    return item



@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found",
        )

    # فقط کاربر با نقش ادمین اجازه حذف دارد
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin users are allowed to delete items",
        )

    db.delete(item)
    db.commit()
    return None

@router.put("/{item_id}", response_model=schemas.ItemResponse)
def update_item(
    item_id: int, updated_item: schemas.ItemCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found",
        )

    if item.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this item"
        )
    if updated_item.category_id is not None:
        category = (db.query(models.Category).filter(models.Category.id == updated_item.category_id).first()
        )
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail=f"Category with id {updated_item.category_id} not found",)
        item.category_id = updated_item.category_id
    else:
        item.category_id = None

    item.name = updated_item.name
    item.price = updated_item.price

    db.commit()
    db.refresh(item)
    return item


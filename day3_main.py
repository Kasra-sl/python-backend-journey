from fastapi import FastAPI, Depends,HTTPException, status
from sqlalchemy.orm import Session

from database import engine, Base, get_db
import models
import schemas
from typing import List

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory API with DB")
@app.get("/")
def read_root():
    return {"message":"Database is connected!"}


@app.post(
    "/items",
    response_model=schemas.ItemResponse,
    status_code=status.HTTP_201_CREATED,
)
def creat_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
    db_item = models.Item(name=item.name, price=item.price)

    db.add(db_item)

    db.commit()

    db.refresh(db_item)

    return db_item


@app.get("/items", response_model= List[schemas.ItemResponse])
def get_all_items(db: Session = Depends(get_db)):
    items = db.query(models.Item).all()
    return items
@app.get("/items/{item_id}",response_model = schemas.ItemResponse)
def get_single_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = f"Item with id {item_id} not found"
        )
    return item


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    db.delete(item)
    db.commit()
    return None

@app.put("/items/{item_id}", response_model=schemas.ItemResponse)
def update_item(item_id: int, updated_item: schemas.ItemCreate, db: Session = Depends(get_db)):
    item = db.query(models.Item).filter(models.Item.id == item_id).first()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    item.name = updated_item.name 
    item.price = updated_item.price

    db.commit()
    db.refresh(item)
    return item
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# 1. کلاس اسکیما همیشه اول تعریف میشه
class ItemCreate(BaseModel):
    name: str = Field(min_length = 2, max_length = 50)
    price: float = Field(gt = 0, le = 100000)


# 2. دیتابیس فرضی
fake_database = {
    1: {"name": "Laptop", "price": 1000},
    2: {"name": "Mouse", "price": 20},
    3: {"name": "Keyboard", "price": 50},
}
@app.get("/items")
def get_all_items():
    return fake_database


# 3. اندپوینت‌ها
@app.get("/")
def read_root():
    return {"message": "Hello World! welcome to our Backend API and shop API"}


@app.get("/status")
def get_status():
    return {
        "status": "online",
        "day": 2,
        "framework": "FastAPI"
    }


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id in fake_database:
        return fake_database[item_id]
    raise HTTPException(status_code=404, detail="Item not found")


@app.get("/search")
def search_items(max_price: int = 100):
    results = [item for item in fake_database.values() if item["price"] <= max_price]
    return {"max_price_limit": max_price, "results": results}


@app.post("/items")
def create_item(item: ItemCreate):
    new_id = max(fake_database.keys()) + 1 if fake_database else 1
    fake_database[new_id] = item.model_dump()
    return {"message": "Item created successfully","id": new_id, "item":fake_database[new_id]}
@app.put("/items/{item_id}")
def update_item(item_id: int, item: ItemCreate):
    if item_id not in fake_database:
        raise HTTPException(status_code=404, detail="Item not found to update")
    fake_database[item_id] = item.model_dump()
    return {"message": "Item updated successfully", "updated_data": fake_database[item_id]}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in fake_database:
        raise HTTPException(status_code=404, detail="Item not found to delete")

    delete_item = fake_database.pop(item_id)
    return{"message": "Item deleted successfully", "deleted_item":delete_item}

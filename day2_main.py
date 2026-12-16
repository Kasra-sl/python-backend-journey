from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# 1. کلاس اسکیما همیشه اول تعریف میشه
class ItemCreate(BaseModel):
    name: str
    price: float


# 2. دیتابیس فرضی
fake_database = {
    1: {"name": "Laptop", "price": 1000},
    2: {"name": "Mouse", "price": 20},
    3: {"name": "Keyboard", "price": 50},
}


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
    new_id = max(fake_database.keys()) + 1
    fake_database[new_id] = {"name": item.name, "price": item.price}
    return {
        "message": "Item created successfully",
        "item_id": new_id,
        "data": fake_database[new_id]
    }


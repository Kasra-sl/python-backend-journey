from fastapi import FastAPI
from database import Base, engine
import models
from routers import items, categories, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory API with DB")

app.include_router(items.router)
app.include_router(categories.router)
app.include_router(auth.router)
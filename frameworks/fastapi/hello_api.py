"""
FastAPI - Getting Started
Building modern Python APIs
"""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
import uvicorn

app = FastAPI(
    title="Study Notes API",
    description="Learning FastAPI",
    version="1.0.0"
)

# Pydantic models for validation
class Item(BaseModel):
    name: str
    price: float
    is_available: bool = True
    description: Optional[str] = None

class ItemResponse(BaseModel):
    id: int
    name: str
    price: float
    message: str

# In-memory storage
items_db: dict[int, Item] = {}
item_counter = 0

# Routes
@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI!"}

@app.get("/items")
async def list_items(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    items = list(items_db.items())[skip:skip+limit]
    return {"items": [{"id": k, **v.dict()} for k, v in items]}

@app.get("/items/{item_id}")
async def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, **items_db[item_id].dict()}

@app.post("/items", response_model=ItemResponse)
async def create_item(item: Item):
    global item_counter
    item_counter += 1
    items_db[item_counter] = item
    return ItemResponse(
        id=item_counter,
        name=item.name,
        price=item.price,
        message="Item created successfully"
    )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

# Updated: 2024-12-30

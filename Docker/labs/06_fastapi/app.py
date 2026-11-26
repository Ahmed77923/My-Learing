from typing import List, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Dockerized Items API", version="1.0.0")


class ItemCreate(BaseModel):
    name: str
    price: float


class Item(ItemCreate):
    id: int


items: List[Item] = [Item(id=1, name="Keyboard", price=49.99)]


@app.get("/")
def root():
    return {"message": "Running inside Docker"}


@app.get("/items/", response_model=List[Item])
def list_items():
    return items


@app.post("/items/", response_model=Item)
def create_item(item: ItemCreate):
    new_id = max((i.id for i in items), default=0) + 1
    new_item = Item(id=new_id, **item.model_dump())
    items.append(new_item)
    return new_item


@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    for item in items:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

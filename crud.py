from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Fake database
items = []

# Pydantic Model
class Item(BaseModel):
    id: int
    name: str
    price: float


# CREATE
@app.post("/items/")
def create_item(item: Item):
    items.append(item)
    return {"message": "Item created", "item": item}


# READ ALL
@app.get("/items/")
def get_items():
    return items


# READ SINGLE
@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item.id == item_id:
            return item
    return {"error": "Item not found"}


# UPDATE
@app.put("/items/{item_id}")
def update_item(item_id: int, updated_item: Item):
    for index, item in enumerate(items):
        if item.id == item_id:
            items[index] = updated_item
            return {"message": "Item updated", "item": updated_item}
    return {"error": "Item not found"}


# DELETE
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for index, item in enumerate(items):
        if item.id == item_id:
            deleted = items.pop(index)
            return {"message": "Item deleted", "item": deleted}
    return {"error": "Item not found"}
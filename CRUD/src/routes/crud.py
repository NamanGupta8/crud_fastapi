from fastapi import APIRouter
from src.model.crud_model import Item, ItemUpdate
import src.controller.crud_controller as crud_controller

# APIRouter works just like the main FastAPI app but for a specific section of routes
# This router's prefix and tags are set in index.py when it's included
router = APIRouter()

@router.post("/")
def create_item(item: Item):
    return crud_controller.create_item(item)

@router.get("/")
def get_all_items():
    return crud_controller.get_all_items()

@router.get("/{item_id}")
def get_item(item_id: int):
    # {item_id} in the path is automatically passed as an argument
    return crud_controller.get_item(item_id)

@router.put("/{item_id}")
def update_item(item_id: int, payload: ItemUpdate):
    # item_id comes from the path, payload comes from the request body
    return crud_controller.update_item(item_id, payload)

@router.delete("/{item_id}")
def delete_item(item_id: int):
    return crud_controller.delete_item(item_id)
from fastapi import HTTPException
from src.model.crud_model import Item, ItemUpdate
from typing import Dict
# This acts as our in-memory database (a simple dictionary)
# Key   → item ID (int)
# Value → item data (dict)
_db: Dict[int, dict] = {}

# This counter auto-increments to give each item a unique ID
_counter: int = 0

def create_item(item: Item)->dict:
    global _counter
    _counter += 1

    #model_dump() converts the Pydantic model into a plain Python dict
    record = {"id": _counter, **item.model_dump()}
    _db[_counter] = record
    return record

def get_all_items() -> list:
    # .values() gives all items stored in the dict — we wrap it in list()
    return list(_db.values())

def get_item(item_id: int)-> dict:
    item = _db.get(item_id)
    # .values() gives all items stored in the dict — we wrap it in list()
    if not item:
        raise HTTPException(status_code=404, detail=f"Item with id {item_id} not found")
    return item

def update_item(item_id: int, payload:ItemUpdate)-> dict:
    # Reuse get_item so we automatically get a 404 if item doesn't exist
    item = get_item(item_id)

    # exclude_unset=True means only fields the user actually sent are included
    # This allows partial updates — e.g. only updating 'price' without touching 'name'

    updates = payload.model_dump(exclude_unset = True)
    item.update(updates)
    _db[item_id] = item
    return item

def delete_item(item_id: int)-> dict:
    get_item(item_id) # Will raise 404 if item doesn't exist
    del _db[item_id]
    return {"message":f"Item with id {item_id} deleted successfully"}

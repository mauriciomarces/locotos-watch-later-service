from fastapi import APIRouter, HTTPException
from app.core.database import watch_later_collection
from app.schemas.watch_later import WatchLater
from typing import List

router = APIRouter()

@router.post("/watch-later", response_model=WatchLater)
def add_watch_later(item: WatchLater):
    if watch_later_collection.find_one({"user_id": item.user_id, "content_id": item.content_id}):
        raise HTTPException(status_code=400, detail="Ya existe en ver más tarde")
    watch_later_collection.insert_one(item.dict())
    return item

@router.get("/watch-later/{user_id}", response_model=List[WatchLater])
def get_watch_later(user_id: str):
    items = list(watch_later_collection.find({"user_id": user_id}, {"_id": 0}))
    return items

@router.delete("/watch-later/{user_id}/{content_id}")
def remove_watch_later(user_id: str, content_id: str):
    result = watch_later_collection.delete_one({"user_id": user_id, "content_id": content_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="No encontrado")
    return {"detail": "Eliminado"}

from fastapi import APIRouter, HTTPException
from app.core.database import watch_later_collection
from app.schemas.watch_later import WatchLater
from typing import List

router = APIRouter()

@router.post("/watch-later", response_model=WatchLater)
def add_watch_later(item: WatchLater):
    """Agregar una película/serie a la lista de ver más tarde"""
    if watch_later_collection.find_one({"id_usuario": item.id_usuario, "id_contenido": item.id_contenido}):
        raise HTTPException(status_code=400, detail="Ya existe en ver más tarde")
    watch_later_collection.insert_one(item.dict())
    return item

@router.get("/watch-later/{id_usuario}", response_model=List[WatchLater])
def get_watch_later(id_usuario: int):
    """Obtener lista de ver más tarde de un usuario"""
    items = list(watch_later_collection.find({"id_usuario": id_usuario}, {"_id": 0}))
    return items

@router.delete("/watch-later/{id_usuario}/{id_contenido}")
def remove_watch_later(id_usuario: int, id_contenido: int):
    """Remover un contenido de la lista de ver más tarde"""
    result = watch_later_collection.delete_one({"id_usuario": id_usuario, "id_contenido": id_contenido})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="No encontrado")
    return {"detail": "Eliminado"}

@router.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok", "service": "watch-later"}

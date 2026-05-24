from pydantic import BaseModel, Field
from typing import Optional

class WatchLater(BaseModel):
    user_id: str = Field(..., description="ID del usuario o perfil")
    content_id: str = Field(..., description="ID del contenido a ver más tarde")
    added_at: Optional[str] = Field(None, description="Fecha de agregado")

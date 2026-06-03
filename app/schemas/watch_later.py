from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class WatchLater(BaseModel):
    id_usuario: int = Field(..., description="ID del usuario o perfil")
    id_contenido: int = Field(..., description="ID del contenido a ver más tarde")
    fecha_agregado: Optional[str] = Field(default_factory=lambda: datetime.utcnow().isoformat(), description="Fecha de agregado")

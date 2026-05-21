from pydantic import BaseModel
from typing import Optional

class Personaje(BaseModel):
    nombre: str
    raza: str
    poder: int
    tecnica: str
    afiliacion: str
    imagen: Optional[str] = None
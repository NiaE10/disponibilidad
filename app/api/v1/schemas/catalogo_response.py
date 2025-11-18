from pydantic import BaseModel

class CatalogoResponse(BaseModel):
    store_id: int
    nombre: str
    description: str
    precio: float
    talla: str
    color: str
    stock: float
    duracion_minutes: float
    
from pydantic import BaseModel

class TransSchema(BaseModel):
    id: int | None = None
    tarj_origen: str
    tarj_destino: str
    nombre: str
    mes_exp: int
    anio_exp: int
    cvv: int
    monto: float

    class Config:
        from_attributes = True
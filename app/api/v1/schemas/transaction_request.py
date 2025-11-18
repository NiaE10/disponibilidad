from pydantic import BaseModel

class TransactionRequest(BaseModel):
    numero_tarjeta_origen: str
    numero_tarjeta_destino: str
    nombre_cliente: str
    mes_exp: int
    anio_exp: int
    cvv: int
    monto: float
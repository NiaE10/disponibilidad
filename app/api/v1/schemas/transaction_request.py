from pydantic import BaseModel

class TransactionRequest(BaseModel):
    cuenta_origen: str
    cuenta_destino: str
    nombre_cliente: str
    mes_exp: int
    anio_exp: int
    cvv: int
    monto: float
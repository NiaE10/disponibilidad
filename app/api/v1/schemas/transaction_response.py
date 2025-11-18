from pydantic import BaseModel

class TransactionResponse(BaseModel):
    CreadaUTC: str
    IdTransaccion: str
    TipoTransaccion: str
    MontoTransaccion: float
    MarcaTarjeta: str
    NumeroTarjeta: str
    NumeroAutorizacion: str
    NombreEstado: str
    Firma: str
    Mensaje: str

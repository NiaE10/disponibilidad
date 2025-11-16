from pydantic import BaseModel

class TransactionResponse(BaseModel):
    NombreComercio: str
    CreadaUTC: str
    idTransaccion: str
    TipoTransaccion: str
    MontoTransaccion: float
    moneda: str
    MarcaTarjeta: str
    NumeroTarjeta: str
    NumeroAutorizacion: str
    nombreEstado: str
    Firma: str
    Mensaje: str
    monto: float
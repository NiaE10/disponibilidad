from fastapi import APIRouter
from app.api.v1.schemas.transaction_request import TransactionRequest
from app.api.v1.schemas.transaction_response import TransactionResponse
from app.services.bank_service import BankService

router = APIRouter()

@router.post("/", response_model=TransactionResponse)
async def create_transaction(request: TransactionRequest):
    data = {
        "NumeroTarjetaOrigen": request.cuenta_origen,
        "NumeroTarjetaDestino": request.cuenta_destino,
        "NombreCliente": request.nombre_cliente,
        "mesExp": request.mes_exp,
        "anioExp": request.anio_exp,
        "cvv": request.cvv,
        "monto": request.monto,
    }

    respuesta_banco = await BankService.send_transaction(data)
    return respuesta_banco
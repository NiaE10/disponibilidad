from fastapi import APIRouter
from app.api.v1.schemas.transaction_request import TransactionRequest
from app.api.v1.schemas.transaction_response import TransactionResponse
from app.services.bank_service import BankService

router = APIRouter()

@router.post("/", response_model=TransactionResponse)
async def create_transaction(request: TransactionRequest):
    data = {
        "NumeroTarjetaOrigen": request.numero_tarjeta_origen,
        "NumeroTarjetaDestino": request.numero_tarjeta_destino,
        "NombreCliente": request.nombre_cliente,
        "MesExp": request.mes_exp,
        "AnioExp": request.anio_exp,
        "Cvv": request.cvv,
        "Monto": request.monto,
    }

    respuesta_banco = await BankService.send_transaction(data)
    return respuesta_banco
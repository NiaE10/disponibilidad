from fastapi import APIRouter
from app.api.v1.schemas.venta_servicio_request import VentaServicioRequest

router = APIRouter()
@router.post("/" )
async def register_sale(request: VentaServicioRequest):
    data = {
    "id":request.id,
    "user_id": request.user_id,
    "store_id":request.store_id,
    "service_external_id": request.service_external_id,
    "service_name": request.service_name,
    "service_description":request.service_description,
    "apointment_date": request.apointment_date,
    "apointment_time": request.apointment_time,
    "duration_minutes": request.duration_minutes,
    "payment_status": request.payment_status,
    "payment_method": request.payment_method,
    "confirmation_code": request.confirmation_code,
    "created_at":request.created_at,
    "api_url":request.api_url,
    }
    return await VentaServicioRequest
   
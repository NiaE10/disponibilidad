from fastapi import APIRouter
from app.api.v1.schemas.venta_servicio_request import VentaServicioRequest
from app.services.ventas_servicio_service import VentasServicioService

router = APIRouter()
@router.post("/" )
async def register_sale(request: VentaServicioRequest):
    return await VentasServicioService.update_venta(request)
   
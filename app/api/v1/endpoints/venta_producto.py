from fastapi import APIRouter
from app.api.v1.schemas.venta_producto_request import VentaProductoRequest
from app.services.ventas_productos_service import VentasProductosService

router = APIRouter()

@router.post("/" )
async def register_sale(request: VentaProductoRequest):
    return await VentasProductosService.update_venta(request)
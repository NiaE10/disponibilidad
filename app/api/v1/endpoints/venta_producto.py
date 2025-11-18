from fastapi import APIRouter
from app.api.v1.schemas.venta_producto_request import VentaProductoRequest
from app.services.ventas_productos_service import VentasProductosService

router = APIRouter()

@router.post("/" )
async def register_sale(request: VentaProductoRequest):
    data = {
    "id": request.id,
    "order_id": request.order_id,
    "product_external_id": request.product_external_id,
    "product_name": request.product_name,
    "price": request.price,
    "quantity": request.quantity,
    "size": request.size,
    "color": request.color,
    "options": request.options,
    "created_at": request.created_at,
    "paymente_status":request.paymente_status,
    "api_url":request.api_url,
    }
    return await VentasProductosService
import httpx
from app.api.v1.schemas.venta_producto_request import VentaProductoRequest

class VentasProductosService:
    @staticmethod
    async def update_venta (request: VentaProductoRequest):
        async with httpx.AsyncClient() as client:
            response = await client.post(
                request.api_url,
                json=request.model_dump(),
                timeout=10
            )
        response_data = response.json()
        return response_data



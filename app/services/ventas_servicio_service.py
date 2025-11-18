import httpx
from app.api.v1.schemas.venta_servicio_request import VentaServicioRequest

class VentasServicioService:
    @staticmethod
    async def update_venta (request: VentaServicioRequest):
        async with httpx.AsyncClient() as client:
            response = await client.post(
                request.api_url,
                json=request.model_dump(),
                timeout=10
            )
        response_data = response.json()
        return response_data
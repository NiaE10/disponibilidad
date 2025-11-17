import httpx
from typing import List
from app.api.v1.schemas.catalogo_request import CatalogoRequest
from app.api.v1.schemas.catalogo_response import CatalogoResponse

class CatalogoService:
    @staticmethod
    async def fetch_catalago(request: CatalogoRequest) -> List[CatalogoResponse]:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                request.api_url,
                json=request.model_dump(),
                timeout=10
            )
        response_data = response.json()
        return [CatalogoResponse(**item) for item in response_data]
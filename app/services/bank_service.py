import httpx
from fastapi import HTTPException
from app.core.config import settings  # donde guardas BANK_API_URL

class BankService:

    @staticmethod
    async def send_transaction(data: dict):

        # 400 - Validación de negocio (opcional)
        if data["Monto"] <= 0:
            raise HTTPException(
                status_code=400,
                detail="El monto debe ser mayor a 0"
            )

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.post(
                    settings.BANK_API_URL,
                    json=data
                )

        except httpx.TimeoutException:
            raise HTTPException(
                status_code=504,
                detail="El servicio bancario tardó demasiado en responder"
            )

        except httpx.RequestError as e:
            raise HTTPException(
                status_code=502,
                detail=f"No se pudo contactar al servicio bancario: {str(e)}"
            )

        # Si el banco responde con error 4xx o 5xx
        if response.status_code != 200:
            raise HTTPException(
                status_code=502,
                detail=f"El banco devolvió un error {response.status_code}"
            )

        # Validar que el banco devolvió JSON válido
        try:
            return response.json()
        except ValueError:
            raise HTTPException(
                status_code=502,
                detail="El banco devolvió una respuesta inválida"
            )

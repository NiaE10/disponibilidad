import httpx
from app.core.config import settings

class BankService:

    @staticmethod
    async def send_transaction(data: dict):
        async with httpx.AsyncClient() as client:
            response = await client.post(
                settings.BANK_API_URL,
                json=data,
                timeout=10
            )

        return response.json()

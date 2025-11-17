from fastapi import APIRouter
from app.api.v1.schemas.catalogo_response import CatalogoResponse
from app.api.v1.schemas.catalogo_request import CatalogoRequest
from app.services.catalogo_service import CatalogoService
from typing import List

router = APIRouter()

@router.post("/", response_model=List[CatalogoResponse])
async def get_catalogo(request: CatalogoRequest):
    return await CatalogoService.fetch_catalago(request)
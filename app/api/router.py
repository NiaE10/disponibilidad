from fastapi import APIRouter
from app.api.v1.endpoints import transactions, catalogo

api_router = APIRouter()
api_router.include_router(transactions.router, prefix="/transactions", tags=["transactions"])
api_router.include_router(catalogo.router, prefix="/catalogo", tags=["catalogo"])
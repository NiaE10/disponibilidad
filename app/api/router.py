from fastapi import APIRouter
from app.api.v1.endpoints import transactions, catalogo, venta_producto, venta_servicio

api_router = APIRouter()
api_router.include_router(transactions.router, prefix="/transactions", tags=["transactions"])
api_router.include_router(catalogo.router, prefix="/catalogo", tags=["catalogo"])
api_router.include_router(venta_servicio, prefix="/venta_servicio", tags=["venta_servicio"])
api_router.include_router(venta_producto, prefix="/venta_producto", tags=["venta_producto"])
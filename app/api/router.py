from fastapi import APIRouter
from app.api.v1.endpoints import transactions, catalogo, venta_servicio, venta_producto

api_router = APIRouter()
api_router.include_router(transactions.router, prefix="/transactions", tags=["transactions"])
api_router.include_router(catalogo.router, prefix="/catalogo", tags=["catalogo"])
api_router.include_router(venta_servicio.router, prefix="/venta_servicio", tags=["venta_servicio"])
api_router.include_router(venta_producto.router, prefix="/venta_producto", tags=["venta_producto"])
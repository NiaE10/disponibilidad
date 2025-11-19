# ARCHIVO: app/api/availability/products/cafe/routes.py

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# --- MODELOS ---
class VerifDispCafeRequest(BaseModel):
    store_id: int
    product_external_quantity: int 

class VerifDispCafeResponse(BaseModel):
    id_producto: int
    stock: int

# --- ENDPOINT ---
@router.post("/VERIF_DISP", response_model=VerifDispCafeResponse)
def verificar_stock_cafe(datos: VerifDispCafeRequest):
    """
    Verifica disponibilidad de Café
    """
    return {
        "id_producto": 808,  # ID simulado para café
        "stock": 200         # Stock simulado
    }
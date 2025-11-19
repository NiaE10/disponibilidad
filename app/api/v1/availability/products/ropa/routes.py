# ARCHIVO: app/api/availability/products/ropa/routes.py

from fastapi import APIRouter
from pydantic import BaseModel

# Creamos el router (es como una sub-aplicación)
router = APIRouter()

# --- MODELOS DE DATOS ---
# Esto valida que quien use tu API envíe los datos correctos
class VerifDispRequest(BaseModel):
    store_id: int
    product_external_quantity: int 

class VerifDispResponse(BaseModel):
    id_producto: int
    stock: int

# --- ENDPOINT ---
@router.post("/VERIF_DISP", response_model=VerifDispResponse)
def verificar_stock_ropa(datos: VerifDispRequest):
    # Aquí simulamos la respuesta (Mock)
    return {
        "id_producto": 101, 
        "stock": 50         
    }
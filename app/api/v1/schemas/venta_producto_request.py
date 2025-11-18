from pydantic import BaseModel
from datetime import datetime

class VentaProductoRequest(BaseModel):
    id: int
    order_id: int
    product_external_id: int
    product_name: str
    price: float
    quantity: str
    size: str
    color: str
    options: str
    created_at: datetime
    paymente_status:str
    api_url:str
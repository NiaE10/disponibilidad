from pydantic import BaseModel
from datetime import datetime

class VentaServicioRequest(BaseModel):
    id:int
    user_id: int
    store_id:int
    service_external_id: int
    service_name: str
    service_description:str
    apointment_date: datetime
    apointment_time: float
    duration_minutes: float
    payment_status: str
    payment_method: str
    confirmation_code: float
    created_at:datetime
    api_url:str
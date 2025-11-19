# ARCHIVO: app/api/availability/services/spa/routes.py

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# --- MODELOS ---
class SolDispSpaRequest(BaseModel):
    store_id: int
    service_external_id: str
    appoinment_date: str
    appointment_time: str

class SolDispSpaResponse(BaseModel):
    servicio_id: int
    fecha_inicio: str
    fecha_fin: str
    duracion_minutos: int
    id_cita: int
    id_terapeuta: int # Cambiamos 'barbero' por 'terapeuta' para que tenga sentido

# --- ENDPOINT ---
@router.post("/SOL_DISP_FECHA", response_model=SolDispSpaResponse)
def agendar_cita_spa(datos: SolDispSpaRequest):
    
    fecha_inicio_mock = f"{datos.appoinment_date}T{datos.appointment_time}:00"
    
    # Simulamos que el SPA dura más (ej. 90 mins)
    hora_inicio = int(datos.appointment_time.split(':')[0])
    # Truco rápido para sumar hora (solo sirve para mock, no producción real)
    fecha_fin_mock = f"{datos.appoinment_date}T{hora_inicio + 1}:30:00" 

    return {
        "servicio_id": 777,
        "fecha_inicio": fecha_inicio_mock,
        "fecha_fin": fecha_fin_mock,
        "duracion_minutos": 90,
        "id_cita": 67890,
        "id_terapeuta": 12 # ID del especialista del spa
    }
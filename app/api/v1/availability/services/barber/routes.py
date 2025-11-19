# ARCHIVO: app/api/availability/services/barber/routes.py

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# --- 1. Datos de entrada (Request) ---
class SolDispFechaRequest(BaseModel):
    store_id: int
    service_external_id: str
    appoinment_date: str  # Ejemplo: "2023-11-20"
    appointment_time: str # Ejemplo: "10:00"

# --- 2. Datos de salida (Response) ---
class SolDispFechaResponse(BaseModel):
    servicio_id: int
    fecha_inicio: str
    fecha_fin: str
    duracion_minutos: int
    id_cita: int
    id_barbero: int

# --- 3. Endpoint ---
@router.post("/SOL_DISP_FECHA", response_model=SolDispFechaResponse)
def agendar_cita_barberia(datos: SolDispFechaRequest):
    """
    Simula la creación de una cita y calcula la hora de fin.
    """
    # Construimos la fecha completa simulada
    fecha_inicio_mock = f"{datos.appoinment_date}T{datos.appointment_time}:00"
    
    # Simulamos que la cita dura 45 minutos.
    # (Nota: En un caso real usaríamos librerías de fecha como 'datetime', 
    # pero para este mock concatenamos strings simple).
    hora_simple = int(datos.appointment_time.split(':')[0]) # Sacamos la hora
    fecha_fin_mock = f"{datos.appoinment_date}T{hora_simple + 1}:00:00" 

    return {
        "servicio_id": 999,
        "fecha_inicio": fecha_inicio_mock,
        "fecha_fin": fecha_fin_mock,
        "duracion_minutos": 60,
        "id_cita": 12345,
        "id_barbero": 55
    }
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.router import api_router
# Importamos el router de ropa usando la ruta de carpetas
from app.api.v1.availability.products.ropa.routes import router as ropa_router
#Importamos el router de barbería
from app.api.v1.availability.services.barber.routes import router as barber_router
#Importamos el router de cafe
from app.api.v1.availability.products.cafe.routes import router as cafe_router
#Importamos el router de spa
from app.api.v1.availability.services.spa.routes import router as spa_router

app = FastAPI(
    title="Nexus API",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rutas
app.include_router(api_router)
# Rutas de Productos
app.include_router(ropa_router, prefix="/api/products/ropa", tags=["Productos - Ropa"])
app.include_router(cafe_router, prefix="/api/products/cafe", tags=["Productos - Café"])
# Rutas de Servicios
app.include_router(barber_router, prefix="/api/services/barber", tags=["Servicios - Barbería"])
app.include_router(spa_router, prefix="/api/services/spa", tags=["Servicios - Spa"])

@app.get("/")
async def root():
    return {"message": "Welcome to the Nexus API"}
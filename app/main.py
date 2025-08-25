from fastapi import FastAPI, HTTPException
import uvicorn
import logging
from app.core.config import settings
from app.core.database import engine, Base
from app.infrastructure.api.routes import orders_routes as orders
from app.infrastructure.api.routes import reports_routes as reports

# Configuración de logging para la aplicacion
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_app() -> FastAPI:
    """
    Factory function para crear y configurar la aplicación FastAPI.
    
    Returns:
        FastAPI: Instancia de la aplicación configurada
    """
    try:
        # Crear instancia de FastAPI con configuración básica
        app = FastAPI(
            title=settings.PROJECT_NAME,
            version=settings.VERSION,
            openapi_url=f"{settings.API_V1_STR}/openapi.json",
            docs_url="/docs",
            redoc_url="/redoc"
        )
        
        logger.info("Aplicación FastAPI creada")
        
        # Crear tablas en la base de datos si no existen
        try:
            Base.metadata.create_all(bind=engine)
            logger.info("Tablas de la base de datos creadas")
        except Exception as db_error:
            logger.error(f"Error al crear tablas de la base de datos: {db_error}")
            raise HTTPException(
                status_code=500, 
                detail="Error interno al inicializar la base de datos"
            )
        
        # Incluir routers con prefijo y tags para organización
        app.include_router(orders.router, prefix=settings.API_V1_STR, tags=["orders"])
        app.include_router(reports.router, prefix=settings.API_V1_STR, tags=["reports"])
        
        logger.info("Routers incluidos correctamente")
        
        return app
        
    except Exception as app_error:
        logger.critical(f"Error crítico al crear la aplicación: {app_error}")
        raise RuntimeError(f"No se pudo inicializar la aplicación: {app_error}")

# Crear instancia de la aplicación
app = create_app()

if __name__ == "__main__":
    """
    Punto de entrada principal para ejecutar la aplicación localmente.
    """
    try:
        logger.info("Iniciando servidor Uvicorn...")
        uvicorn.run(app, host="127.0.0.1", port=8000)
    except Exception as run_error:
        logger.error(f"Error al ejecutar el servidor: {run_error}")
        raise
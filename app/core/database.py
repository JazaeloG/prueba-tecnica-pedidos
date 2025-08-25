from fastapi import HTTPException
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import SQLAlchemyError
from app.core.config import settings
import logging

# Configuración de logging para la base de datos
logger = logging.getLogger(__name__)

def create_database_engine():
    """
    Crea y retorna el engine de la conexión a la base de datos.
    
    Returns:
        Engine: Motor de conexión a la base de datos
        
    Raises:
        RuntimeError: Si no se puede conectar a la base de datos
    """
    try:
        engine = create_engine(
            settings.DATABASE_URL,
            connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
        )
        logger.info("Engine de base de datos creado")
        return engine
    except Exception as error:
        logger.error(f"Error al crear el engine de base de datos: {error}")
        raise RuntimeError(f"No se pudo conectar a la base de datos: {error}")

# Crear engine de base de datos
engine = create_database_engine()

# Configurar sessionmaker para manejar sesiones de base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para modelos declarativos
Base = declarative_base()

def get_db():
    """
    Dependency function para obtener una sesión de base de datos.
    
    Yields:
        Session: Sesión de base de datos
        
    Raises:
        HTTPException: Si no se puede establecer conexión con la base de datos
    """
    db = SessionLocal()
    try:
        logger.debug("Sesión de base de datos abierta")
        yield db
    except SQLAlchemyError as error:
        logger.error(f"Error en la sesión de base de datos: {error}")
        raise HTTPException(
            status_code=500, 
            detail="Error de conexión con la base de datos"
        )
    finally:
        logger.debug("Cerrando sesión de base de datos")
        db.close()
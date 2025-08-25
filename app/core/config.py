from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    Configuraciones de la aplicación.

    Attributes:
        PROJECT_NAME (str): Nombre del proyecto
        VERSION (str): Versión de la API
        API_V1_STR (str): Prefijo para las rutas de la API
        DATABASE_URL (str): URL de conexión a la base de datos
    """
    PROJECT_NAME: str = "Order Management API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    DATABASE_URL: str = "sqlite:///./orders.db"
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql+asyncpg://user:postgres@localhost:5432/currency"
    
settings = Settings()
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./virtualmagazine.db"
    check_interval_minutes: int = 60

settings = Settings()
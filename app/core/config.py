
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Use a colon (:), not an equals sign (=)
    DATABASE_URL: str
    
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = Settings()
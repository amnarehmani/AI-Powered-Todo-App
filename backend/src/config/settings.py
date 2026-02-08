from pydantic import BaseSettings


class Settings(BaseSettings):
    # Database settings
    database_url: str = "postgresql+asyncpg://username:password@host/dbname"
    db_echo: bool = False  # Set to True to see SQL queries in logs

    # JWT settings
    secret_key: str = "replace-with-secure-secret"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Server settings
    server_host: str = "127.0.0.1"
    server_port: int = 8000
    environment: str = "development"
    log_level: str = "info"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Create an instance of settings
settings = Settings()
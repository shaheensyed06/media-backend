
from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict  # pydantic v2 compatible

class Settings(BaseSettings):
    APP_NAME: str = "Media Platform API"
    DATABASE_URL: str
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    SIGNING_SECRET: str
    ADMIN_SETUP_TOKEN: str | None = None

    MEDIA_ROOT: str = "./uploads/media"
    RESUME_ROOT: str = "./uploads/resumes"
    BASE_URL: str = "http://127.0.0.1:8000"
    CORS_ORIGINS: str = "*"
    DEBUG: bool = True

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()

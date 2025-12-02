# pylint: disable=missing-module-docstring

from pydantic_settings import BaseSettings, SettingsConfigDict


# pylint: disable=missing-module-docstring
class Settings(BaseSettings):
    """Application configuration settings.
    Args:
        BaseSettings (_type_): _description_
    """
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8")

    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    DEBUG: bool = True


settings = Settings()

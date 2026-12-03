from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="AGENDA_NEXT_")

    mongodb_uri: SecretStr = SecretStr("mongodb://127.0.0.1:27019")
    mongodb_database: str = "agenda_next_dev"
    mongodb_timeout_ms: int = Field(default=1500, ge=100, le=30000)

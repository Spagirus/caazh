from pydantic import HttpUrl, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    base_url: str
    platform_url: HttpUrl
    x_api_key: SecretStr
    timeout_seconds: float
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

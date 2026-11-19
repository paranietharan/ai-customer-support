from pydantic_settings import BaseSettings, SettingsConfigDict


class GmailSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    google_client_id: str
    google_client_secret: str
    google_refresh_token: str

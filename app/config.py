import re

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """As variáveis do `.env` (ver `.env.example`)."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    environment: str = "development"
    log_level: str = "INFO"
    log_json: bool = False
    secret_key: str = ""

    database_url: str = ""
    base_url: str = "http://localhost:8000"

    @field_validator("database_url")
    @classmethod
    def _driver_assincrono(cls, url: str) -> str:
        """O Render entrega `postgresql://`; o SQLAlchemy assíncrono precisa do asyncpg."""
        return re.sub(r"^postgres(ql)?://", "postgresql+asyncpg://", url)

    whatsapp_token: str = ""
    whatsapp_phone_number_id: str = ""
    whatsapp_verify_token: str = ""
    whatsapp_app_secret: str = ""
    whatsapp_waba_id: str = ""
    sofia_antiga_webhook_url: str = ""

    openai_api_key: str = ""
    openai_model: str = ""
    openai_reasoning_effort: str = ""
    openai_audio_model: str = ""

    hamilton_api_url: str = ""
    hamilton_username: str = ""
    hamilton_password: str = ""

    painel_user: str = ""
    painel_password: str = ""

    debounce_segundos: float = 5
    simular_digitacao: bool = True
    transcrever_audio: bool = True

    push_notificacoes_ativas: bool = False
    push_vapid_publica: str = ""
    push_vapid_privada: str = ""
    push_vapid_contato: str = ""


config = Config()
settings = config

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

    whatsapp_token: str = ""
    whatsapp_phone_number_id: str = ""
    whatsapp_verify_token: str = ""
    whatsapp_app_secret: str = ""
    whatsapp_waba_id: str = ""

    openai_api_key: str = ""
    openai_model: str = ""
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

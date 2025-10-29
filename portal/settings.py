from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='thrash/.env', env_file_encoding='utf8'
    )
    
    REDIS_URL: str
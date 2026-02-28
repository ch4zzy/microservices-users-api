from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str
    DEBUG: bool
    ALGORITHM: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str

    ACCESS_TOKEN_EXPIRE_HOURS: int = 12
    ELASTIC_URL: str = "http://elasticsearch:9200"
    SERVICE_NAME: str = "user-api"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()  # noqa

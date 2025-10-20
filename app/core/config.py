from pydantic_settings import BaseSettings
from decouple import config
class Settings(BaseSettings):
    SECRET_KEY: str = config("SECRET_KEY")
    ALGORITHM: str = config("ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = config("ACCESS_TOKEN_EXPIRE_MINUTES")

    DB_URL: str = config("DB_URL")
    DB_URL_SYNC: str = config("DB_URL_SYNC")
    POOL_SIZE: int = int(config("POOL_SIZE"))
    MAX_OVERFLOW: int = int(config("MAX_OVERFLOW"))
    POOL_TIMEOUT: int = int(config("POOL_TIMEOUT"))
    POOL_RECYCLE: int = int(config("POOL_RECYCLE"))

    SEMAPHORE_SIZE: int = int(config("SEMAPHORE_SIZE"))

settings = Settings()
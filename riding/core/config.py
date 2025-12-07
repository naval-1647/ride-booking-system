from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_PHONE_NUMBER: str

    MONGO_URI: str = "mongodb://localhost:27017"

    class Config:
        env_file = ".env"  # ← this tells Pydantic to read the .env file

settings = Settings()


import os
from cryptography.fernet import Fernet

FERNET_KEY = b"Cw7AZI-St3amarl9QgstZKJjaW5afZh6dRb7eUU52Rg="  # permanent key
fernet = Fernet(FERNET_KEY)

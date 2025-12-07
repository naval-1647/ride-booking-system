import os
from cryptography.fernet import Fernet
from dotenv import load_dotenv


load_dotenv()
key = os.getenv("FERNET_KEY").encode()  # use your permanent key
f = Fernet(key)

def encrypt(text: str) -> str:
    return f.encrypt(text.encode()).decode()

def decrypt(token: str) -> str:
    return f.decrypt(token.encode()).decode()

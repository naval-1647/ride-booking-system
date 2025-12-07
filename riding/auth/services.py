import random
from twilio.rest import Client
from riding.core.config import settings


from riding.core.config import  fernet
from riding.core.database import db




def generate_otp():
    """Generate 4-digit OTP"""
    return str(random.randint(1000, 9999))

def send_otp_via_sms(phone: str, otp: str):
    """Send OTP using Twilio"""
    try:
        client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=f"Your Ridee OTP is {otp}",
            from_=settings.TWILIO_PHONE_NUMBER,
            to=phone
        )
        return message.sid
    except Exception as e:
        print("Error sending OTP:", e)
        return None
    
    
# -------------------------------
# 🔐 Phone Encryption / Decryption
# -------------------------------

def save_phone(user_id: str, phone: str):
    """Encrypt and save phone number in DB"""
    encrypted = fernet.encrypt(phone.encode()).decode()
    db["users"].update_one(
        {"_id": user_id},
        {"$set": {"phone": encrypted}}
    )


def get_phone(user: dict) -> str:
    """Decrypt phone when reading from DB"""
    try:
        return fernet.decrypt(user["phone"].encode()).decode()
    except Exception:
        return None

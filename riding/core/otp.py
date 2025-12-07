import random
from twilio.rest import Client
import os

# Do not provide secret defaults here; read from environment variables.
TWILIO_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")

# Initialize Twilio client only if credentials are present
client = None
if TWILIO_SID and TWILIO_AUTH_TOKEN:
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

def generate_otp(length: int = 4) -> str:
    """Generate a numeric OTP of given length."""
    return str(random.randint(10**(length-1), 10**length - 1))

def send_otp_sms(phone_number: str, otp: str) -> str:
    """Send OTP via Twilio SMS. Returns message SID if successful."""
    try:
        if not client:
            raise RuntimeError("Twilio client not configured")
        message = client.messages.create(
            body=f"Your OTP is {otp}",
            from_=TWILIO_PHONE_NUMBER,
            to=phone_number
        )
        print(f"Twilio SMS sent. SID: {message.sid}")  # Debug print
        return message.sid
    except Exception as e:
        print(f"Twilio Error: {e}")
        raise

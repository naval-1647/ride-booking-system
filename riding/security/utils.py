import os
import random
from datetime import datetime, timedelta
from twilio.rest import Client

OTP_TTL_MINUTES = 10

# Do not hardcode secrets. Read from environment variables at runtime.
SOS_ALERT_NUMBERS = ["+917461811903"]

def generate_otp(n=4):
    return ''.join(random.choices("0123456789", k=n))

def send_sms(to, body):
    """Send an SMS using Twilio credentials from environment variables."""
    sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth = os.getenv("TWILIO_AUTH_TOKEN")
    from_number = os.getenv("TWILIO_PHONE_NUMBER")
    if not sid or not auth or not from_number:
        raise RuntimeError("Twilio credentials are not set in environment variables")
    client = Client(sid, auth)
    client.messages.create(to=to, from_=from_number, body=body)

def send_sos_alert(ride_id, user_id, lat=None, lon=None, note=""):
    location_text = f" at {lat},{lon}" if lat and lon else ""
    message = f"SOS ALERT! Ride {ride_id} by user {user_id}{location_text}. {note}"
    for num in SOS_ALERT_NUMBERS:
        send_sms(num, message)

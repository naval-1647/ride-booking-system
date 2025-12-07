from twilio.rest import Client
from twilio.base.exceptions import TwilioRestException
import os

# Use environment variables only; do not include secret defaults
TWILIO_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE = os.getenv("TWILIO_PHONE")

client = None
if TWILIO_SID and TWILIO_AUTH_TOKEN:
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

def normalize_phone(number: str) -> str:
    """Ensure phone number is in E.164 format (+91 for India if missing)."""
    number = str(number).strip()
    if not number.startswith("+"):
        number = "+91" + number
    return number

def send_sms(to_number: str, message: str, debug: bool = True):
    """Send SMS via Twilio"""
    try:
        if not client:
            raise RuntimeError("Twilio client not configured")
        to_number = normalize_phone(to_number)

        msg = client.messages.create(
            body=message,
            from_=TWILIO_PHONE,
            to=to_number
        )

        if debug:
            print("✅ SMS request sent")
            print(f"   ➤ SID: {msg.sid}")
            print(f"   ➤ To: {msg.to}")
            print(f"   ➤ Status: {msg.status}")

        return {"success": True, "sid": msg.sid, "status": msg.status, "to": msg.to}

    except TwilioRestException as e:
        print("❌ Twilio REST error:", e.msg)
        return {"success": False, "error": str(e)}

    except Exception as e:
        print("❌ Unexpected error:", str(e))
        return {"success": False, "error": str(e)}

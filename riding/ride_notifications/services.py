from twilio.rest import Client
import os
from .schemas import DriverAssignedNotification, RideStatusNotification

# Use environment variables only — do not provide secret defaults here.
TWILIO_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE = os.getenv("TWILIO_PHONE")

if not TWILIO_SID or not TWILIO_AUTH_TOKEN or not TWILIO_PHONE:
    client = None
else:
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

def notify_driver_assigned(notification: DriverAssignedNotification):
    try:
        message = f"🚖 Driver {notification.driver_name} assigned. ETA: {notification.eta} mins."
        if not client:
            return False, "Twilio client not configured"
        client.messages.create(
            body=message,
            from_=TWILIO_PHONE,
            to=notification.rider_phone
        )
        return True, None
    except Exception as e:
        return False, str(e)



def notify_ride_status(notification):
    try:
        message = f"📢 Your ride status is now: {notification.status}"
        if not client:
            return False, "Twilio client not configured"
        client.messages.create(
            body=message,
            from_=TWILIO_PHONE,
            to=notification.rider_phone
        )
        return True, None
    except Exception as e:
        return False, str(e)

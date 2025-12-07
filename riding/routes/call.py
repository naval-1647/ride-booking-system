from fastapi import APIRouter
from pydantic import BaseModel
from twilio.rest import Client
import uuid  # import uuid for unique session names
import os

# Read credentials from environment variables; do not hardcode.
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")

router = APIRouter()


class CallRequest(BaseModel):
    rider_number: str
    driver_number: str


@router.post("/create-masked-call")
def create_masked_call(request: CallRequest):
    if not TWILIO_ACCOUNT_SID or not TWILIO_AUTH_TOKEN:
        raise RuntimeError("Twilio credentials are not configured in environment variables")

    client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
    proxy_service_sid = os.getenv("TWILIO_PROXY_SERVICE_SID")
    if not proxy_service_sid:
        raise RuntimeError("Twilio Proxy Service SID not configured")

    rider_number = request.rider_number
    driver_number = request.driver_number

    # 1️⃣ Check existing sessions first
    existing_sessions = client.proxy.services(proxy_service_sid).sessions.list()
    session_sid = None
    for s in existing_sessions:
        participants = client.proxy.services(proxy_service_sid).sessions(s.sid).participants.list()
        participant_numbers = [p.identifier for p in participants]
        if rider_number in participant_numbers and driver_number in participant_numbers:
            session_sid = s.sid
            break

    # 2️⃣ If no existing session, create a new one
    if not session_sid:
        unique_name = f"ride_session_{uuid.uuid4()}"
        session = client.proxy.services(proxy_service_sid).sessions.create(unique_name=unique_name)
        session_sid = session.sid

    # 3️⃣ Add participants if they don't exist yet
    participants = client.proxy.services(proxy_service_sid).sessions(session_sid).participants.list()
    existing_numbers = [p.identifier for p in participants]

    if rider_number not in existing_numbers:
        client.proxy.services(proxy_service_sid).sessions(session_sid).participants.create(identifier=rider_number)
    if driver_number not in existing_numbers:
        client.proxy.services(proxy_service_sid).sessions(session_sid).participants.create(identifier=driver_number)

    return {
        "message": "Participants added successfully",
        "session_sid": session_sid
    }

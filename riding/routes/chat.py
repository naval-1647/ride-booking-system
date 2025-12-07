from fastapi import APIRouter
from utils.twilio_client import client



router = APIRouter()

@router.post("/create-chat")
def create_chat(rider_id: str, driver_id: str):
    conversation = client.conversations.conversations.create(friendly_name=f"ride_{rider_id}_{driver_id}")
    client.conversations.conversations(conversation.sid).participants.create(identity=rider_id)
    client.conversations.conversations(conversation.sid).participants.create(identity=driver_id)
    
    return {"message": "Chat created", "conversation_sid": conversation.sid}

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Dict
from riding.core.otp import generate_otp, send_otp_sms
from riding.auth.security import create_access_token

# In-memory OTP storage
otp_storage: Dict[str, str] = {}

# In-memory fake users storage (replace with DB later)
users = {}

router = APIRouter(tags=["Auth"])

# Pydantic models for request bodies
class OTPRequest(BaseModel):
    phone_number: str
    user_type: str  # "rider" or "driver"

class OTPVerifyRequest(BaseModel):
    phone_number: str
    otp: str
    user_type: str

# Send OTP
@router.post("/send-otp")
def send_otp(data: OTPRequest):
    otp = generate_otp()
    otp_storage[data.phone_number] = otp

    try:
        send_otp_sms(data.phone_number, otp)
    except Exception as e:
        print("Twilio Error:", e)
        return {"status": "error", "message": "Failed to send OTP"}

    print(f"DEBUG: OTP for {data.phone_number} is {otp}")  # for testing
    return {"status": "success", "message": f"OTP sent to {data.phone_number}"}

# Verify OTP and generate JWT
@router.post("/verify-otp")
def verify_otp(data: OTPVerifyRequest):
    if otp_storage.get(data.phone_number) != data.otp:
        raise HTTPException(status_code=400, detail="Invalid OTP")
    
    # Create user if not exists
    if data.phone_number not in users:
        users[data.phone_number] = {
            "phone": data.phone_number,
            "user_type": data.user_type,
            "id": len(users) + 1
        }

    token = create_access_token({
        "user_id": users[data.phone_number]["id"],
        "user_type": data.user_type
    })

    # Optionally delete OTP after verification
    otp_storage.pop(data.phone_number, None)

    return {"status": "success", "access_token": token, "token_type": "Bearer"}

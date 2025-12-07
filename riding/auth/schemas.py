from pydantic import BaseModel

class RegisterRequest(BaseModel):
    phone: str
    user_type: str  # "rider" or "driver"

class OTPVerifyRequest(BaseModel):
    phone: str
    user_type: str
    otp: str

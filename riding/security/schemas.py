from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class OTPRequest(BaseModel):
    ride_id: int
    phone: str

class OTPVerify(BaseModel):
    ride_id: int
    code: str

class OTPResponse(BaseModel):
    detail: str
    expires_at: datetime

class SOSRequest(BaseModel):
    ride_id: int
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    note: Optional[str] = ""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class LocationUpdate(BaseModel):
    latitude: float
    longitude: float
    eta_minutes: Optional[int] = None

class TrackingResponse(BaseModel):
    driver: str
    latitude: float
    longitude: float
    eta_minutes: Optional[int]
    last_updated: datetime

class SOSRequest(BaseModel):
    message: Optional[str] = "🚨 Emergency SOS Alert!"

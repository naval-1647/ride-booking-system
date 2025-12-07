from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class Location(BaseModel):
    lat: float
    lon: float

class RideResponse(BaseModel):
    ride_id: int
    rider_id: int
    status: str
    fare: float
    driver_id: int = 0
    pickup: Optional[Location] = None
    drop: Optional[Location] = None
    date: datetime
    #date: Optional[str] = None

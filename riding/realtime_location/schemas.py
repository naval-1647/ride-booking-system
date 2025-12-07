# riding/realtime_location/schemas.py
from typing import Optional, Literal, List
from pydantic import BaseModel, Field
from datetime import datetime

Role = Literal["rider", "driver"]

class LocationPoint(BaseModel):
    user_id: int
    role: Role
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    #accuracy: Optional[float] = None      # meters
    speed: Optional[float] = None         # m/s
    bearing: Optional[float] = None       # degrees
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class UpsertLocation(BaseModel):
    user_id: int
    role: Role
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    #accuracy: Optional[float] = None
    speed: Optional[float] = None
    bearing: Optional[float] = None

class LocationResponse(LocationPoint):
    id: str

    class Config:
        from_attributes = True

class LocationHistoryResponse(BaseModel):
    user_id: int
    role: Role
    points: List[LocationPoint]

from pydantic import BaseModel, Field
from typing import Optional, List, Dict

# --------------------------
# Driver profile request
# --------------------------
class DriverProfileRequest(BaseModel):
    phone: str = Field(..., description="Driver's phone number")
    name: str = Field(..., description="Driver's name")
    gender: Optional[str] = Field(None, description="Driver's gender")
    vehicle_number: str = Field(..., description="Vehicle number")
    vehicle_model: str = Field(..., description="Vehicle model")
    vehicle_type: str = Field(..., description="Vehicle type")


# --------------------------
# Ride action request (accept/reject)
# --------------------------
class RideActionRequest(BaseModel):
    action: str = Field(..., description="Action to perform on ride: accept or reject")


# --------------------------
# Location schema
# --------------------------
class Location(BaseModel):
    lat: float
    lon: float


# --------------------------
# Ride response schema
# --------------------------
from pydantic import BaseModel

class Location(BaseModel):
    lat: float
    lon: float

class RideResponse(BaseModel):
    id: str                   # map from MongoDB _id
    ride_id: int
    rider_id: int
    driver_id: int
    pickup: Location
    drop: Location
    fare: float
    ride_type: str
    status: str
    payment_status: str

    class Config:
        orm_mode = True


# --------------------------
# Driver earnings response
# --------------------------
class DriverEarningsResponse(BaseModel):
    total_earnings: float

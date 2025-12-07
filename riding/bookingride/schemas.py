from pydantic import BaseModel
from typing import Optional


class RideBookingCreate(BaseModel):
    rider_id: int
    
    pickup_lat: float
    pickup_lng: float
    drop_lat: float
    drop_lng: float
    ride_type: str  # solo or carpool
    payment_method: Optional[str] = "cash"


class RideBookingUpdate(BaseModel):
    fare_estimate: Optional[float]
    driver_id: Optional[int]
    status: Optional[str]
    payment_method: Optional[str] = None 


class RideBookingResponse(BaseModel):
    id: str
    rider_id: int
    pickup_lat: float
    pickup_lng: float
    drop_lat: float
    drop_lng: float
    fare_estimate: float
    ride_type: str
    driver_id: Optional[int]
    status: str
    payment_method: str

    class Config:
        from_attributes = True

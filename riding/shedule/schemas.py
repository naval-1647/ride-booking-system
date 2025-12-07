from pydantic import BaseModel
from datetime import datetime

class ScheduleRideRequest(BaseModel):
    rider_id: int
    pickup_lat: float
    pickup_lon: float
    drop_lat: float
    drop_lon: float
    ride_type: str       
    scheduled_time: datetime  

class ScheduleRideResponse(BaseModel):
    schedule_id: int
    rider_id: int
    pickup_lat: float
    pickup_lon: float
    drop_lat: float
    drop_lon: float
    ride_type: str
    scheduled_time: datetime
    status: str

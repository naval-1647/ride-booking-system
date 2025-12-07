from pydantic import BaseModel

class LocationRequest(BaseModel):
    user_id: int           # rider_id or driver_id
    lat: float
    lon: float
    user_type: str         # "rider" or "driver"

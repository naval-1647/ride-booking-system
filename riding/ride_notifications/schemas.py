from pydantic import BaseModel

class DriverAssignedNotification(BaseModel):
    rider_phone: str
    driver_name: str
    eta: int   


class RideStatusNotification(BaseModel):
    rider_phone: str
    status: str

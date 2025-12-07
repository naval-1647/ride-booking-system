# admin_panel/schemas.py
from datetime import datetime
from pydantic import BaseModel, Field
from typing import List, Optional



# ---------------- Users ----------------
class UserBase(BaseModel):
    name: str
    email: str
    phone: str
    is_driver: Optional[bool] = False
    is_active: Optional[bool] = True

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    id: str
    class Config:
        from_attributes = True  # for Pydantic v2


#----------------Driver---------------------

class DriverBase(BaseModel):
    name: str
    phone: str
    vehicle_number: str
    vehicle_model: str
    vehicle_type: str
    status: str  # active, inactive, banned

class DriverResponse(DriverBase):
    id: str

    class Config:
        from_attributes = True


# ---------------- KYC ----------------
class KYCBase(BaseModel):
    user_id: str
    document_type: str
    document_url: str
    is_verified: Optional[bool] = False

class KYCResponse(KYCBase):
    id: str
    class Config:
        from_attributes = True

# ---------------- Payments ----------------
class PaymentItem(BaseModel):
    rider_id: int
    amount: float

class PaymentResponse(BaseModel):
    id: str = Field(..., alias="_id")
    ride_id: str
    payment_method: Optional[str] = None
    payments: Optional[List[PaymentItem]] = []
    status: str
    created_at: Optional[datetime] = None
    payment_id: Optional[str] = None
    user_id: Optional[str] = None
    amount: Optional[float] = None

    class Config:
        allow_population_by_field_name = True

# ---------------- Complaints ----------------
class ComplaintBase(BaseModel):
    user_id: str
    complaint_text: str
    is_resolved: Optional[bool] = False

class ComplaintResponse(ComplaintBase):
    id: str
    class Config:
        from_attributes = True


#-----------RideReports-------------------
class Location(BaseModel):
    lat: float
    lon: float


class RideReportResponse(BaseModel):
    id: str = Field(..., alias="_id")        # maps MongoDB _id to id
    ride_id: int
    rider_id: int
    driver_id: Optional[int] = None          # make optional if missing
    pickup: dict
    drop: dict
    fare: float
    ride_type: Optional[str] = None
    status: str
    payment_status: Optional[str] = None
    date: Optional[datetime] = None          # allow None if missing

    class Config:
        allow_population_by_field_name = True

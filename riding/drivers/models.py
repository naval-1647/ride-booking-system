from pydantic import BaseModel, Field
from typing import Optional

class Driver(BaseModel):
    id: Optional[int] = None  # Driver ID
    phone: str = Field(..., description="Phone number")
    name: Optional[str] = Field(None, description="Driver name")
    otp: Optional[str] = Field(None, description="OTP for verification")
    is_verified: bool = Field(False, description="Verification status")
    total_earnings: float = Field(0.0, description="Total earnings of driver")
    
    class Config:
        orm_mode = True  # allows compatibility with SQLAlchemy models

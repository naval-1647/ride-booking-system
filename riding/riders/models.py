from pydantic import BaseModel, Field

class Rider(BaseModel):
    phone: str = Field(..., description="Phone number")
    name: str | None = None
    otp: str | None = None
    is_verified: bool = False

from pydantic import BaseModel
from typing import Optional

class RiderProfileRequest(BaseModel):
    phone: str
    name: str
    gender: Optional[str] = None

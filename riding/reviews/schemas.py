from pydantic import BaseModel, Field
from typing import Optional

class ReviewBase(BaseModel):
    ride_id: str
    user_id: str  # reviewer
    driver_id: str  # reviewee
    rating: float = Field(..., ge=1, le=5)  # rating 1-5
    feedback: Optional[str] = None

class ReviewCreate(ReviewBase):
    pass

class ReviewUpdate(BaseModel):
    rating: Optional[float] = Field(None, ge=1, le=5)
    feedback: Optional[str] = None

class ReviewOut(ReviewBase):
    id: str

    class Config:
        orm_mode = True  # allows reading from dict/objects like MongoDB result

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# ---------- Fare Model ----------
class FareEstimate(BaseModel):
    ride_id: str
    distance_km: float
    base_fare: float
    per_km_rate: float
    total_fare: float
    passengers: int = 1                     # Number of passengers (for carpool)
    fare_per_person: Optional[float] = None # Fare per passenger (for carpool)

# ---------- Payment Model ----------
class Payment(BaseModel):
    payment_id: str
    ride_id: str
    user_id: str
    amount: float
    method: str  # cash, wallet, upi, card, split
    status: str = "pending"  # pending, completed, failed
    created_at: datetime = Field(default_factory=datetime.utcnow)

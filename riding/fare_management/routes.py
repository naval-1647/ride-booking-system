from fastapi import APIRouter, HTTPException
from typing import List
from .crud import (
    create_fare,
    create_payment,
    create_split_payments,
    get_all_fares,
    get_all_payments,
    update_payment_status
)
from pydantic import BaseModel

router = APIRouter(tags=["Fare & Payment"])

# ---------- Schemas ----------
class FareRequest(BaseModel):
    ride_id: str
    distance_km: float
    base_fare: float
    per_km_rate: float
    passengers: int = 1  # default 1 for solo rides

class PaymentRequest(BaseModel):
    ride_id: str
    user_id: str
    amount: float
    method: str

class SplitPaymentRequest(BaseModel):
    ride_id: str
    user_ids: List[str]
    total_fare: float

# ---------- Routes ----------

# Estimate fare (dynamic + split)
@router.post("/estimate")
async def estimate_fare(fare_req: FareRequest):
    fare = await create_fare(**fare_req.dict())
    return {"fare_estimate": fare}

# Create single payment
@router.post("/payment")
async def make_payment(payment_req: PaymentRequest):
    payment = await create_payment(**payment_req.dict())
    return {"payment": payment}

# Create split payments for carpool
@router.post("/payment/split")
async def make_split_payment(split_req: SplitPaymentRequest):
    payments = await create_split_payments(
        ride_id=split_req.ride_id,
        user_ids=split_req.user_ids,
        total_fare=split_req.total_fare
    )
    return {"payments": payments}

# Get all fares
@router.get("/fares")
async def list_fares():
    fares = await get_all_fares()
    return {"fares": fares}

# Get all payments
@router.get("/payments")
async def list_payments():
    payments = await get_all_payments()
    return {"payments": payments}

class PaymentStatusUpdate(BaseModel):
    status: str

@router.put("/payment/{payment_id}")
async def update_payment(payment_id: str, payload: PaymentStatusUpdate):
    modified_count = await update_payment_status(payment_id, payload.status)
    if modified_count == 0:
        raise HTTPException(status_code=404, detail="Payment not found")
    return {"message": f"Payment status updated to {payload.status}"}
# admin_panel/routes.py
from fastapi import APIRouter, HTTPException
from bson import ObjectId
from . import crud, schemas

from typing import List
from ..database import payments_collection
from .schemas import PaymentResponse



router = APIRouter(tags=["Admin Panel"])


# ---------------- Users ----------------
@router.post("/users", response_model=schemas.UserResponse)
async def create_user(user: schemas.UserCreate):
    return await crud.create_user(user.dict())

@router.get("/users", response_model=List[schemas.UserResponse])
async def list_users():
    return await crud.get_users()

@router.put("/users/{user_id}", response_model=schemas.UserResponse)
async def update_user(user_id: str, user: schemas.UserCreate):
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID")
    updated_user = await crud.update_user(user_id, user.dict())
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user

@router.delete("/users/{user_id}")
async def delete_user(user_id: str):
    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid user ID")
    return await crud.delete_user(user_id)



# ---------------- Drivers ----------------



@router.post("/drivers")
async def create_driver(driver: dict):
    return await crud.create_driver(driver)

@router.get("/drivers")
async def list_drivers():
    return await crud.get_all_drivers()

@router.get("/drivers/{driver_id}")
async def get_driver(driver_id: str):
    return await crud.get_driver(driver_id)

@router.put("/drivers/{driver_id}")
async def update_driver(driver_id: str, driver: dict):
    return await crud.update_driver(driver_id, driver)

@router.delete("/drivers/{driver_id}")
async def delete_driver(driver_id: str):
    return await crud.delete_driver(driver_id)


# ---------------- KYC ----------------
@router.post("/kyc", response_model=schemas.KYCResponse)
async def create_kyc(kyc: schemas.KYCBase):
    created_kyc = await crud.create_kyc(kyc.dict())
    return created_kyc

@router.get("/kyc", response_model=list[schemas.KYCResponse])
async def list_kyc():
    return await crud.get_all_kyc()

@router.put("/kyc/{kyc_id}", response_model=schemas.KYCResponse)
async def update_kyc(kyc_id: str, kyc: schemas.KYCBase):
    updated = await crud.update_kyc(kyc_id, kyc.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="KYC not found")
    return updated

@router.delete("/kyc/{kyc_id}")
async def delete_kyc(kyc_id: str):
    result = await crud.delete_kyc(kyc_id)
    return result

# ---------------- Payments ----------------
@router.get("/payments", response_model=List[PaymentResponse])
async def get_all_payments():
    payments = await payments_collection.find().to_list(100)
    result = []
    for p in payments:
        p["_id"] = str(p["_id"])  # convert ObjectId to string
        p["ride_id"] = str(p.get("ride_id", ""))
        p.setdefault("payments", [])
        p.setdefault("payment_method", None)
        p.setdefault("payment_id", None)
        p.setdefault("user_id", None)
        p.setdefault("amount", None)
        result.append(p)
    return result
# ---------------- Complaints ----------------
@router.post("/complaints", response_model=schemas.ComplaintResponse)
async def create_complaint(complaint: schemas.ComplaintBase):
    created = await crud.create_complaint(complaint.dict())
    return created

@router.get("/complaints", response_model=list[schemas.ComplaintResponse])
async def list_complaints():
    return await crud.get_all_complaints()

@router.put("/complaints/{complaint_id}", response_model=schemas.ComplaintResponse)
async def update_complaint(complaint_id: str, complaint: schemas.ComplaintBase):
    updated = await crud.update_complaint(complaint_id, complaint.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return updated

@router.delete("/complaints/{complaint_id}")
async def delete_complaint(complaint_id: str):
    result = await crud.delete_complaint(complaint_id)
    return result
# ---------------- Ride Reports ----------------
@router.get("/rides", response_model=list[schemas.RideReportResponse])
async def list_rides():
    """Fetch all rides for admin"""
    return await crud.get_all_rides()

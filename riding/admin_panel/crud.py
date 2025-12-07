# admin_panel/crud.py
from bson import ObjectId
from ..database import (
    users_collection,
    drivers_collection,
    kyc_collection,
    payments_collection,
    complaints_collection,
    fix_id,
    rides_collection
)

from riding.database import rides_collection



# ---------------- Users ----------------
from bson import ObjectId
from ..database import users_collection, fix_id

# --- Create User ---
async def create_user(user_data: dict):
    result = await users_collection.insert_one(user_data)
    user = await users_collection.find_one({"_id": result.inserted_id})
    return fix_id(user)  # converts ObjectId to string

# --- Get All Users ---
async def get_users():
    users = []
    async for user in users_collection.find():
        users.append(fix_id(user))  # convert _id to string
    return users

# --- Get Single User ---
async def get_user(user_id: str):
    if not ObjectId.is_valid(user_id):
        return None
    user = await users_collection.find_one({"_id": ObjectId(user_id)})
    return fix_id(user) if user else None

# --- Update User ---
async def update_user(user_id: str, user_data: dict):
    if not ObjectId.is_valid(user_id):
        return None
    await users_collection.update_one({"_id": ObjectId(user_id)}, {"$set": user_data})
    user = await users_collection.find_one({"_id": ObjectId(user_id)})
    return fix_id(user) if user else None

# --- Delete User ---
async def delete_user(user_id: str):
    if not ObjectId.is_valid(user_id):
        return {"ok": False, "detail": "Invalid ID"}
    result = await users_collection.delete_one({"_id": ObjectId(user_id)})
    return {"ok": True, "deleted_count": result.deleted_count}

#---------------Driver-----------------


# --- Create Driver ---
async def create_driver(driver_data: dict):
    driver = await drivers_collection.insert_one(driver_data)
    new_driver = await drivers_collection.find_one({"_id": driver.inserted_id})
    new_driver["id"] = str(new_driver["_id"])
    del new_driver["_id"]
    return new_driver

# --- Get All Drivers ---
async def get_all_drivers():
    drivers = []
    async for d in drivers_collection.find():
        d["id"] = str(d["_id"])   # convert ObjectId to string
        del d["_id"]
        drivers.append(d)
    return drivers

# --- Get Driver by ID ---
async def get_driver(driver_id: str):
    driver = await drivers_collection.find_one({"_id": ObjectId(driver_id)})
    if driver:
        driver["id"] = str(driver["_id"])
        del driver["_id"]
    return driver

# --- Update Driver ---
async def update_driver(driver_id: str, update_data: dict):
    await drivers_collection.update_one(
        {"_id": ObjectId(driver_id)}, {"$set": update_data}
    )
    updated_driver = await drivers_collection.find_one({"_id": ObjectId(driver_id)})
    if updated_driver:
        updated_driver["id"] = str(updated_driver["_id"])
        del updated_driver["_id"]
    return updated_driver

# --- Delete Driver ---
async def delete_driver(driver_id: str):
    result = await drivers_collection.delete_one({"_id": ObjectId(driver_id)})
    return {"deleted": result.deleted_count > 0}



# ---------------- KYC ----------------
async def create_kyc(kyc_data: dict):
    result = await kyc_collection.insert_one(kyc_data)
    kyc = await kyc_collection.find_one({"_id": result.inserted_id})
    return fix_id(kyc)

async def get_all_kyc():
    items = []
    async for kyc in kyc_collection.find():
        items.append(fix_id(kyc))
    return items

async def update_kyc(kyc_id: str, kyc_data: dict):
    if not ObjectId.is_valid(kyc_id):
        return None
    await kyc_collection.update_one({"_id": ObjectId(kyc_id)}, {"$set": kyc_data})
    kyc = await kyc_collection.find_one({"_id": ObjectId(kyc_id)})
    return fix_id(kyc)

async def delete_kyc(kyc_id: str):
    if not ObjectId.is_valid(kyc_id):
        return {"ok": False, "detail": "Invalid ID"}
    await kyc_collection.delete_one({"_id": ObjectId(kyc_id)})
    return {"ok": True}

# ---------------- Payments ----------------
async def get_all_payments():
    payments = await payments_collection.find().to_list(100)
    for p in payments:
        p["_id"] = str(p["_id"])            # convert ObjectId to string
        p.setdefault("ride_id", None)
        p.setdefault("payment_method", p.get("method"))  # fallback to DB 'method'
        p.setdefault("payments", [])
        p.setdefault("created_at", None)
    return payments


# ---------------- Complaints ----------------
async def create_complaint(complaint_data: dict):
    result = await complaints_collection.insert_one(complaint_data)
    complaint = await complaints_collection.find_one({"_id": result.inserted_id})
    return fix_id(complaint)

async def get_all_complaints():
    complaints = []
    async for c in complaints_collection.find():
        complaints.append(fix_id(c))
    return complaints

async def update_complaint(complaint_id: str, complaint_data: dict):
    if not ObjectId.is_valid(complaint_id):
        return None
    await complaints_collection.update_one({"_id": ObjectId(complaint_id)}, {"$set": complaint_data})
    complaint = await complaints_collection.find_one({"_id": ObjectId(complaint_id)})
    return fix_id(complaint)

async def delete_complaint(complaint_id: str):
    if not ObjectId.is_valid(complaint_id):
        return {"ok": False, "detail": "Invalid ID"}
    await complaints_collection.delete_one({"_id": ObjectId(complaint_id)})
    return {"ok": True}

#----------------RideReports-------------------

async def get_all_rides():
    rides = await rides_collection.find().to_list(100)
    for ride in rides:
        # convert ObjectId to string
        ride["_id"] = str(ride["_id"])
        # ensure optional fields exist
        ride.setdefault("driver_id", None)
        ride.setdefault("date", None)
        ride.setdefault("ride_type", None)
        ride.setdefault("payment_status", None)
    return rides



# riding/drivers/routes.py
from fastapi import APIRouter, HTTPException, Depends
from .schemas import DriverProfileRequest, RideActionRequest, RideResponse, DriverEarningsResponse
from riding.core.database import db, get_next_driver_id
from typing import List
from ..database import rides_collection, drivers_collection 

router = APIRouter()

# --------------------------
# Driver Profile Setup
# --------------------------
@router.post("/profile")
def setup_driver_profile(request: DriverProfileRequest):
    # check if driver already exists
    user = db["drivers"].find_one({"phone": request.phone})

    if not user:
        # generate new driver ID
        driver_id = get_next_driver_id()
        # create new driver
        db["drivers"].insert_one({
            "driver_id": driver_id,
            "phone": request.phone,
            "name": request.name,
            "gender": request.gender,
            "vehicle_number": request.vehicle_number,
            "vehicle_model": request.vehicle_model,
            "vehicle_type": request.vehicle_type,
            "total_earnings": 0.0
        })
        return {
            "message": "Driver profile created successfully",
            "driver_id": driver_id,
            "name": request.name,
            "phone": request.phone,
            "gender": request.gender,
            "vehicle_number": request.vehicle_number,
            "vehicle_model": request.vehicle_model,
            "vehicle_type": request.vehicle_type
        }

    # update existing driver
    db["drivers"].update_one({"phone": request.phone}, {"$set": {
        "name": request.name,
        "gender": request.gender,
        "vehicle_number": request.vehicle_number,
        "vehicle_model": request.vehicle_model,
        "vehicle_type": request.vehicle_type
    }})

    return {
        "message": "Driver profile updated successfully",
        "driver_id": user.get("driver_id"),
        "name": request.name,
        "phone": request.phone,
        "gender": request.gender,
        "vehicle_number": request.vehicle_number,
        "vehicle_model": request.vehicle_model,
        "vehicle_type": request.vehicle_type
    }


# --------------------------
# Dashboard Endpoints
# --------------------------

# Helper to get driver by phone (replace with auth later)
def get_current_driver(phone: str):
    driver = db["drivers"].find_one({"phone": phone})
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")
    return driver

# Accept/Reject ride
@router.post("/rides/{ride_id}/action")
def ride_action(ride_id: int, request: RideActionRequest, phone: str):
    driver = get_current_driver(phone)
    ride = db["rides"].find_one({"ride_id": ride_id})

    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")

    action = request.action.lower()
    if action not in ["accept", "reject"]:
        raise HTTPException(status_code=400, detail="Invalid action")

    new_status = "accepted" if action == "accept" else "rejected"
    update_data = {"status": new_status}
    if action == "accept":
        update_data["driver_id"] = driver["driver_id"]

    db["rides"].update_one({"ride_id": ride_id}, {"$set": update_data})
    return {"message": f"Ride {action}ed successfully", "ride_id": ride_id}

# View ongoing trips
@router.get("/rides/ongoing", response_model=List[RideResponse])
async def ongoing_rides(phone: str):
    # Find driver by phone (replace with your driver lookup)
    driver = await drivers_collection.find_one({"phone": phone})
    if not driver:
        return []

    driver_id = driver["driver_id"]  # or driver["_id"]

    # Get rides for this driver
    rides_cursor = rides_collection.find({"driver_id": driver_id, "status": {"$in": ["accepted","ongoing"]}})

    rides = []
    async for ride in rides_cursor:  # make sure you use motor (async) collection
        ride["id"] = str(ride["_id"])  # convert ObjectId to str and map to 'id'
        rides.append(ride)

    return rides

# View earnings
@router.get("/earnings")
async def driver_earnings(phone: str):
    driver = await drivers_collection.find_one({"phone": phone})
    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")

    driver_id = driver.get("driver_id")  # or driver["_id"]
    completed_rides = await rides_collection.find({
        "driver_id": driver_id,
        "payment_status": "completed"
    }).to_list(100)

    total_earnings = sum(ride["fare"] for ride in completed_rides)
    return {"total_earnings": total_earnings}

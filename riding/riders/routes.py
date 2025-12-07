# riding/riders/routes.py
from fastapi import APIRouter, HTTPException
from .schemas import RiderProfileRequest
from riding.core.database import db, get_next_rider_id  # import the helper function

router = APIRouter()

@router.post("/profile")
def setup_rider_profile(request: RiderProfileRequest):
    # check if rider already exists
    user = db["riders"].find_one({"phone": request.phone})

    if not user:
        # generate new rider ID
        rider_id = get_next_rider_id()
        # create new rider
        db["riders"].insert_one({
            "rider_id": rider_id,
            "phone": request.phone,
            "name": request.name,
            "gender": request.gender
        })
        return {
            "message": "Rider profile created successfully",
            "rider_id": rider_id,
            "name": request.name,
            "phone": request.phone,
            "gender": request.gender
        }

    # update existing rider
    db["riders"].update_one({"phone": request.phone}, {"$set": {
        "name": request.name,
        "gender": request.gender
    }})

    return {
        "message": "Rider profile updated successfully",
        "rider_id": user.get("rider_id"),
        "name": request.name,
        "phone": request.phone,
        "gender": request.gender
    }

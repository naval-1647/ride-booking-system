from datetime import datetime
from ..database import rides_collection
from .schemas import RideResponse


from ..database import rides_collection
from .schemas import RideResponse, Location



async def get_completed_rides(rider_id: int):
    rides_cursor = rides_collection.find({"rider_id": rider_id, "status": "completed"})
    rides = []
    async for ride in rides_cursor:
        # Ensure lat/lon exist
        ride.setdefault("driver_id", 0)
        ride.setdefault("pickup", {"lat": 0.0, "lon": 0.0})
        ride.setdefault("drop", {"lat": 0.0, "lon": 0.0})
        ride.setdefault("date", datetime.utcnow())
        rides.append(RideResponse(**ride))
    return rides





async def get_ride_by_id(ride_id: int):
    ride = await rides_collection.find_one({"ride_id": ride_id})
    if not ride:
        return None

    # Ensure date exists and is datetime
    if "date" not in ride or ride["date"] is None:
        ride["date"] = datetime.now()  # fallback if missing
    elif isinstance(ride["date"], str):
        ride["date"] = datetime.fromisoformat(ride["date"])

    return RideResponse(**ride)



async def repeat_completed_ride(ride_id: int):
    ride = await get_ride_by_id(ride_id)
    if not ride or ride.status.lower() != "completed":
        return None
    
    new_ride_data = ride.model_dump()
    new_ride_data["ride_id"] = int(datetime.utcnow().timestamp())  # unique ID
    new_ride_data["status"] = "pending"
    new_ride_data["date"] = datetime.utcnow()
    
    await rides_collection.insert_one(new_ride_data)
    return RideResponse(**new_ride_data)

import math
from typing import Optional, List
from .schemas import RideBookingCreate, RideBookingUpdate, RideBookingResponse
from uuid import uuid4

# 🚖 In-memory "DB" (replace with MongoDB/SQL later)
rides_db = {}


# crud.py
async def create_ride(data: RideBookingCreate, fare: float, distance_km: float) -> RideBookingResponse:
    ride_id = str(uuid4())
    ride = {
        "id": ride_id,
        "rider_id": data.rider_id,
        "pickup_lat": data.pickup_lat,
        "pickup_lng": data.pickup_lng,
        "drop_lat": data.drop_lat,
        "drop_lng": data.drop_lng,
        "distance_km": round(distance_km, 2),
        "fare_estimate": round(fare, 2),
        "ride_type": data.ride_type,
        "driver_id": None,
        "status": "pending",
        "payment_method": data.payment_method,
    }
    rides_db[ride_id] = ride
    return RideBookingResponse(**ride)



async def get_all_rides() -> List[RideBookingResponse]:
    return [RideBookingResponse(**ride) for ride in rides_db.values()]


async def get_ride(ride_id: str) -> Optional[RideBookingResponse]:
    ride = rides_db.get(ride_id)
    return RideBookingResponse(**ride) if ride else None


async def update_ride(ride_id: str, data: RideBookingUpdate) -> Optional[RideBookingResponse]:
    ride = rides_db.get(ride_id)
    if not ride:
        return None

    if data.driver_id is not None:
        ride["driver_id"] = data.driver_id
    if data.status is not None:
        ride["status"] = data.status
    if data.fare_estimate is not None:
        ride["fare_estimate"] = data.fare_estimate
    if data.payment_method is not None:
        ride["payment_method"] = data.payment_method

    rides_db[ride_id] = ride
    return RideBookingResponse(**ride)


async def delete_ride(ride_id: str) -> bool:
    return rides_db.pop(ride_id, None) is not None

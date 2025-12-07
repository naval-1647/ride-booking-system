from fastapi import APIRouter, HTTPException
from . import crud, schemas
from math import radians, sin, cos, sqrt, atan2

router = APIRouter(prefix="/booking", tags=["Ride Booking"])

# Haversine formula to calculate distance (in km)
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius in km
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c  # distance in km


@router.post("/", response_model=schemas.RideBookingResponse)
async def book_ride(ride: schemas.RideBookingCreate):
    # calculate fare based on distance
    distance_km = haversine(ride.pickup_lat, ride.pickup_lng, ride.drop_lat, ride.drop_lng)
    base_fare = 50  # flat base fare
    per_km_rate = 12  # ₹ per km (example)
    fare = base_fare + (distance_km * per_km_rate)

    # send fare to crud for saving
    return await crud.create_ride(ride, fare, distance_km)


@router.get("/", response_model=list[schemas.RideBookingResponse])
async def list_rides():
    return await crud.get_all_rides()


@router.get("/{ride_id}", response_model=schemas.RideBookingResponse)
async def get_ride(ride_id: str):
    ride = await crud.get_ride(ride_id)
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")
    return ride


@router.put("/{ride_id}", response_model=schemas.RideBookingResponse)
async def update_ride(ride_id: str, data: schemas.RideBookingUpdate):
    updated_ride = await crud.update_ride(ride_id, data)
    if not updated_ride:
        raise HTTPException(status_code=404, detail="Ride not found")
    return updated_ride


@router.delete("/{ride_id}")
async def delete_ride(ride_id: str):
    deleted = await crud.delete_ride(ride_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Ride not found")
    return {"message": "Ride deleted successfully"}

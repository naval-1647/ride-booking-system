from fastapi import APIRouter, HTTPException
from .schemas import ScheduleRideRequest, ScheduleRideResponse
from .services import create_schedule


from riding.core.notifications import send_sms


router = APIRouter()

@router.post("/schedule-ride", response_model=ScheduleRideResponse)
def schedule_ride(request: ScheduleRideRequest):
    schedule_id = create_schedule(request)
    return {
        "schedule_id": schedule_id,
        "rider_id": request.rider_id,
        "pickup_lat": request.pickup_lat,
        "pickup_lon": request.pickup_lon,
        "drop_lat": request.drop_lat,
        "drop_lon": request.drop_lon,
        "ride_type": request.ride_type,
        "scheduled_time": request.scheduled_time,
        "status": "scheduled"
    }






@router.get("/test-notifications")
def test_notifications():
    # Replace with a real rider phone for testing
    send_sms("+917461811903", "your ride is arrived at your location in 15 minutes")
    return {"message": "notificatons sent successfully"}
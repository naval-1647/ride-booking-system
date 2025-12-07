from fastapi import APIRouter, HTTPException
from .schemas import DriverAssignedNotification, RideStatusNotification
from .services import notify_driver_assigned, notify_ride_status   # ✅ your service functions

router = APIRouter()

@router.post("/driver-assigned")
def driver_assigned(notification: DriverAssignedNotification):
    """Send driver assigned notification"""
    success, error = notify_driver_assigned(notification)

    if not success:
        raise HTTPException(status_code=500, detail=f"Failed to send driver assigned notification: {error}")

    return {"message": "Driver assigned notification sent"}


@router.post("/ride-status")
def ride_status(notification: RideStatusNotification):
    """Send ride status notification"""
    success, error = notify_ride_status(notification)

    if not success:
        raise HTTPException(status_code=500, detail=f"Failed to send ride status notification: {error}")

    return {"message": f"Ride status '{notification.status}' notification sent"}

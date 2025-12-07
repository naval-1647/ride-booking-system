from fastapi import APIRouter, HTTPException, Depends
from .schemas import LocationUpdate, TrackingResponse, SOSRequest
from .models import ride_tracking_db, sos_alerts_db
from datetime import datetime

router = APIRouter(tags=["Ride Tracking"])


# 🚖 Update driver's location
@router.post("/update/{ride_id}")
def update_location(ride_id: str, data: LocationUpdate, driver: str = "driver1"):
    ride_tracking_db[ride_id] = {
        "driver": driver,
        "latitude": data.latitude,
        "longitude": data.longitude,
        "eta_minutes": data.eta_minutes,
        "last_updated": datetime.utcnow()
    }
    return {"message": "Location updated", "ride_id": ride_id}

# 📍 Get live ride tracking
@router.get("/track/{ride_id}", response_model=TrackingResponse)
def get_tracking(ride_id: str):
    tracking = ride_tracking_db.get(ride_id)
    if not tracking:
        raise HTTPException(status_code=404, detail="Tracking not found")
    return tracking

# 🚨 SOS Alert
@router.post("/sos/{ride_id}")
def trigger_sos(ride_id: str, request: SOSRequest, user: str = "rider1"):
    if ride_id not in sos_alerts_db:
        sos_alerts_db[ride_id] = []
    sos_data = {
        "triggered_by": user,
        "message": request.message,
        "created_at": datetime.utcnow()
    }
    sos_alerts_db[ride_id].append(sos_data)
    return {"message": "🚨 SOS Triggered!", "sos": sos_data}
